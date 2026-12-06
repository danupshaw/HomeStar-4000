# HomeStar 4000+ v1.4.0 — test report

Built from GitHub release/v1.3.0 JS blob `1a41eb42d2ea5cabaade6800973d119879a92fbf`.

Local tests (Chromium/Playwright mock HA, not actual device actions):
- `node --check homestar-4000.js`: PASS.
- `tests/smoke.py`: PASS (updated expected media popup and optional page behavior).
- `tests/v120.py`: PASS (original controls, selectors, calendar, cameras/media overflow, lighting editor, sports/relay, motion and swipe; updated native media fallback test).
- `tests/v130.py`: PASS (migration, account isolation, device scope, conflict rejection, dense media and sports; expected ten classic landscape sports rows).
- `tests/v140.py`: PASS (sync counts/placement; shortcut discovery, disable/re-enable, icon; ordered media and cameras and real pointer drag; floating save presence; mocked next/volume, MA queue and nested browse; opt-in active media; 10-team grid/team links; sports pointer reorder; relay preference, TT fallback, recovery and stale rejection; LCARS curved elbows, real thermal state, light bullets removed; motion-off fallback).
- Rendered landscape sports and LCARS and media popup previews inspected; no bundled fonts (tests use fallback fonts) or real sports results.

Limitations: live Home Assistant browser execution and actual commands were not run; read-only inspection confirmed existing TeamTracker fields and Music Assistant get_queue action schema. User must verify capability-dependent features, real HA dashboard discovery, synchronization and mobile behavior. Optional original weather GIFs require a local asset pack (personal-use terms); the pack was not redistributed or rendered in this test. Eight sports rows remain for portrait/LCARS and unusually long team names to preserve size and readability. Detailed sports/camera popups, full LCARS master system schematic, and GUI relay provisioning are deferred. Some data-driven LCARS indicators depend on exposed HA attributes and registry metadata. No live HA config, entities, automations or devices changed.
