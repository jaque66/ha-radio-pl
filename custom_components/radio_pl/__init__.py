"""Integracja Radio Aurora: odtwarzanie stacji na dowolnych odtwarzaczach HA + karta Lovelace."""

from __future__ import annotations

import asyncio
import hashlib
import logging
import re
import time
from datetime import timedelta
from pathlib import Path
from typing import Any

import voluptuous as vol

from homeassistant.components import frontend, websocket_api
import aiohttp
from aiohttp import web
from homeassistant.components.http import HomeAssistantView
from homeassistant.config_entries import ConfigEntry
from homeassistant.helpers import entity_registry as er
from homeassistant.core import HomeAssistant, ServiceCall, callback
from homeassistant.exceptions import HomeAssistantError
from homeassistant.helpers import config_validation as cv
from homeassistant.helpers.network import get_url
from homeassistant.helpers.storage import Store
from homeassistant.helpers.dispatcher import async_dispatcher_send
from homeassistant.helpers.event import async_call_later, async_track_state_change_event

from .const import (
    TV_BROWSER,
    TV_PAGE_BASE,
    TV_WEATHER,
    CARD_URL,
    CARD_VERSION,
    CONF_CONTENT_TYPE,
    CONF_FORMAT,
    CONF_TARGETS,
    DEFAULT_CONTENT_TYPE,
    DEFAULT_FORMAT,
    DOMAIN,
    FORMAT_AAC,
    GRACE_SECONDS,
    SIGNAL_ACTIVE,
)
from .coordinator import RadioCoordinator
from .nowplaying import async_now_playing

_LOGGER = logging.getLogger(__name__)

CONFIG_SCHEMA = cv.config_entry_only_config_schema(DOMAIN)

SERVICE_PLAY = "play"
SERVICE_STOP = "stop"
SERVICE_REFRESH = "refresh"
SERVICE_SLEEP = "sleep"

PLATFORMS = ["sensor"]

PLAY_SCHEMA = vol.Schema(
    {
        vol.Required("station"): cv.string,
        vol.Optional("entity_id"): cv.entity_ids,
        vol.Optional("volume_level"): vol.All(vol.Coerce(float), vol.Range(min=0, max=1)),
    }
)
SLEEP_SCHEMA = vol.Schema({vol.Required("minutes"): vol.All(vol.Coerce(int), vol.Range(min=0, max=720)), vol.Optional("entity_id"): cv.entity_ids})
STOP_SCHEMA = vol.Schema({vol.Optional("entity_id"): cv.entity_ids})


def _page_base(hass) -> str:
    from homeassistant.helpers.network import get_url
    try:
        return get_url(hass, prefer_external=False)
    except Exception:  # noqa: BLE001
        return ""


class TvPageView(HomeAssistantView):
    """Strona „teraz gra” w stylu Aurory dla odbiornika Cast (wyświetlana w ramce widoku Lovelace na dekoderze)."""

    url = "/radio_pl/tv"
    name = "radio_pl:tv"
    requires_auth = False

    def __init__(self, path: Path) -> None:
        self._path = path

    async def get(self, request: web.Request) -> web.Response:
        hass = request.app["hass"]
        body = await hass.async_add_executor_job(self._path.read_bytes)
        return web.Response(body=body, content_type="text/html", charset="utf-8", headers={"Cache-Control": "no-store"})


# ---- wygląd strony na TV (ustawiany w edytorze Aurora One: „Radio na TV”)
TV_LAYOUTS = ("std", "cover", "clock", "min")
TV_PARTS = ("clock", "date", "weather", "cover", "station", "artist")
TV_BACKGROUNDS = ("fog", "night", "ocean", "sunset", "forest")
TV_PAGE_SCHEMA = vol.Schema(
    {
        vol.Optional("lay", default="std"): vol.In(TV_LAYOUTS),
        vol.Optional("hide", default=[]): vol.All([vol.In(TV_PARTS)], vol.Unique()),
        vol.Optional("bg", default="fog"): vol.In(TV_BACKGROUNDS),
        vol.Optional("ac", default="#7ddcff"): vol.All(str, vol.Match(r"^#[0-9a-fA-F]{6}$")),
        vol.Optional("fs", default=100): vol.All(vol.Coerce(int), vol.Range(min=70, max=140)),
    }
)
TV_PAGE_STORE = "radio_pl.tvpage"


