# HomeStar 4000+ v1.5.0 — test report

Base: verified GitHub v1.4.0 commit d4b3c648c6038e641a9e37e8e1a77636f6c1d936, JS blob cbe1a9e70a000694dd8b4d63678014a572c6644b.

Local Chromium/Playwright tests with mock HA:
- `node --check homestar-4000.js`: PASS.
- `tests/smoke.py`: PASS.
- `tests/v120.py`: PASS.
- `tests/v130.py`: PASS (user/device persistence, migration, conflict handling).
- `tests/v140.py`: PASS (updated for intentional modal and dropdown changes; sorting, pointer drag, transport, queue and nested browse, sports cache and fallback, thermal states and motion).
- `tests/v150.py`: PASS (dashboard selection and non-admin restrictions, installed custom icon namespace, section navigation, sorting dialogs, power service capability, playback controls fit in landscape and portrait, 5-team dynamic rows, 10-team pagination, links without persistent underlines, ten climate zones fit in landscape, LCARS labels, lower elbow/ticker clearance, original motion behavior).

Read-only HA inspection confirmed six HomeStar views, ten climate rooms, eleven light groups, current dashboard metadata including `mdi:home-heart` and installed custom icon prefixes, and five local moon GIFs. No live commands, files or dashboard changes made.

Limitations: these are simulated browser tests using fallback fonts, not live HA or actual iOS/Android render tests. Native icon picker is offered only if registered by the HA frontend; dropdown otherwise includes existing dashboard icons and common MDI choices. The mock does not render actual HA icons. Larger media layouts retain scroll fallback at extreme densities; separate queue/library lists can scroll. Activity arrows pulse only when exposed state indicates activity; idle systems do not pulse. Verify custom fonts, unusually long team names and live mobile layout. Modern theme, moon phase display and Marketplace packaging are deferred roadmap items, not delivered functionality.
