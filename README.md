# The Home Channel / HomeStar 4000+

<img src="icon.png" alt="The Home Channel official logo" width="160">

A full-screen rotating interactive Home Assistant dashboard inspired by classic local weather broadcasts. Runs as a frontend custom card without Docker, an additional server, public HA exposure, or long-lived access tokens. Version 1.3.0 adds authenticated per-user shared settings, per-device overrides, migration and backup, denser media/sports screens and curved LCARS styling.

## Screens

| Screen | What it does |
|---|---|
| Indoor Conditions | One or two thermostats; room temperature and humidity with configurable averaging and unavailable/dead-battery fallback |
| Lights On | Room-organized individual lights, native/virtual fixtures, room and fixture controls |
| Fans | Animated icons, on/off, speed and native controls |
| Doors & Locks | Open doors, unlocked locks and unavailable security sensors; status only |
| Calendar | Select multiple calendars, 1–5 days including today, timed/all-day events and calendar-source labels |
| Now Playing | Up to 18 players per set, artwork, track, artist, album and status; tap for detailed playback controls with native fallback |
| Cameras | Up to 12 cameras per set, three-minute snapshot buckets, native live dialog where supported |
| Sports Scores | Selected teams, last completed game and next scheduled game with dates, opponents and available scores |
| Current Weather | Location, animated icon, temperature, wind, humidity, dew point, visibility and pressure where available |

## Installation

