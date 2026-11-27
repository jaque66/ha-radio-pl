"""Stacje w przeglądarce multimediów HA (działa z każdym odtwarzaczem)."""

from __future__ import annotations

from homeassistant.components.media_player import MediaClass
from homeassistant.components.media_source import BrowseMediaSource, MediaSource, MediaSourceItem, PlayMedia
from homeassistant.core import HomeAssistant
from homeassistant.exceptions import HomeAssistantError

from . import find_station, stream_url, _entry
from .const import CONF_FORMAT, DEFAULT_FORMAT, DOMAIN


async def async_get_media_source(hass: HomeAssistant) -> MediaSource:
    return RadioMediaSource(hass)


class RadioMediaSource(MediaSource):
    name = "Radio RMF ON i ZET"

    def __init__(self, hass: HomeAssistant) -> None:
        super().__init__(DOMAIN)
        self.hass = hass

    async def async_resolve_media(self, item: MediaSourceItem) -> PlayMedia:
        entry = _entry(self.hass)
        fmt = (entry.options.get(CONF_FORMAT) if entry else None) or DEFAULT_FORMAT
        url, mime = stream_url(find_station(self.hass, item.identifier), fmt)
        return PlayMedia(url, mime)

    async def async_browse_media(self, item: MediaSourceItem) -> BrowseMediaSource:
        coord = self.hass.data.get(DOMAIN, {}).get("coordinator")
        if coord is None or not coord.data:
            raise HomeAssistantError("Lista stacji nie jest jeszcze dostępna")
        data = coord.data
        ident = item.identifier or ""

        def station_item(s: dict) -> BrowseMediaSource:
            return BrowseMediaSource(
                domain=DOMAIN,
                identifier=s["id"],
                media_class=MediaClass.MUSIC,
                media_content_type="audio/mpeg",
                title=s["name"],
                can_play=True,
                can_expand=False,
                thumbnail=s.get("logo"),
            )

        if ident.startswith("g:"):
            group = ident[2:]
            kids = [station_item(s) for s in data["stations"] if group in s["groups"]]
            return BrowseMediaSource(
                domain=DOMAIN,
                identifier=ident,
                media_class=MediaClass.DIRECTORY,
                media_content_type="",
                title=group,
                can_play=False,
                can_expand=True,
                children=kids,
                children_media_class=MediaClass.MUSIC,
            )
        kids = [
            BrowseMediaSource(
                domain=DOMAIN,
                identifier=f"g:{g['name']}",
                media_class=MediaClass.DIRECTORY,
                media_content_type="",
                title=f"{g['provider']} · {g['name']}",
                can_play=False,
                can_expand=True,
            )
            for g in data["groups"]
        ]
        return BrowseMediaSource(
            domain=DOMAIN,
            identifier=None,
            media_class=MediaClass.DIRECTORY,
            media_content_type="",
            title=self.name,
            can_play=False,
            can_expand=True,
            children=kids,
            children_media_class=MediaClass.DIRECTORY,
        )