async def _load_tv_page(hass: HomeAssistant) -> dict[str, Any]:
    try:
        return TV_PAGE_SCHEMA(await Store(hass, 1, TV_PAGE_STORE).async_load() or {})
    except vol.Invalid:
        return TV_PAGE_SCHEMA({})


async def _burst_lag(hass: HomeAssistant, url: str) -> float:
    """Ile sekund dźwięku serwer strumienia wysyła z góry po połączeniu (odbiornik gra od początku tego bufora,
    więc muzyka opóźnia się o tyle względem danych „teraz gra”). Mierzone raz na adres."""
    cache = hass.data[DOMAIN].setdefault("lag", {})
    if url in cache:
        return cache[url]
    lag = 0.0
    try:
        import time as _t
        from homeassistant.helpers.aiohttp_client import async_get_clientsession
        sess = async_get_clientsession(hass)
        async with sess.get(url, headers={"Icy-MetaData": "0"}, timeout=aiohttp.ClientTimeout(total=8, sock_read=5)) as r:
            br = 128
            try:
                br = int(str(r.headers.get("icy-br", "128")).split(",")[0])
            except ValueError:
                br = 128
            t0 = _t.monotonic()
            n = 0
            async for chunk in r.content.iter_chunked(4096):
                n += len(chunk)
                if _t.monotonic() - t0 >= 1.0:
                    break
            el = max(_t.monotonic() - t0, 0.2)
            # audio odebrane ponad czas rzeczywisty = nadwyzka bufora serwera
            lag = max(0.0, min(30.0, n / (br * 125.0) - el))
    except Exception:  # noqa: BLE001
        lag = 0.0
    cache[url] = round(lag, 1)
    return cache[url]


class TvNowView(HomeAssistantView):
    """Publiczne dane radia (stacja, tytuł, okładka) dla strony TV; bez żadnych danych domu."""

    url = "/radio_pl/np"
    name = "radio_pl:np"
    requires_auth = False

    async def get(self, request: web.Request) -> web.Response:
        hass = request.app["hass"]
        d = hass.data.get(DOMAIN) or {}
        sid = (d.get("tv") or {}).get(request.query.get("d", ""))
        if not sid:
            return web.json_response({})
        try:
            st = find_station(hass, sid)
        except HomeAssistantError:
            return web.json_response({})
        entry = _entry(hass)
        fmt = (entry.options.get(CONF_FORMAT) if entry else None) or DEFAULT_FORMAT
        url, _mime = stream_url(st, fmt)
        np = {}
        try:
            np = await async_now_playing(hass, st) or {}
        except Exception:  # noqa: BLE001
            np = {}
        wx = {}
        try:
            t_e, h_e, w_e = TV_WEATHER
            ts, hs, ws = hass.states.get(t_e), hass.states.get(h_e), hass.states.get(w_e)
            sun = hass.states.get("sun.sun")
            cond = ws.state if ws is not None else None
            if cond == "sunny" and sun is not None and sun.state == "below_horizon":
                cond = "clear-night"
            def _num(x):
                try:
                    return round(float(x.state), 1)
                except (AttributeError, TypeError, ValueError):
                    return None
            temp = _num(ts)
            if temp is None and ws is not None:
                temp = ws.attributes.get("temperature")
            hum = _num(hs)
            if hum is None and ws is not None:
                hum = ws.attributes.get("humidity")
            wx = {"temp": temp, "hum": hum, "cond": cond}
        except Exception:  # noqa: BLE001 - pogoda jest dodatkiem
            wx = {}
        return web.json_response({"station": {"id": st["id"], "name": st["name"], "logo": st.get("logo"), "url": url}, "title": np.get("title"), "artist": np.get("artist"), "cover": np.get("cover"), "gap": bool(np.get("gap")), "weather": wx, "lag": await _burst_lag(hass, url), "page": d.get("page") or {}},
                                 headers={"Cache-Control": "no-store"})


