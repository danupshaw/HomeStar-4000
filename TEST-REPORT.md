# HomeStar v1.3.0 verification

Local validation in Chromium using simulated HA and ESPN data, not a live HA login or device control.

- Node JavaScript syntax check: passed.
- Generic smoke suite: passed.
- Previous v1.2 regression suite, with expectations updated for the changed grids/score formatting: passed. Motion, swipe, calendar, media/camera selection and overflow, lighting edits, page selection, sports/relay and LCARS retained.
- v1.3 suite: passed. Authenticated mock per-user store; separate Alice/Bob data; same-account restoration without browser data; explicit legacy import, conflict preservation, per-category device-only overrides, returning to shared scope, detection of an intervening remote save, 18-player grid and overflow, title scrolling, 8-team grid and overflow, full year, score labels, link and logo element, team order, LCARS navigation, mocked WNBA/NCAA directory and season-type fallbacks, live score state.
- Rendered screenshots reviewed; tightened dense landscape rows to eliminate observed top/bottom clipping. Browser previews use simulated values/fallback fonts and no real camera artwork.

Limitations: HA frontend user-data API is verified in upstream source but no live read/write under your login was performed. The API does not offer atomic compare-and-swap. Migration requires explicit import on your preferred browser. Actual iOS/Android render and native dialogs, real ESPN schedules and logo downloads, live-game refresh, cross-device persistence and HA restart remain to verify. The ESPN endpoints were not accessible via the research tool; reason not established. No claim of a confirmed provider fix for missing WNBA/NCAA results.

No live HA settings or devices were changed.
