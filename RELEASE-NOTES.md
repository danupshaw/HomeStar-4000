## HomeStar 4000+ 2.4.2

**After updating, open HomeStar first on the browser you used with 2.4.1.** Keep its site data and allow settings to finish syncing before opening another display. Existing preferences and backups stay in place.

- HomeStar saves registry bindings with shared Home Assistant preferences or the browser's device-specific settings. If an entity is renamed, a different device taking its old ID cannot inherit an established selection.
- In **Settings → Dashboard configuration & profiles → Review saved references**, check **Inferred matches** if you replaced devices before tracking began. HomeStar leaves conflicting references inactive until you confirm the intended resource.

No Companion update is required.

## Verification

The browser tests cover two independent browser contexts using one simulated Home Assistant account, renames, reuse of old IDs, removal and private overrides. A first observation cannot establish what used an address before any records existed.