class CardView(HomeAssistantView):
    """Plik karty z nagłówkiem no-cache: przeglądarki (zwłaszcza tablety w trybie kiosku) zawsze sprawdzają, czy jest nowsza wersja."""

    url = CARD_URL
    name = "radio_pl:card"
    requires_auth = False

    def __init__(self, path: Path) -> None:
        self._path = path

    async def get(self, request: web.Request) -> web.StreamResponse:
        return web.FileResponse(self._path, headers={"Cache-Control": "no-cache, must-revalidate"})


def _entry(hass: HomeAssistant) -> ConfigEntry | None:
    entries = hass.config_entries.async_entries(DOMAIN)
    return entries[0] if entries else None


def _coordinator(hass: HomeAssistant) -> RadioCoordinator:
    data = hass.data.get(DOMAIN)
    if not data:
        raise HomeAssistantError("Integracja Radio Aurora nie jest załadowana")
    return data["coordinator"]


def find_station(hass: HomeAssistant, key: str) -> dict[str, Any]:
    """Stacja po identyfikatorze albo (bez rozróżniania wielkości liter) po nazwie."""
    data = _coordinator(hass).data or {}
    by_id = data.get("by_id", {})
    if key in by_id:
        return by_id[key]
    low = key.strip().lower()
    for s in by_id.values():
        if s["name"].lower() == low:
            return s
    for s in by_id.values():
        if low in s["name"].lower():
            return s
    raise HomeAssistantError(f"Nie znaleziono stacji: {key}")


def stream_url(station: dict[str, Any], fmt: str) -> tuple[str, str]:
    """Adres strumienia i typ MIME zgodnie z wybranym formatem (z awaryjnym drugim)."""
    order = ("aac", "mp3") if fmt == FORMAT_AAC else ("mp3", "aac")
    for f in order:
        if station.get(f):
            return station[f], "audio/aac" if f == "aac" else "audio/mpeg"
    raise HomeAssistantError(f"Stacja {station['name']} nie ma strumienia")


def _targets(hass: HomeAssistant, call_ids: list[str] | None) -> list[str]:
    if call_ids:
        return list(call_ids)
    entry = _entry(hass)
    ids = list((entry.options.get(CONF_TARGETS) if entry else None) or [])
    if not ids:
        raise HomeAssistantError("Nie wskazano urządzeń: podaj entity_id albo ustaw domyślne w opcjach integracji")
    return ids



def _cast_obj(hass: HomeAssistant, eid: str) -> Any:
    from homeassistant.components import media_player as _mp
    comp = hass.data.get(getattr(_mp, "DATA_COMPONENT", None)) or hass.data.get("entity_components", {}).get("media_player")
    ent = comp.get_entity(eid) if comp else None
    cc = getattr(ent, "_chromecast", None)
    if cc is None:
        raise HomeAssistantError("Encja Cast nie ma aktywnego połączenia")
    return cc


async def _dashcast_open(hass: HomeAssistant, eid: str, url: str) -> None:
    cc = _cast_obj(hass, eid)

    def _run() -> None:
        from pychromecast.controllers.dashcast import DashCastController
        ctl = DashCastController()
        cc.register_handler(ctl)
        ctl.load_url(url, force=True, reload_seconds=0)

    await hass.async_add_executor_job(_run)


