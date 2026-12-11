# 3.0.0 identity architecture — development checkpoint

Discover dynamically. Identify persistently. Configure individually. Never hardcode the user's installation.

The pure identity kernel separates available registry inventory from preferences, binds newly chosen entities to entity-registry IDs, distinguishes unavailable/disabled/removed/uncertain, and rejects entity-ID reuse and cross-installation resolution. Migration is a dry-run journal: legacy references need a verified historical registry binding or explicit user review, not a current entity-name match. Preserve original YAML and all preference scopes. The kernel is not yet connected to the distributed card or preference writes. No migration is executed automatically in this checkpoint.

Next integration gates: subscribe to registry changes with teardown, establish installation namespace, persist identity references in shared/device scopes, explicit review and atomic recoverable migration, resolve all entity-bearing fields (including room/area bindings, group maps, timer device keys and ticker ordering), update copy/share/import/export, minimal strategy YAML, no-device UI, privacy release checks, full old-version browser regressions and real installation acceptance.

No private mappings or configuration belong in the repository. Synthetic IDs in tests only. Do not publish 3.0.0 until these gates and the Companion timer integration are complete.

## Source hygiene checkpoint

The development branch removes literal sun/moon entity defaults. Solar discovery requires a unique eligible sun entity with solar-event attributes; lunar discovery uses the Moon integration registry platform and falls back to the existing internal phase calculation. Explicit configuration is never replaced with a different entity. The example YAML is installation-neutral. A focused literal-reference guard checks the distributable frontend and default YAML; it does not prove absence of all private information or cover generated assets, screenshots, arbitrary strings or all ID types. Full source and release review remains mandatory.
