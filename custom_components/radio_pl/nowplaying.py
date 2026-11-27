"""Co aktualnie gra: lista odtworzeń RMF ON oraz znaczniki ICY (Eurozet)."""

from __future__ import annotations

import re
import time
from typing import Any

from aiohttp import ClientError, ClientTimeout

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession

from .const import DOMAIN, NOW_PLAYING_TTL, RMFON_PLAYLIST_URL, USER_AGENT


async def _rmfon(hass: HomeAssistant, station: dict[str, Any]) -> dict[str, Any] | None:
    session = async_get_clientsession(hass)
    url = RMFON_PLAYLIST_URL.format(id=station["rid"])
    async with session.get(url, headers={"User-Agent": USER_AGENT}, timeout=ClientTimeout(total=8)) as resp:
        if resp.status != 200:
            return None
        items = await resp.json(content_type=None)
    if not isinstance(items, list) or not items:
        return None
    now = time.time()
    cur = None
    for it in items:
        ts = it.get("timestamp")
        if isinstance(ts, (int, float)) and ts <= now:
            cur = it
    if cur is None:
        cur = next((i for i in items if i.get("order") == 0), items[0])
    try:
        end = float(cur.get("timestamp")) + float(cur.get("lenght") or 0) + 8
    except (TypeError, ValueError):
        end = None
    if end is not None and cur.get("lenght") and now > end:
        # utwór już się skończył, a nowego nie ma na liście: wiadomości, reklamy albo zapowiedzi
        return {"artist": "", "title": "", "cover": station.get("logo"), "gap": True}
    return {
        "artist": cur.get("author") or "",
        "title": cur.get("title") or "",
        "cover": cur.get("coverBigUrl") or cur.get("coverUrl") or station.get("logo"),
    }


async def _revma(hass: HomeAssistant, station: dict[str, Any]) -> dict[str, Any] | None:
    """Tytuł z publicznego API Revma (Mega Radio, Radio 357): '-' albo brak wykonawcy = przerwa (reklamy, zapowiedzi)."""
    session = async_get_clientsession(hass)
    url = f"https://www.revma.com/api/stations/{station['revma']}/now_playing/"
    async with session.get(url, headers={"User-Agent": USER_AGENT}, timeout=ClientTimeout(total=8)) as resp:
        if resp.status != 200:
            return None
        d = await resp.json(content_type=None)
    artist, title = (d.get("artist") or "").strip(), (d.get("title") or "").strip()
    if not title or title == "-" or title.upper() == "AD":
        return {"artist": "", "title": "", "cover": station.get("logo"), "gap": True}
    return {"artist": artist, "title": title, "cover": d.get("thumb") or station.get("logo")}


async def _icy(hass: HomeAssistant, station: dict[str, Any]) -> dict[str, Any] | None:
    """Czyta jeden blok metadanych ICY ze strumienia (kilkadziesiąt kB)."""
    session = async_get_clientsession(hass)
    url = station.get("mp3") or station.get("aac")
    headers = {"Icy-MetaData": "1", "User-Agent": USER_AGENT}
    async with session.get(url, headers=headers, timeout=ClientTimeout(total=12, sock_read=8)) as resp:
        if resp.status != 200:
            return None
        metaint = int(resp.headers.get("icy-metaint", "0") or 0)
        if not metaint:
            return None
        await resp.content.readexactly(metaint)
        n = (await resp.content.readexactly(1))[0] * 16
        raw = (await resp.content.readexactly(n)).decode("utf-8", "ignore") if n else ""
    m = re.search(r"StreamTitle='(.*?)';", raw, re.S)
    text = (m.group(1) if m else "").replace("\ufeff", "").strip()
    if not text:
        return None
    if text.upper() in ("AD", "-"):   # znacznik reklamy w metadanych strumienia
        return {"artist": "", "title": "", "cover": None, "gap": True}
    if text.isupper():  # Eurozet nadaje tytuły WIELKIMI LITERAMI
        text = text.title()
    artist, _, title = text.partition(" - ")
    if not title:
        artist, title = "", text
    return {"artist": artist.strip(), "title": title.strip(), "cover": None}


async def async_now_playing(hass: HomeAssistant, station: dict[str, Any]) -> dict[str, Any]:
    """Zwraca {artist, title, cover}; wynik jest buforowany przez NOW_PLAYING_TTL sekund."""
    cache: dict[str, tuple[float, dict[str, Any]]] = hass.data[DOMAIN].setdefault("now", {})
    hit = cache.get(station["id"])
    if hit and time.monotonic() - hit[0] < NOW_PLAYING_TTL:
        return hit[1]
    try:
        meta = station.get("meta")
        res = await (_rmfon(hass, station) if meta == "rmfon" else _revma(hass, station) if meta == "revma" else _icy(hass, station))
    except (ClientError, TimeoutError, ValueError, KeyError, OSError):
        res = None
    out = res or {"artist": "", "title": "", "cover": None}
    cache[station["id"]] = (time.monotonic(), out)
    return out