async def _cast_quit(hass: HomeAssistant, eid: str) -> None:
    cc = _cast_obj(hass, eid)
    await hass.async_add_executor_job(cc.quit_app)


STORE_KEY = "radio_pl.state"


def _save_state(hass: HomeAssistant) -> None:
    """Zapisuje na dysku, co gdzie gra (stan przetrwa restart HA). Nigdy nie uruchamia żadnego dźwięku."""
    data = hass.data.get(DOMAIN)
    store = data.get("store") if data else None
    if store is None:
        return
    store.async_delay_save(lambda: {"active": dict(data["active"]), "confirmed": sorted(data["confirmed"]), "tv": dict(data.get("tv") or {}), "sleep": dict(data.get("sleep") or {})}, 1)


async def _restore_state(hass: HomeAssistant) -> None:
    """Wczytuje zapisany stan po restarcie: tylko znaczniki „co gdzie gra”, bez wysyłania czegokolwiek do urządzeń."""
    data = hass.data[DOMAIN]
    saved = await data["store"].async_load() or {}
    by_id = (data["coordinator"].data or {}).get("by_id", {})
    for eid, sid in (saved.get("active") or {}).items():
        if sid in by_id:
            data["active"][eid] = sid
            if eid in (saved.get("confirmed") or []):
                data["confirmed"].add(eid)
            data["unsubs"][eid] = async_track_state_change_event(hass, [eid], callback(lambda ev, e=eid: _on_player_change(hass, e, ev)))
    data["tv"] = {k: v for k, v in (saved.get("tv") or {}).items() if v in by_id and TV_BROWSER.get(k, ("",))[0] in data["active"]}

    for eid, end in (saved.get("sleep") or {}).items():   # minutnik wylaczenia przetrwa restart; jesli juz minal, radio zostanie zatrzymane
        if eid in data["active"]:
            _sleep_schedule(hass, eid, float(end))

    @callback
    def _validate(_now: Any) -> None:
        # po starcie: wpisy urządzeń, które są wyłączone/niedostępne albo (potwierdzone) już nie grają, są usuwane
        d = hass.data.get(DOMAIN)
        if not d:
            return
        drop = []
        for eid in list(d["active"]):
            cur = hass.states.get(eid)
            if cur is None or cur.state in ("off", "unavailable", "unknown", "standby") or (eid in d["confirmed"] and cur.state not in ("playing", "paused", "buffering")):
                drop.append(eid)
        if drop:
            _clear_active(hass, drop)

    async_call_later(hass, 120, _validate)
    if data["active"]:
        async_dispatcher_send(hass, SIGNAL_ACTIVE)


def _sleep_cancel(hass: HomeAssistant, eids: list[str]) -> None:
    data = hass.data.get(DOMAIN)
    if not data:
        return
    for eid in eids:
        (data.get("sleep") or {}).pop(eid, None)
        unsub = (data.get("sleep_unsub") or {}).pop(eid, None)
        if unsub:
            unsub()


def _sleep_schedule(hass: HomeAssistant, eid: str, end: float) -> None:
    """Planuje automatyczne zatrzymanie radia na urządzeniu o podanej porze (czas epoch)."""
    data = hass.data[DOMAIN]
    (data.setdefault("sleep_unsub", {})).pop(eid, lambda: None)()

    @callback
    def _fire(_now: Any) -> None:
        d = hass.data.get(DOMAIN)
        if not d:
            return
        (d.get("sleep") or {}).pop(eid, None)
        (d.get("sleep_unsub") or {}).pop(eid, None)
        _save_state(hass)
        async_dispatcher_send(hass, SIGNAL_ACTIVE)
        hass.async_create_task(async_stop(hass, [eid]))

    data["sleep_unsub"][eid] = async_call_later(hass, max(1.0, end - time.time()), _fire)
    data.setdefault("sleep", {})[eid] = end


