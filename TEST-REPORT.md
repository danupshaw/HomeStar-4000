# v2.0.0 candidate verification

Base source: verified v1.7.0 JavaScript (Git blob 681c8b1ce1378334c215f17869f261b92e668e0e).

Local Chromium/Playwright with simulated HA state: **PASS** smoke, v120, v130, v140, v150, v160, v170, v200. New tests cover community strategy registration, six views, empty homes, area discovery, hidden entities, opt-in private-content discovery, Companion preference and legacy relay fallback. JavaScript syntax passed. Existing storage key/card types retained. Real Home Assistant installation, graphical strategy editor, permissions, update migration and live ESPN/Companion behavior are not yet verified.

Targeted history review: all eight v1.0–v1.7 release-branch application JS and example YAML were fetched and scanned for common secret patterns, private-network URLs and known personal entity IDs; no matches in those patterns. A location-specific weather fallback was present and removed in v2.0. Historical documentation and all Git objects still need a complete review before stable publication. A pattern scan is not a guarantee of no secrets. No history rewrite or live HA changes performed.

Remaining gates: official validation results, license/asset-rights review, installation and update tests on supported live HA, non-admin permission review, public screenshots using simulated data. Do not publish stable until verified.

Additional local browser test `v200_assets.py`: PASS; verifies no download on open, check-only action, explicit consent, admin gating, status and consent reset. Live Companion call and original asset rendering remain unverified.

## v1.9.0 changes

Credits view, explicit consent and license changes committed; previous browser results apply to the earlier candidate only. Rerun tests and verify live HA before stable v2.0.0.

## CI maintenance (December 7, 2026)

The observed smoke failure was a six-view fixture unpack after Credits became view seven; both known positional unpack tests now select fixtures by path. Marketplace validation reported missing GitHub repository topics in both repos. Full rerun and live verification remain pending. Validation is now deliberately dispatched rather than triggered by each push.

## Live v1.9.0 acceptance — December 10, 2026

- Owner reports successful direct-link Marketplace installation, migration with existing dashboard behavior preserved, and successful creation of a new community-strategy dashboard; no remaining functional issues reported. Both dashboards share per-user settings as designed. Independent dashboard profiles are requested for a future version.
- Read-only inspection confirms a single Marketplace-managed HomeStar resource, no legacy duplicate registration, both original static and new strategy dashboard configurations, and Companion v1.9.0 loaded with healthy integration status. No HomeStar-related system log entries were returned at inspection time.
- Owner screenshot confirms rejection of asset installation without consent and asset status detecting all 31 expected files (3 fonts, 23 weather animations, 5 lunar animations), zero blocked. Detection does not establish file integrity or successful acquisition of missing files.
- Still open: full current CI rerun, repository topic metadata, formal releases and version/update verification, non-admin permission checks, live fresh asset download and rights review, explicit live relay response confirmation, and remaining public-source/history review. No live settings changed or CI dispatched during this review.

## Release preflight — December 10, 2026

- Current main-branch text files in both repositories scanned for common credential token/private-key formats, private IPv4 addresses, and selected household-specific references. No matching credentials or private IPs found; household-specific references in roadmap and simulated tests generalized. Binary images and all historical blobs are not covered by this scan; earlier release-branch checks were limited. No history rewrite performed.
- Companion v1.9.0 config flow requires successful ESPN connectivity before entry creation. Loaded installation and registered response actions confirm setup and registration, not a fresh independent relay result. Asset consent and presence checks passed in owner test; actual acquisition of missing files remains untested.
- Third-party terms reviewed: TWC Classics restricts its downloadable assets to personal projects and excludes public projects; WS4KP's MIT source license alone does not establish rights to every third-party file. Public automatic installer clearance remains unestablished. Recommend manual-only optional asset installation for stable publication unless rights are clarified; no application changes made pending decision.
- CI is on-demand. Local clone attempt unavailable due to network DNS restrictions in the execution environment; complete current suite requires deliberate GitHub workflow dispatch. No CI run dispatched during preflight.

## Owner follow-up — December 10, 2026

- PASS: Live Companion ESPN request `football/nfl/teams/1/schedule` returned HTTP 200 with successful 2026 Atlanta Falcons data, as shown in owner-provided screenshot. No additional live relay test required for this gate.
- Non-administrator live compatibility testing explicitly deferred to a future release; do not advertise it as fully verified. Existing administrator checks remain in place.
- Owner approves retaining the optional, explicitly consented, private-use upstream downloader with no bundled assets. Reviewed TWC Classics downloads and separate Terms of Use; no restriction on linking to their web pages was identified, but the site prohibits certain direct file links and public use of its downloads. This is not express legal clearance of the automated downloader or third-party asset rights. Manual fallback links and instructions are retained; fresh missing-file download remains unverified on live HA.

## Final candidate CI — December 10, 2026

