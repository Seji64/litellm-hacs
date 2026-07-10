# LiteLLM for Home Assistant

A [HACS](https://hacs.xyz)-installable Home Assistant integration for self-hosted
[LiteLLM](https://docs.litellm.ai/) proxies (and any OpenAI-compatible endpoint).

It fills the gap left by `openai_conversation` (hardcoded to OpenAI's hosted API)
and `open_router` (hardcoded to the OpenRouter host): point a conversation agent
or AI Task at your own proxy, with an optional API key for proxies that run
unauthenticated on a trusted network.

> This is the custom-component distribution of Home Assistant core
> [PR #172960](https://github.com/home-assistant/core/pull/172960). Install it via
> HACS until the integration ships in Home Assistant Core. This version additionally
> includes the **AI Task** platform, which is deferred to a follow-up in the core PR.

## Features

- **Conversation** agents backed by any model your proxy exposes
- **AI Task** (`GENERATE_DATA`) with structured output and image/PDF attachments
- User-configurable base URL, auto-normalized to end with `/v1`
- Optional API key (for unauthenticated proxies, leave it blank)
- Model discovery via the OpenAI-compatible `/v1/models` endpoint
- Availability tracking that pings the proxy and recovers quickly when it returns
- Tool calling, attachments/vision, and structured output

## Installation (HACS)

1. In Home Assistant, go to **HACS → three-dot menu → Custom repositories**.
2. Add `https://github.com/luismalves/litellm-hass` with category **Integration**.
3. Search for **LiteLLM** in HACS, install it, and restart Home Assistant.
4. Go to **Settings → Devices & Services → Add Integration → LiteLLM**.

Requires Home Assistant **2025.9** or newer.

### Manual installation

Copy `custom_components/litellm` into your Home Assistant `config/custom_components/`
directory and restart.

## Configuration

1. **Add the integration**: enter your proxy base URL (e.g. `http://localhost:4000`)
   and, optionally, an API key. The URL is normalized to end with `/v1`.
2. **Add a conversation agent**: pick a model, an optional prompt template, and
   which Home Assistant LLM APIs (tools) it may use.
3. **Add an AI Task**: pick a model. Use it from automations/scripts via the
   `ai_task.generate_data` action. For structured output, choose a model that
   supports JSON-schema structured outputs.

## License

Apache-2.0. Derived from Home Assistant Core.