def async_set_sleep(hass: HomeAssistant, eids: list[str], minutes: int) -> None:
    """Minutnik wyłączenia radia: minutes=0 kasuje minutnik."""
    for eid in eids:
        _sleep_cancel(hass, [eid])
        if minutes > 0:
            _sleep_schedule(hass, eid, time.time() + minutes * 60)
    _save_state(hass)
    async_dispatcher_send(hass, SIGNAL_ACTIVE)


def _mark_active(hass: HomeAssistant, eids: list[str], station_id: str) -> None:
    """Zapamiętuje, na których urządzeniach gra stacja. Niektóre odtwarzacze (np. ESPHome) przepuszczają strumień przez własny serwer,
    więc po adresie nie da się ich rozpoznać - karta korzysta z tej listy (sensor.radio_pl_now_playing)."""
    data = hass.data.get(DOMAIN)
    if not data:
        return
    active: dict[str, str] = data["active"]
    conf: set[str] = data["confirmed"]
    for eid in eids:
        active[eid] = station_id
        cur = hass.states.get(eid)
        if cur is not None and cur.state in ("playing", "buffering"):
            conf.add(eid)
        else:
            conf.discard(eid)   # urządzenie (np. Companion App) może grać, choć jego encja nie zgłasza stanu „playing”
        if eid not in data["unsubs"]:
            data["unsubs"][eid] = async_track_state_change_event(hass, [eid], callback(lambda ev, e=eid: _on_player_change(hass, e, ev)))
    _save_state(hass)
    async_dispatcher_send(hass, SIGNAL_ACTIVE)


def _clear_active(hass: HomeAssistant, eids: list[str]) -> None:
    data = hass.data.get(DOMAIN)
    if not data:
        return
    for eid in eids:
        data["active"].pop(eid, None)
        data["confirmed"].discard(eid)
        unsub = data["unsubs"].pop(eid, None)
        if unsub:
            unsub()
    _save_state(hass)
    async_dispatcher_send(hass, SIGNAL_ACTIVE)


@callback
def _on_player_change(hass: HomeAssistant, eid: str, event: Any) -> None:
    """Śledzenie odtwarzacza po uruchomieniu stacji.

    Gdy encja zgłosiła „playing”, uznajemy, że stan jest wiarygodny i po powrocie do bezczynności (po chwili) przestajemy uważać urządzenie za grające.
    Gdy encja nigdy nie zgłosiła „playing” (np. Companion App), zostawiamy wpis do „stop”, wyłączenia lub niedostępności urządzenia.
    """
    data = hass.data.get(DOMAIN)
    if not data:
        return
    new = event.data.get("new_state")
    if new is not None and new.state in ("playing", "paused", "buffering"):
        if eid not in data["confirmed"]:
            data["confirmed"].add(eid)
            _save_state(hass)
            async_dispatcher_send(hass, SIGNAL_ACTIVE)
        return

    @callback
    def _check(_now: Any) -> None:
        d = hass.data.get(DOMAIN)
        cur = hass.states.get(eid)
        if not d or cur is None:
            _clear_active(hass, [eid])
            return
        if cur.state in ("playing", "paused", "buffering"):
            return
        if cur.state in ("off", "unavailable", "standby") or eid in d["confirmed"]:
            _clear_active(hass, [eid])

    async_call_later(hass, GRACE_SECONDS, _check)