- HomeStar workflow run 48595740193 at 8aa137f: HACS validation and JavaScript syntax passed; all eight browser suites passed (smoke, v120, v130, v140, v150, v160, v170, v200, v200_assets).
- Companion run 48595676621 at ba45635: HACS and hassfest passed, five of six backend tests passed. Cache expiry test assumed monotonic clock epoch zero was stale, which is not guaranteed on a fresh runner. Test-only correction already present on main at 110bc65; uses current monotonic time minus TTL and one second. Fresh Companion validation required; no application change or new workflow dispatch in this review.

## Numbered release preparation — December 10, 2026

- Previous candidate CI passed: dashboard run 48595740193 and Companion corrected run 48600358024. Live candidate migration and ESPN response passed. Version-only application changes for 2.0.0; preference schema unchanged.
- Owner requested Marketplace upgrade; numbered prerelease will be published only after a fresh validation of this commit. Stable promotion requires live numbered update, release summary/version display and preference preservation verification. Non-admin testing deferred; fresh missing-file download unverified; asset permission uncertainty disclosed; history review targeted, not exhaustive. No default catalog submission.

## v2.1.0 preflight

- JavaScript syntax parsed; pure content-engine tests executed for ordering, priority, schedule/condition filtering, active timers, formatting, security and rotation. Browser regression suite and HACS gate added to the one-time publication workflow; results must pass before release. Live update, full UI interaction and actual device selection remain pending. The 2.0.0 stable promotion passed in both repositories; release metadata updated without altering the tested tags.

- First release gate 48631154992: syntax, HACS and first four browser suites passed; v150 failed on an obsolete eight-button navigation count after the separate switch-light section was added. Updated the expected count and explicitly assert presence of the new section. No application logic changes in this retry. Companion gate 48631234806 passed and published v2.1.0.

## v2.2.0 preflight

- JavaScript syntax parsed; direct functional checks passed for profile seed/copy/share/fresh, idempotent static view migration, lighting label eligibility, countdown and generated navigation. Read-only simulation on an existing configured installation retained every original card field and added four views. Private configuration is not included in this repository. No live configuration writes or device actions performed.
- Browser and HACS validation required before publication; live migration, profile sharing/copying, multi-device behavior, Alexa timer commands and real timer alert timing remain acceptance tests. Companion unchanged.

- First 2.2.0 CI run 48680808809: HACS and nine earlier browser suites passed; v2.1 ticker test timed out because the legacy standalone fixture's about:blank pathname was mistaken for an HA dashboard path. Publication was skipped. Fixed protocol detection and added regression coverage for automation/ambiguous recording-light switches discovered during local review. Revalidation required.

## 2.2.1 development preflight

JavaScript syntax and pure logic checks passed for device grouping, device-wide selection, auto speaker matching, countdown-only override, preserving legacy selected timer IDs and migrating ticker coverage. Read-only inspection of an actual Alexa device confirmed two timer sensor entities and one Alexa media player on the same registry device. No live configuration or timer commands were written. Mobile rendering, scroll behavior, latency, sync reconnection, staged backup restore and full CI remain unverified. Existing browser test expectations for the revised navigation and settings collapse have been updated; a new mobile acceptance pass remains required before publishing.

- First 2.2.1 prerelease run 48717986076: HACS passed; smoke test timed out because it did not expand the newly collapsible slideshow section. Publication skipped. Updated smoke to exercise the new disclosure and added grouped-timer and narrow ticker checks. Revalidation required.

## 2.3.0 preflight
Syntax parsed; expanded regression checks include alarm selection, partial state, device names, command payload, dialog opening and ticker ordering. No live HA writes or Alexa commands performed. Release gated on automated browser and HACS checks; live acceptance pending.

## 2.4.0 development checkpoint

Marketplace 2026.12.2 reported HomeStar 2.3.1, Companion 2.1.0 and Alexa Media Player 5.24.1 installed. This was a read-only version check. HomeStar and Companion main and development heads matched the owner-provided revisions.

- Local Chromium/Playwright with simulated Home Assistant: all 11 suites passed. These were smoke, v120, v130, v140, v150, v160, v170, v200, v200_assets, v210 and v220. The final v220 rerun also checked same-deadline rows in both views, diagnostics and stale aggregate suppression. Seven legacy suites initially failed because they loaded the new strategy example as static YAML. They now use a synthetic legacy fixture. The astronomy suite also needed explicit Moon registry metadata.
- JavaScript syntax, 15 identity kernel assertions, example installation-reference checks and Git whitespace checks passed. The identity checks exercise the pure kernel. The production preference path still uses its existing reference model.
- Companion development reference tests passed, with 9 timer-engine, 3 runtime, 3 relay and 3 weather asset tests. The asset suite passed outside the command sandbox after the sandboxed process stalled. No Companion changes.
- Inspected the two tracked screenshots for visibly identifying content. A complete historical and binary metadata audit remains open.
- No remote CI dispatch, 2.4.0 release, Marketplace upgrade, live migration or physical Echo command test. The release remains gated on safe migration, application lifecycle integration and the corresponding regression coverage.

