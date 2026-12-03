# HomeStar 4000+ v1.2.0 validation

## Passed locally

- `node --check homestar-4000.js`
- `CHROMIUM_PATH=/usr/bin/chromium python tests/smoke.py` — baseline screens, light group display, fans, native media/camera dialogs, theme switch, page enable/order and pointer drag, mock ESPN parser, weather.
- `CHROMIUM_PATH=/usr/bin/chromium python tests/v120.py` — preservation of stored v1.1 preferences, removed weather rows, motion On and Follow device under simulated reduced motion, horizontal/vertical/multitouch event discrimination and bubbling, immediate camera/media/calendar saving, all calendar lengths 1–5 and multi-calendar aggregation with source labels and partial failures, 10 media/12 cameras per set plus pagination in landscape/portrait, camera URL caching, existing lighting editor preload, rename, fixture room relocation, entity save preservation, offline team selection with simulated failed fetch, optional HA REST relay response parsing, detailed LCARS page navigation.
- Personalized dashboard: existing four views match the inspected live dashboard structurally (canonical JSON digest 35d34fb5); the two added views duplicate the established main-card configuration. All 11 original fixture definitions and 67 room mappings are retained. Generic repository YAML uses illustrative IDs only.

## Remaining live validation

- iPhone Companion app and iOS WebKit; Android Fully Kiosk gestures, animations, explicit dashboard tabs. The old CSS disabled animations when reduced motion was detected; that is a plausible cause, not verified on the actual phone. Parent capture-phase listeners and native OS edge gestures may remain outside a custom card's control.
- Live calendar API, camera thumbnail/stream access, device More Info dialogs and metadata. Mocked data used; no live device commands issued.
- ESPN live schedule access and optional `rest_command.homestar_espn` relay. The development container could not resolve the ESPN host; browser tests used simulated network failure and mock relay responses. Team directory selection is available without an online request; live scores still require data access.
- Actual HA rendering with installed Star4000 fonts, LCARS refinement and accessibility.
- GitHub Actions workflow is included; local passes are not a claim of a successful remote CI run.

No changes were made to the live HA dashboard, resource, devices, automations or REST command configuration during development.