async def async_play(hass: HomeAssistant, station_key: str, targets: list[str] | None, volume: float | None = None) -> None:
    """Uruchamia stację na wszystkich wskazanych odtwarzaczach naraz."""
    st = find_station(hass, station_key)
    entry = _entry(hass)
    fmt = (entry.options.get(CONF_FORMAT) if entry else None) or DEFAULT_FORMAT
    ctype = (entry.options.get(CONF_CONTENT_TYPE) if entry else None) or DEFAULT_CONTENT_TYPE
    url, mime = stream_url(st, fmt)
    ids = _targets(hass, targets)
    _sleep_cancel(hass, ids + [TV_BROWSER[e][0] for e in ids if e in TV_BROWSER])   # nowa sesja = nowy minutnik
    tv = {TV_BROWSER[e][0]: TV_BROWSER[e] for e in ids if e in TV_BROWSER}
    ids = [e for e in ids if e not in TV_BROWSER]
    if tv:
        for b, (_b, _remote, cast_eid) in tv.items():
            hass.data[DOMAIN].setdefault("tv", {})[cast_eid] = st["id"]   # każdy telewizor ma własną stację
            _save_state(hass)
            page = f"{TV_PAGE_BASE or _page_base(hass)}/radio_pl/tv?d={cast_eid}"
            try:
                await _dashcast_open(hass, cast_eid, page)
                _mark_active(hass, [b], st["id"])
                continue
            except Exception as err:  # noqa: BLE001
                _LOGGER.warning("DashCast na %s nie zadziałał (%s), otwieram w przeglądarce", cast_eid, err)
            try:
                await hass.services.async_call("media_player", "media_stop", {"entity_id": cast_eid}, blocking=True)
            except Exception:  # noqa: BLE001 - sesji Cast może nie być
                pass
            try:
                await hass.services.async_call("media_player", "play_media", {"entity_id": b, "media_content_type": "url", "media_content_id": page}, blocking=True)
                _mark_active(hass, [b], st["id"])
            except Exception as err:  # noqa: BLE001
                _LOGGER.warning("Nie udało się otworzyć strony radia na %s: %s", b, err)
    try:
        np_now = await async_now_playing(hass, st)
    except Exception:  # noqa: BLE001 - brak tytułu utworu nie może blokować odtwarzania
        np_now = None

    async def one(eid: str) -> bool:
        try:
            if volume is not None:
                await hass.services.async_call("media_player", "volume_set", {"entity_id": eid, "volume_level": volume}, blocking=True)
            data = {
                "entity_id": eid,
                "media_content_id": url,
                "media_content_type": mime if ctype == "audio/mpeg" else ctype,
                "extra": {"title": st["name"], "thumb": st.get("logo") or ""},
            }
            reg = er.async_get(hass).async_get(eid)
            if reg is not None and reg.platform == "browser_mod" and st.get("hls") and url.startswith("http://"):
                data["media_content_id"] = st["hls"]   # strona po https nie odtworzy strumienia bez szyfrowania
            if reg is not None and reg.platform == "cast":
                # Cast: prawdziwy typ audio + metadane utworu (okładka stacji), inaczej odbiornik pokazuje czarny ekran jak dla wideo
                data["media_content_type"] = mime
                tr = np_now or {}
                trk = (tr.get("title") or "").strip()
                art = (tr.get("artist") or "").strip()
                img = tr.get("cover") or st.get("logo")
                if img and "i.static.rmf.pl" in img:
                    img = img.replace("/100_100_", "/200_200_")   # RMF udostępnia okładki do 200x200 (100x100 jest rozpikselowane na TV)
                if trk:
                    data["extra"]["title"] = trk
                data["extra"]["metadata"] = {
                    "metadataType": 3,
                    "title": trk or st["name"],
                    "artist": art if trk else (st.get("provider") or "Radio"),
                    "albumName": st["name"],
                    "images": [{"url": img}] if img else [],
                }
            await hass.services.async_call("media_player", "play_media", data, blocking=True)
            return True
        except Exception as err:  # noqa: BLE001 - jedno uszkodzone urządzenie nie ma zatrzymywać reszty
            _LOGGER.warning("Nie udało się uruchomić %s na %s: %s", st["name"], eid, err)
            return False

    results = await asyncio.gather(*(one(e) for e in ids))
    _mark_active(hass, [e for e, ok in zip(ids, results) if ok], st["id"])


