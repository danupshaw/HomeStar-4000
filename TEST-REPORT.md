# HomeStar 4000+ v1.7.0 — test report

Base: v1.6.0 commit 14edcc0b1632cb314bcdf687a7817e0c10f9e336, JS blob eda89529d1082e8562c2393dd4e5949c312147d0.

- JavaScript syntax: PASS.
- Existing six browser suites (smoke, v120, v130, v140, v150, v160): PASS.
- v170: PASS — real nested SVG geometry modeled after HA ha-icon/ha-svg-icon, LCARS landscape and portrait, WeatherStar host centering, saved shortcut path and icon, weather astronomy retained.
- Official repository logo: approved image resized to 512×512 PNG, referenced from README; no runtime dependency or change to Cottage Dash icon.

Tests simulate HA data and the nested HA icon component; actual live HA rendering still needs user verification. No live configuration or devices changed. Modern theme research remains planning only.

# HomeStar 4000+ v1.6.0 — test report

Base: v1.5.0 commit b8d37ee7ea01861029df755a65b1e3bd235b803c.

- JavaScript syntax: PASS.
- Existing five suites (smoke, v120, v130, v140, v150): PASS.
- v160: PASS — HA phase sensor and astronomical fallback at known new/full moon dates, local and remote solar location behavior, unavailable solar data, landscape and portrait weather layouts, shortcut bounding-box centering, adaptive sports typography, increased logo gap, sticky entity navigation and back-to-top behavior.

Read-only inspection confirmed the HA moon-phase sensor; no live device or configuration changes. Tests use simulated HA data, fallback fonts, and mock icon elements. Real HA icon geometry, host scrolling behavior, installed GIFs and iOS/Android display remain to be verified. Lunar illumination is a low-order approximation, not precision astronomical ephemeris. The modern theme remains planned.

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
