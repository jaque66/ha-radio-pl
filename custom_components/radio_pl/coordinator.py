"""Pobieranie i buforowanie listy stacji."""

from __future__ import annotations

from datetime import timedelta
import json
import logging
from typing import Any

from aiohttp import ClientError, ClientTimeout

from homeassistant.core import HomeAssistant
from homeassistant.helpers.aiohttp_client import async_get_clientsession
from homeassistant.helpers.storage import Store
from homeassistant.helpers.update_coordinator import DataUpdateCoordinator

from .const import (
    DOMAIN,
    REFRESH_INTERVAL_HOURS,
    RMFON_APP_URL,
    STORAGE_KEY,
    STORAGE_VERSION,
    USER_AGENT,
)
from .stations import eurozet_stations, group_order, other_stations, parse_rmfon

_LOGGER = logging.getLogger(__name__)


class RadioCoordinator(DataUpdateCoordinator[dict[str, Any]]):
    """Lista stacji RMF ON (z serwisu) + Eurozet (wbudowana). Przy braku sieci używa kopii z dysku."""

    def __init__(self, hass: HomeAssistant, entry) -> None:
        super().__init__(
            hass,
            _LOGGER,
            name=DOMAIN,
            config_entry=entry,
            update_interval=timedelta(hours=REFRESH_INTERVAL_HOURS),
        )
        self._store: Store = Store(hass, STORAGE_VERSION, STORAGE_KEY)

    async def _async_update_data(self) -> dict[str, Any]:
        session = async_get_clientsession(self.hass)
        rmf: dict[str, Any] | None = None
        try:
            async with session.get(
                RMFON_APP_URL, headers={"User-Agent": USER_AGENT}, timeout=ClientTimeout(total=25)
            ) as resp:
                resp.raise_for_status()
                rmf = json.loads(await resp.text())
            await self._store.async_save({"rmf": rmf})
            self.update_interval = timedelta(hours=REFRESH_INTERVAL_HOURS)
        except (ClientError, TimeoutError, ValueError) as err:
            _LOGGER.warning("Nie udało się pobrać listy stacji RMF ON (%s), używam kopii z dysku", err)
            self.update_interval = timedelta(minutes=5)   # po błędzie (np. brak sieci tuż po starcie) spróbuj szybciej
            saved = await self._store.async_load()
            rmf = (saved or {}).get("rmf")
        stations = eurozet_stations() + other_stations()
        cats: list[str] = []
        if rmf:
            stations = parse_rmfon(rmf) + stations
            cats = [c["name"] for c in rmf.get("categories", []) if c.get("ids") and c.get("id") != "wszystkie-stacje"]
        return {
            "stations": stations,
            "groups": group_order(stations, cats),
            "by_id": {s["id"]: s for s in stations},
        }