async def async_stop(hass: HomeAssistant, targets: list[str] | None) -> None:
    ids = _targets(hass, targets)
    _sleep_cancel(hass, ids + [TV_BROWSER[e][0] for e in ids if e in TV_BROWSER])   # reczne zatrzymanie kasuje minutnik
    tv = {TV_BROWSER[e][0]: TV_BROWSER[e] for e in ids if e in TV_BROWSER}
    for b, (_b, remote, cast_eid) in tv.items():
        _clear_active(hass, [b])
        (hass.data[DOMAIN].get("tv") or {}).pop(cast_eid, None)
        _save_state(hass)
        try:
            await _cast_quit(hass, cast_eid)
        except Exception:  # noqa: BLE001 - zapas: zatrzymanie zwykłego odtwarzania
            try:
                await hass.services.async_call("media_player", "media_stop", {"entity_id": cast_eid}, blocking=True)
            except Exception:  # noqa: BLE001
                pass
        bs = hass.states.get(b)
        if bs is not None and bs.attributes.get("app_id") == "com.internet.tvbrowser":
            try:
                await hass.services.async_call("remote", "send_command", {"entity_id": remote, "command": "HOME"}, blocking=True)
            except Exception:  # noqa: BLE001
                pass
    ids = [e for e in ids if e not in TV_BROWSER]
    _clear_active(hass, ids)
    await asyncio.gather(
        *(
            hass.services.async_call("media_player", "media_stop", {"entity_id": e}, blocking=True)
            for e in ids
        ),
        return_exceptions=True,
    )


