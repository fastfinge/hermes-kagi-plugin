# Changelog

## 1.2.0 — 2026-12-02

Catalog admission pass (submission to the official Hermes plugin catalog).

- **Renamed** the plugin to `web-kagi-enriched` (manifest `name`, install
  directory). The catalog key `web-kagi` is held by another Kagi plugin, and two
  plugins cannot share a manifest name / module slug. The registered web
  provider is still `kagi`, so `web.backend: "kagi"` is unchanged.
- **Credentials**: `KAGI_API_KEY` is now resolved through
  `agent.web_search_provider.get_provider_env` instead of `os.getenv`, so a
  multiplexing gateway reads the served profile's key (catalog rule 11).
- **Imports**: `__init__.py` uses relative imports, so the plugin loads both as
  `hermes_plugins.<slug>` and under the validator's scratch module;
  the old hard-coded `hermes_plugins.web_kagi` path failed the capability probe.
- **Manifest**: added `requires_hermes: ">=0.18.0"`, `provides_tools`,
  `requires_env` (with secret metadata), `license`, `homepage`, `tags`, and
  `manifest_version: 2`.
- **README**: added the privacy/disclosure section, the profile-scoped key note,
  and the provider-name collision warning with the `web-kagi` entry.

## 1.1.0 — 2026-05-21

- Added the `kagi_enriched_search` tool (infoboxes, adjacent questions,
  interesting finds, related searches, categorized results).
- Fixed the tool schema to use OpenAI function-calling format.

## 1.0.0 — 2026-05-15

- Initial release: Kagi v1 search and extract provider for Hermes Agent.
