"""Kagi web search + extract + enriched search plugin.

Registers the Kagi WebSearchProvider (search/extract) and a bonus
``kagi_enriched_search`` tool that exposes all Kagi v1 enrichment data
(infoboxes, adjacent questions, interesting finds, related searches, etc.)
that the standard Hermes search contract strips out.

Relative imports only: the plugin is loaded as ``hermes_plugins.<slug>`` by
the plugin loader and as a scratch module by ``hermes plugins validate``, so
a hard-coded ``hermes_plugins.web_kagi`` path breaks the capability probe.
"""

from __future__ import annotations

from agent.web_search_provider import get_provider_env


def _check_kagi_available() -> bool:
    """Return True when KAGI_API_KEY resolves for the active profile."""
    return bool(get_provider_env("KAGI_API_KEY"))


def register(ctx) -> None:
    """Register the Kagi provider and enriched-search tool."""
    # Lazy imports so the sibling modules have been set up by
    # importlib when __init__.py exec_module runs them.
    from .provider import KagiWebSearchProvider
    from .tools import (
        KAGI_ENRICHED_SEARCH_SCHEMA,
        _handle_kagi_enriched_search,
    )

    ctx.register_web_search_provider(KagiWebSearchProvider())

    ctx.register_tool(
        name="kagi_enriched_search",
        toolset="web",
        schema=KAGI_ENRICHED_SEARCH_SCHEMA,
        handler=_handle_kagi_enriched_search,
        check_fn=_check_kagi_available,
        emoji="🔎",
    )