# ---------------------------------------------------------------- websocket (dla karty)
@websocket_api.websocket_command({vol.Required("type"): "radio_pl/stations"})
@callback
def ws_stations(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    data = _coordinator(hass).data or {}
    entry = _entry(hass)
    keep = ("id", "name", "provider", "net", "groups", "logo", "color", "mp3", "aac", "hls")
    connection.send_result(
        msg["id"],
        {
            "stations": [{k: s.get(k) for k in keep} for s in data.get("stations", [])],
            "groups": data.get("groups", []),
            "targets": list((entry.options.get(CONF_TARGETS) if entry else None) or []),
            "format": (entry.options.get(CONF_FORMAT) if entry else None) or DEFAULT_FORMAT,
        },
    )


@websocket_api.websocket_command({vol.Required("type"): "radio_pl/now_playing", vol.Required("station"): str})
@websocket_api.async_response
async def ws_now_playing(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    try:
        st = find_station(hass, msg["station"])
    except HomeAssistantError as err:
        connection.send_error(msg["id"], "not_found", str(err))
        return
    connection.send_result(msg["id"], await async_now_playing(hass, st))


@websocket_api.websocket_command({vol.Required("type"): "radio_pl/set_targets", vol.Required("targets"): [str]})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_set_targets(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Zapamiętuje domyślne urządzenia (wspólne dla wszystkich ekranów)."""
    entry = _entry(hass)
    if entry is None:
        connection.send_error(msg["id"], "not_loaded", "Integracja nie jest skonfigurowana")
        return
    hass.config_entries.async_update_entry(entry, options={**entry.options, CONF_TARGETS: msg["targets"]})
    connection.send_result(msg["id"], {"targets": msg["targets"]})


@websocket_api.websocket_command({vol.Required("type"): "radio_pl/tv_page"})
@callback
def ws_tv_page(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    connection.send_result(msg["id"], {"page": (hass.data.get(DOMAIN) or {}).get("page") or TV_PAGE_SCHEMA({})})


@websocket_api.websocket_command({vol.Required("type"): "radio_pl/tv_page/set", vol.Required("page"): TV_PAGE_SCHEMA})
@websocket_api.require_admin
@websocket_api.async_response
async def ws_tv_page_set(hass: HomeAssistant, connection: websocket_api.ActiveConnection, msg: dict[str, Any]) -> None:
    """Zapisuje wygląd strony radia na TV; otwarte strony biorą go przy najbliższym odświeżeniu danych (co 5 s)."""
    data = hass.data.get(DOMAIN)
    if not data:
        connection.send_error(msg["id"], "not_loaded", "Integracja nie jest skonfigurowana")
        return
    data["page"] = msg["page"]
    await Store(hass, 1, TV_PAGE_STORE).async_save(msg["page"])
    connection.send_result(msg["id"], {"page": msg["page"]})


# ---------------------------------------------------------------- konfiguracja
async def async_setup(hass: HomeAssistant, config: dict[str, Any]) -> bool:
    websocket_api.async_register_command(hass, ws_stations)
    websocket_api.async_register_command(hass, ws_now_playing)
    websocket_api.async_register_command(hass, ws_set_targets)
    websocket_api.async_register_command(hass, ws_tv_page)
    websocket_api.async_register_command(hass, ws_tv_page_set)
    return True


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    coordinator = RadioCoordinator(hass, entry)
    await coordinator.async_config_entry_first_refresh()
    hass.data[DOMAIN] = {"coordinator": coordinator, "now": {}, "active": {}, "unsubs": {}, "confirmed": set(), "tv": {}, "sleep": {}, "sleep_unsub": {}, "store": Store(hass, 1, STORE_KEY)}
    hass.data[DOMAIN]["page"] = await _load_tv_page(hass)
    await _restore_state(hass)
    await hass.config_entries.async_forward_entry_setups(entry, PLATFORMS)

    js = Path(__file__).parent / "www" / "radio-pl-card.js"
    if not hass.data.get(f"{DOMAIN}_view"):
        hass.http.register_view(CardView(js))
        hass.http.register_view(TvPageView(Path(__file__).parent / "www" / "tv.html"))
        hass.http.register_view(TvNowView())
        hass.data[f"{DOMAIN}_view"] = True
    # wersja w adresie = skrót zawartości pliku: po każdej zmianie karty i restarcie HA przeglądarki oraz proxy pobierają ją od nowa
    try:
        ver = hashlib.md5(await hass.async_add_executor_job(js.read_bytes)).hexdigest()[:10]
    except OSError:
        ver = CARD_VERSION
    frontend.add_extra_js_url(hass, f"{CARD_URL}?v={ver}")

    async def _play(call: ServiceCall) -> None:
        await async_play(hass, call.data["station"], call.data.get("entity_id"), call.data.get("volume_level"))

    async def _stop(call: ServiceCall) -> None:
        await async_stop(hass, call.data.get("entity_id"))

    async def _refresh(call: ServiceCall) -> None:
        await coordinator.async_request_refresh()

    async def _sleep(call: ServiceCall) -> None:
        eids = list(call.data.get("entity_id") or (hass.data[DOMAIN].get("active") or {}).keys())
        async_set_sleep(hass, eids, call.data["minutes"])

    hass.services.async_register(DOMAIN, SERVICE_SLEEP, _sleep, schema=SLEEP_SCHEMA)
    hass.services.async_register(DOMAIN, SERVICE_PLAY, _play, schema=PLAY_SCHEMA)
    hass.services.async_register(DOMAIN, SERVICE_STOP, _stop, schema=STOP_SCHEMA)
    hass.services.async_register(DOMAIN, SERVICE_REFRESH, _refresh)

    return True


async def async_unload_entry(hass: HomeAssistant, entry: ConfigEntry) -> bool:
    for svc in (SERVICE_PLAY, SERVICE_SLEEP, SERVICE_STOP, SERVICE_REFRESH):
        hass.services.async_remove(DOMAIN, svc)
    ok = await hass.config_entries.async_unload_platforms(entry, PLATFORMS)
    data = hass.data.pop(DOMAIN, None) or {}
    for unsub in (data.get("unsubs") or {}).values():
        unsub()
    for unsub in (data.get("sleep_unsub") or {}).values():
        unsub()
    return ok