1. Copy `homestar-4000.js` to `/config/www/` using File Editor or Studio Code Server. For a new install, create the `www` folder if necessary.
2. In Settings > Dashboards > Resources, register `/local/homestar-4000.js?v=1.7.0` as a JavaScript module. On upgrade, edit the existing resource (do not duplicate it); remove leading/trailing whitespace.
3. For a new dashboard, use the included `dashboard.example.yaml` in its Raw configuration editor. This generic example uses illustrative entity IDs: replace these, or choose actual entities in Entities. The main card requires `climate` and `rooms` (an empty room array is allowed). The main card, Entities, Lighting Groups and Room Mapping views share the same base configuration. Keep `swipe_nav: {enable: false}` at dashboard root to disable the installed swipe-navigation extension for this dashboard only.
4. Save and refresh Home Assistant. Six dashboard views are included: HomeStar, Settings, Entities, Sports, Lighting Groups and Room Mapping.
5. Optional: obtain Star4000 fonts from [TWC Classics](https://twcclassics.com/downloads.html), subject to their terms. Install original `Star4000.ttf`, `Star4000 Large.ttf`, `Star4000 Large Compressed.ttf` and `Star4000 Extended.ttf` in `/config/www/homestar-fonts/`. The existing fonts can be retained. No fonts are bundled; fallbacks work.

## Upgrade from v1.1.0, v1.2.0 or v1.3.0

Back up the current JS and dashboard raw YAML. Replace JS and update the resource URL to `/local/homestar-4000.js?v=1.4.0`. Only if upgrading from v1.1.0, update dashboard YAML with the two editor views, using the same base configuration. If v1.2 or v1.3 is installed, retain your existing YAML. Existing single-calendar `calendar` remains supported; optional `calendars` and `calendar_days` override it. Defaults remain three days. Existing v1.2 preferences remain in the old browser storage until you explicitly import them from Settings → Settings synchronization. Upgrade your primary device first. Do not clear site data before import. Shared settings are stored by Home Assistant per authenticated user; see migration below. Camera/media/calendar changes now save immediately. Other entity edits require Save changes. No changes to HA devices or automations are made on install. Rollback: restore the prior JS/YAML and resource URL, using a cache-busting query value if needed.

## Use

- Navigation: Left/right arrow or horizontal swipe inside HomeStar moves between information pages. Up/down or the title opens the page list. Space or the footer play/pause button pauses/resumes. Tapping an entity opens its HA native More Info dialog and pauses the slideshow. Tapping HA tabs switches dashboard views. Native OS edge gestures and parent capture-phase event handlers may be outside the card's control.
- Settings: change branding, scanlines, time format, duration, fade, theme, weather location and ticker. Select and reorder pages by drag handle or arrow controls. Motion setting defaults to On to restore ticker/icon motion even if the device reports Reduce Motion; choose Follow device setting or Off to suppress it. Restore defaults clears local overrides, so do not use it during an upgrade unless intended.
- Entities: select thermostats, room sensor sets, individual lights, fans, security contacts/locks, media, cameras, calendars and ticker entities. Camera/media/calendar choices and calendar days save immediately, with visible selected counts. Other edits require Save changes. Separate lighting editor overrides are preserved by unrelated entity saves.
- Calendar: select any available calendar entities and 1–5 days (including today). Merged events retain source labels when multiple calendars are selected. Individual request failures display a warning without hiding successful calendars. Times use the HA time zone.
- Lighting Groups: edit existing HomeStar fixture definitions, add native groups or virtual groups, rename, assign display room, select virtual members and remove a definition. Native group membership is read-only. Empty/overlapping/invalid groups cannot be saved. Existing definitions load automatically from YAML or saved overrides. See [lighting configuration](docs/EDITOR-CONCEPTS.md).
- Room Mapping: move a fixture and its members together, assign individual lights to display rooms, add room labels and filter assignments. Moving a member separately may split a fixture, so it displays as individual lights until reunited. These changes do not modify HA areas or native groups. Save explicitly. Stale edits are rejected instead of overwriting newer lighting changes.
- Cameras: choose stream-capable entities if you want live video. Up to 12 thumbnails per set, no grid scrolling; next/previous set buttons reveal more cameras and pause the slideshow. Snapshot URLs are cached per three-minute bucket; the camera integration and browser determine actual fetch timing. Tap to open native More Info live video if supported. Missing images show placeholders. No camera data goes to sports/weather providers.
- Media: up to 18 devices per set, artwork, track, separate artist/album and status. Tap a tile for native volume/playback controls. More devices are available via next/previous set controls. Inline transport and slider controls were removed to fit more players. Artwork/metadata and native control availability depend on HA integration support.
- Sports: select a league and filter built-in team names or abbreviations immediately. Find teams searches the remote directory. Manual abbreviation or ID is optional. Built-in catalog covers many NFL/NBA/MLB/NHL/MLS teams plus a starter selection for college, WNBA and Premier League; not an exhaustive/live roster list. No team is preselected. Non-numeric abbreviations resolve through ESPN's team detail endpoint, numeric catalog IDs skip that request. Public ESPN schedules are unofficial, cached for 5 minutes (60 seconds for a known live game while the sports page is displayed), and adjacent seasons are tried when necessary. Missing scores/dates are not fabricated. The offline directory does not require ESPN access, but game data does. See the optional relay below.
- Current Weather follows the ticker weather location; home uses configured HA weather/sun and optional weather sensors. Alternate locations use Open-Meteo; only location query/coordinates are sent. Missing readings use a dash. Ceiling and feels-like rows are omitted.

## Theme engine

The `HS_THEMES` registry, `data-theme` and `data-page` scoped CSS keep presentation separate from page registry, entity controls and state. WeatherStar remains default. LCARS now includes a functional navigation rail, nine subsystem palettes, page-specific panels, status labels and live counts. No Star Trek assets are bundled. Additional themes can register stable IDs and styles. More elaborate subsystem-specific graphics and layouts remain future refinements. Animated fans, sun, clouds, rain and the ticker respect the HomeStar motion setting.

## Optional sports relay — if direct browser access fails

The offline directory fixes team selection but cannot provide live scores offline. If ESPN requests fail in your browser, merge the included `sports-relay.example.yaml` into your existing `configuration.yaml` under `rest_command:` (do not create duplicate root keys). Back up the config, validate it, then restart/reload REST commands using normal HA methods. HomeStar detects `rest_command.homestar_espn` and calls it through HA's authenticated WebSocket API. The action sends only GET requests to a fixed ESPN HTTPS host, with a strictly allowlisted league/team/schedule path; it never sends HA entity data. This avoids browser CORS restrictions without another server or paid API key. HA itself must still reach ESPN. The optional relay is not installed automatically.

References: [Home Assistant RESTful Command](https://www.home-assistant.io/integrations/rest_command/), [WebSocket API](https://developers.home-assistant.io/docs/api/websocket/), [ESPN endpoint reference](https://github.com/ahump20/public-espn-api), [public team ID reference](https://github.com/silasmcnutt/Sports-Calendar-Creator#team-ids). Team directory entries are factual names/identifiers rather than live roster guarantees. ESPN's undocumented endpoints may change or be blocked.

## Distribution and privacy

Source is maintained in a private GitHub repository. The generic YAML is intended for eventual distribution; the personalized dashboard YAML, live screenshots, fonts and tokens should not be published. Formal GitHub releases, Marketplace/HACS packaging and asset redistribution/license review remain future work. See [the roadmap](ROADMAP.md) and [the update architecture](docs/UPDATE-PLAN.md).

## Validation and rollback

See [test report](TEST-REPORT.md). Node syntax and Chromium mock-state baseline/v1.2 regression tests passed. Real iOS Companion/WebKit, Android Fully Kiosk, native HA camera/calendar/media behavior and ESPN/relay access remain unverified. No live configuration or device commands were changed remotely. The display is not a primary security or weather-alert system. Keep previous JS/YAML for rollback.

## v1.3.0 — per-user synchronization and device overrides

No new dashboard views or HA configuration entries are required for an existing v1.2 dashboard. Replace the JS and resource version only. The card uses HA's authenticated `frontend/get_user_data` and `frontend/set_user_data` WebSocket commands, which store values under the current user, not a global dashboard or directly edited `.storage` file. Each category has its own namespaced server key. Default: all categories are shared across devices signed into the same HA account. Settings → Settings synchronization lets you override each category on this device only (e.g. theme, pages, media players, lighting, calendar, camera or sports). Other HA users start from dashboard YAML defaults, not your saved configuration. This is preference isolation, not a replacement for HA permissions or access control.

**Migration:** On the device with your preferred v1.2 setup, sign into your own HA account, wait for Shared settings connected, export a backup if desired, then select Import previous browser settings and confirm. The import copies legacy values into empty shared categories and retains server values where conflicts exist; it reports conflicts. Device-only categories import locally. Choose device-only scopes before importing on a secondary device if you want its old preferences retained separately. Never import another user's legacy browser settings. Old legacy storage is not deleted. Export produces JSON and Restore backup accepts it after confirmation; the restore uses the currently selected scopes (not those from the backup). YAML defaults remain untouched.

Switching to This device only copies the effective current value into per-user local storage. Switching back to Shared uses the existing server value, or initializes an empty category from this device. Scope choices are themselves local. Clearing site data removes device overrides and scope choices, not the HA-stored data; the defaults then use shared settings. Normal refresh does not clear either.

Writes are queued, compared with the most recently fetched server value before writing, and independently stored per category. A detected conflict reloads server values and shows an error; reapply your edit after review. The frontend API has no atomic compare-and-swap, so a truly simultaneous same-category save can still be last-writer-wins. It is not a transactional multi-category store. Polling runs approximately every 30 seconds when a HomeStar view is visible and on focus/visibility, when connected. If the HA API is unavailable, shared saves fail instead of silently saving only locally; device-only settings are still usable once scope is established. Test this on your real HA login before relying on it.

## v1.3.0 screen changes

- Now Playing: 3 columns × 6 rows, 18 players per set. Long titles scroll when animation is enabled. Tap for native controls; artist and album share a compact line on landscape. Portrait camera grids no longer stretch a few images into tall empty tiles.
- Sports: eight teams per set, labeled scores, full years, team logo from ESPN when supplied, ESPN game links (only when event identity is available), arrow reordering in Sports settings. Known live games are refreshed about once per minute while displayed; other schedules about every five minutes. Season and regular/postseason fallback queries and directory-based abbreviation resolution improve WNBA and college schedules, but real provider responses need verification. If you installed the optional relay, update the allowlist from the new example to permit `seasontype` queries.
- Lighting editor: explicit create/import choices, labeled native group picker and member selection; save after editing.
- LCARS: curved/segmented rail accents, active subsystem pulse, color-specific panel and header refinements.
- Accented Latin characters and non-ASCII punctuation use a system fallback font rather than the incomplete Star4000 font.


## v1.4.0 upgrade notes

For a working v1.3.0 installation, replace **only** `/config/www/homestar-4000.js` with the new JavaScript file (starts with `/* HomeStar 4000+ v1.4.0`), change the existing module resource to `/local/homestar-4000.js?v=1.4.0` with no whitespace, then refresh. Do not paste YAML into the JS file. No HA restart, relay reinstallation or dashboard YAML replacement required. Keep existing browser site data; v1.3 shared settings remain in place.

- Settings synchronization moved to bottom; shared/device counts, spaced rows, floating Save/Sync on settings views. Camera/media and sports selections and orders save immediately; other editor drafts still require Save.
- Drag or arrow reorder selected media players, cameras and teams. Classic sports layout can show 10 teams with the same fonts, 8 in portrait/LCARS or unusually long-name layouts; team clubhouse links. Relay first, matched TeamTracker fallback, direct ESPN fallback, stale cache. Tooltip shows last successful update.
- Detailed Now Playing controls, conditional on advertised media-player features. Select an actual Music Assistant speaker entity for Music Assistant queue retrieval, where installed. Browse the returned media tree and play items when the player permits it. Native HA controls remain available. Enable optional Active Player in slideshow settings if desired.
- LCARS curved elbows, subsystem palettes and reactive thermal, fan, lighting, calendar, camera, media, sports and weather indicators.
- Dashboard shortcut follows the ticker page number. Settings → Dashboard shortcut: choose an internal path and icon (native MDI); a unique home-heart dashboard can be discovered automatically via HA. Set empty path to disable.
- Optional authentic weather animations: see [Weather assets](docs/WEATHER-ASSETS.md). Personal-use assets are not bundled.

References for new media features: https://www.home-assistant.io/integrations/media_player/ ; https://www.home-assistant.io/actions/music_assistant.get_queue/ ; https://www.home-assistant.io/actions/media_player.browse_media/ ; https://www.home-assistant.io/actions/media_player.play_media/ . Test limitations are in [TEST-REPORT.md](TEST-REPORT.md).

## v1.5.0 — live feedback refinement

Replace only `/config/www/homestar-4000.js`, then change the existing module resource to `/local/homestar-4000.js?v=1.5.0`. No dashboard YAML changes, HA restart, browser-data clearing or relay reinstall. Back up/export settings first.

- LCARS: aligned upper and lower elbows, separate ticker, centered logo and shortcut, Environment / External Atmo labels, compact climate layout with active-only thermal flow indicator. Flow means heating/cooling/fan/drying activity, not measured airflow. Pulses are activity-dependent and honor motion preferences.
- Entities: section jump navigation; camera and media ordering moved into separate dialogs, with immediate saves and drag/arrows retained.
- Sports settings: choose 1–10 teams per set, shared/device scope follows sports preferences. Rows stretch to fill the available area; remove league/source labels from normal rows, keep provenance/freshness in tooltip and stale/unavailable warnings. Team, last and next game links remain; underline only on hover/focus.
- Media: capability-gated power on/off, compact two-column landscape controls and single-column portrait layout. Queue and media library have a separate panel so the transport screen is not consumed by long lists. Fit adjustments preserve a scrolling fallback for exceptionally dense content rather than hiding controls.
- Dashboard shortcut: choose existing dashboards by name and select from their configured icons and common MDI choices, with the native HA icon picker when loaded. Existing valid saved paths are preserved. Selecting a dashboard suggests its icon (including installed custom namespaces).
- Existing local weather GIFs, HA preferences, ESPN relay and TeamTracker fallback are retained.

The modern theme and Marketplace/HACS installation/update packaging are planned, not included in this release. Moon information is implemented in v1.6.0 below.


## v1.6.0 — astronomy and visual refinements

Replace `/config/www/homestar-4000.js` and change the existing module resource URL to `/local/homestar-4000.js?v=1.6.0`. Keep local weather assets, settings and the existing relay. No YAML changes or HA restart.

- Current Weather includes moon phase, approximate illuminated percentage, and the next sunrise and sunset (with weekday when not today). The local moon phase uses a valid HA moon sensor when available; otherwise the phase is calculated locally. Illumination is an estimate from a low-order geocentric orbital model, not an exact ephemeris. Solar times use the configured local sun entity or the remote weather location's solar times; unavailable values remain blank/dashes. Existing local moon GIFs are used for matching principal phases in the classic theme when animations are enabled; built-in phase graphics cover other phases and missing assets.
- The ticker shortcut occupies the entire final segment of the footer, with its icon centered horizontally and vertically.
- Sports team logo/name separation increases; text scales up as the displayed row count decreases, capped to protect layout. Dense ten-team baseline retained.
- Entity section navigation remains sticky where the host scrolling layout supports it, with a fixed back-to-top button as a fallback.
- Modern Habitat (Concept B) is the preferred future design direction; no modern theme implementation yet.

## v1.7.0 — LCARS shortcut and project branding

Replace only `/config/www/homestar-4000.js` and change the existing resource URL to `/local/homestar-4000.js?v=1.7.0`. The LCARS shortcut now centers its native HA icon independently of the ticker text baseline. WeatherStar alignment, the chosen dashboard/icon, sports layouts, entity navigation and astronomy remain unchanged. `icon.png` is the approved official project artwork for the repository; it is not a required Home Assistant resource and does not replace the Cottage Dash shortcut.
