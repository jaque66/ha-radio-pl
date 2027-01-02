"""Czujnik "co gra": na których urządzeniach gra jaka stacja (wspólny dla wszystkich ekranów)."""

from __future__ import annotations

from typing import Any

from homeassistant.components.sensor import SensorEntity
from homeassistant.config_entries import ConfigEntry
from homeassistant.core import HomeAssistant, callback
from homeassistant.helpers.dispatcher import async_dispatcher_connect
from homeassistant.helpers.entity_platform import AddEntitiesCallback

from .const import DOMAIN, SENSOR_ENTITY_ID, SIGNAL_ACTIVE, TV_BROWSER


async def async_setup_entry(hass: HomeAssistant, entry: ConfigEntry, async_add_entities: AddEntitiesCallback) -> None:
    async_add_entities([RadioNowPlaying(hass, entry)])


class RadioNowPlaying(SensorEntity):
    _attr_icon = "mdi:radio"
    _attr_name = "Radio PL gra teraz"
    _attr_should_poll = False

    def __init__(self, hass: HomeAssistant, entry: ConfigEntry) -> None:
        self.hass = hass
        self._attr_unique_id = f"{entry.entry_id}_now_playing"
        self.entity_id = SENSOR_ENTITY_ID

    async def async_added_to_hass(self) -> None:
        self.async_on_remove(async_dispatcher_connect(self.hass, SIGNAL_ACTIVE, self._changed))

    @callback
    def _changed(self) -> None:
        self.async_write_ha_state()

    def _players(self) -> dict[str, dict[str, Any]]:
        data = self.hass.data.get(DOMAIN) or {}
        by_id = (data.get("coordinator").data or {}).get("by_id", {}) if data.get("coordinator") else {}
        out = {}
        for eid, sid in (data.get("active") or {}).items():
            st = by_id.get(sid)
            if st:
                out[eid] = {"station": sid, "name": st["name"], "logo": st.get("logo"), "confirmed": eid in (data.get("confirmed") or set())}
        return out

    @property
    def native_value(self) -> str:
        names = sorted({p["name"] for p in self._players().values()})
        return ", ".join(names) if names else "nic nie gra"

    @property
    def extra_state_attributes(self) -> dict[str, Any]:
        players = self._players()
        from datetime import datetime, timezone

        sl = {eid: datetime.fromtimestamp(end, tz=timezone.utc).isoformat() for eid, end in ((self.hass.data.get(DOMAIN) or {}).get("sleep") or {}).items()}
        return {"players": players, "count": len(players), "tv": (self.hass.data.get(DOMAIN) or {}).get("tv"), "sleep": sl, "alias": {k: v[0] for k, v in TV_BROWSER.items()}}