## 2.4.0 release candidate

The distributed JavaScript has SHA-256 `0f92420c48574adc81da512ef8ff441cd2f4f3d21d110d5e5a7929ec4c37817d`. Local Linux Chromium 92 with Playwright and synthetic HA state passed all 12 suites (smoke, v120 through v170, v200, v200_assets, v210, v220 and v240). The new binding category changed two count expectations. Older Chromium lacked the CSS parent selector used for shortcut alignment. A state class now preserves the geometry. Both count checks and both geometry checks passed on rerun and in the full run.

The upgrade test loads the tagged 2.3.1 resource, populates shared preferences and reloads the candidate in the same browser. It checks the original recovery record, review, theme, camera selection, scope isolation, profile copy, foreign proof rejection, renamed and reused IDs, disabled/unavailable/removed resources, area and ticker changes, and preservation of an unrelated history fixture. This does not exercise a live Recorder database. Timer cases include a simulated targeted request, pause and resume targeting, delayed data, conflicting equal-duration requests, equal deadlines, empty queues, event deduplication, local acknowledgment, page changes, reload, disconnection, uncertain recovery, provider selection and cleanup. Companion was unchanged. Its earlier results were not rerun.

Build comparison, node syntax, 15 kernel assertions, example and resource reference guard and whitespace checks passed. No common private-network URLs, email addresses or credential patterns were found in the shipped JavaScript, modules or example YAML. Tracked preview and icon images have no EXIF entries. Only the plugin resource ships as a release attachment. This review does not certify historical Git objects.

### Live acceptance checklist

- Before publishing, the read-only Marketplace update entity showed installed and latest v2.3.1. Verify the regular release workflow, matching tag, downloaded digest, update dialog version and notes. On a backed-up installation, update in place, reload and review all active scopes. Verify account isolation, original history, registry permissions and existing static and strategy dashboards.
- Add and rename a test entity. Check the review state when restoring an old backup. Verify mobile scrolling, mixed selection, page transitions, ticker order, sleep and reconnection.
- On an authorized test speaker, try isolated named and duration-based timers, then distinct simultaneous timers. Preview the exact command and verify the affected timer on Alexa after pause, resume and stop. Verify no other timer changes. Test alarm creation and cancellation, acknowledgment without silence and delayed events. Do not rely on service acceptance as evidence.
- Remote publication, actual Marketplace installation, iOS and physical device tests are separate from this local report. No live commands, configuration edits or upgrade were performed in these tests.

## 2.4.1 corrective release

Local Linux Chromium 92 and Playwright passed all 13 browser suites, including the existing 12 suites and v241. The v240 review case now contains both a recoverable selection and a missing reference. The original assertion that an intact camera should fail to resolve was a regression in the test itself.

The new test loads tagged 2.3.1 against a populated synthetic account. One path upgrades directly. The other reproduces lost readings and visible internal markers with the published 2.4.0 file before loading 2.4.1. Both verify actual climate, room, humidity, weather, fan, media, lighting, camera, security, calendar, timer, alarm and ticker results. It checks browser overrides, shared settings, aliases, group members and exclusions, no preference writes, registry retry, delayed states, chained renames, ID reuse and removal. Monitor status initially went blank on rerender. Updating it synchronously fixed the failing assertion. Expansion, disclaimer placement, empty and populated alerts, and widths of 390, 768 and 1280 pixels passed.

All 15 identity assertions, syntax, embedded module comparison, installation-reference guard, release version and summary checks and Git whitespace checks passed. The JavaScript SHA-256 is `d1effd5d5761aa5946e82e924d8b3addb1b39d74b335831806408d8f95b291a9`.

The browser tests supply HA state and registry responses. Actual installation, recovery on the original profile, replaced hardware before first observation, native iOS layout and the Marketplace update dialog require live acceptance. No Companion release, live preference change or physical device action is part of this correction.

## 2.4.2 registry binding migration

All 14 local Chromium 92 / Playwright suites and 15 identity assertions passed. The new test uses isolated browser contexts connected to one synthetic HA preference service. A legacy player and thermostat are migrated, renamed and replaced at their former addresses. A clean browser displays the original recording and temperature. Removing the original player leaves it unresolved. A device-only camera follows its own rename on its browser without exposing it to the other context.

The test also covers an existing explicit weather binding, an earlier 2.4.1 observation followed by ID reuse, conflicting device evidence, unchanged backup and extension data, and no repeated writes after migration. The review suite verifies that confirming an ambiguous entry leaves an unrelated inference labeled as inferred. The populated upgrade test permits metadata-only writes and checks all other saved fields for changes.

Syntax, build consistency, installation-reference guard, release summary, version and whitespace checks passed. Resource SHA-256 is `b044237d99c37bf1b31a51c6623cf74d15040434f73b1a7f134acbd63c056881`. Actual Marketplace installation and synchronization between live browsers remain owner acceptance checks. No physical device actions or live preference writes were used.
