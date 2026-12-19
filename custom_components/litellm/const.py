"""Constants for the LiteLLM integration."""

import logging

from homeassistant.const import CONF_LLM_HASS_API, CONF_PROMPT
from homeassistant.helpers import llm

DOMAIN = "litellm"
LOGGER = logging.getLogger(__package__)

# Custom HTTP headers sent with every request to the proxy. Defined locally
# instead of importing CONF_HEADERS from homeassistant.const so the component
# also works on HA versions that do not ship that constant yet. The value
# matches homeassistant.const.CONF_HEADERS ("headers").
CONF_HEADERS = "headers"

# LiteLLM proxies may run without authentication. The OpenAI client requires a
# non-empty API key, so we send a placeholder when the user did not provide one.
PLACEHOLDER_API_KEY = "sk-no-key-required"

RECOMMENDED_CONVERSATION_OPTIONS = {
    CONF_LLM_HASS_API: [llm.LLM_API_ASSIST],
    CONF_PROMPT: llm.DEFAULT_INSTRUCTIONS_PROMPT,
}
