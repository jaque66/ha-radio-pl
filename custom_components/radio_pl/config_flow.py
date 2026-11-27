"""Konfiguracja: wybór domyślnych urządzeń i formatu strumienia."""

from __future__ import annotations

from typing import Any

import voluptuous as vol

from homeassistant.config_entries import ConfigEntry, ConfigFlow, ConfigFlowResult, OptionsFlow
from homeassistant.core import callback
from homeassistant.helpers import selector

from .const import (
    CONF_CONTENT_TYPE,
    CONF_FORMAT,
    CONF_TARGETS,
    DEFAULT_CONTENT_TYPE,
    DEFAULT_FORMAT,
    DOMAIN,
    FORMAT_AAC,
    FORMAT_MP3,
)


def _schema(opts: dict[str, Any]) -> vol.Schema:
    return vol.Schema(
        {
            vol.Optional(CONF_TARGETS, default=opts.get(CONF_TARGETS, [])): selector.EntitySelector(
                selector.EntitySelectorConfig(domain="media_player", multiple=True)
            ),
            vol.Required(CONF_FORMAT, default=opts.get(CONF_FORMAT, DEFAULT_FORMAT)): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=[FORMAT_MP3, FORMAT_AAC],
                    translation_key="format",
                    mode=selector.SelectSelectorMode.DROPDOWN,
                )
            ),
            vol.Required(CONF_CONTENT_TYPE, default=opts.get(CONF_CONTENT_TYPE, DEFAULT_CONTENT_TYPE)): selector.SelectSelector(
                selector.SelectSelectorConfig(
                    options=["music", "audio/mpeg"],
                    translation_key="content_type",
                    mode=selector.SelectSelectorMode.DROPDOWN,
                )
            ),
        }
    )


class RadioConfigFlow(ConfigFlow, domain=DOMAIN):
    VERSION = 1

    async def async_step_user(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        if user_input is not None:
            return self.async_create_entry(title="Radio RMF ON i ZET", data={}, options=user_input)
        return self.async_show_form(step_id="user", data_schema=_schema({}))

    @staticmethod
    @callback
    def async_get_options_flow(config_entry: ConfigEntry) -> OptionsFlow:
        return RadioOptionsFlow()


class RadioOptionsFlow(OptionsFlow):
    async def async_step_init(self, user_input: dict[str, Any] | None = None) -> ConfigFlowResult:
        if user_input is not None:
            return self.async_create_entry(data=user_input)
        return self.async_show_form(step_id="init", data_schema=_schema(dict(self.config_entry.options)))
