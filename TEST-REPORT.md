# v1.1.0 validation

- `node --check homestar-4000.js`: pass.
- Original simulated Chromium suite: climate values and HVAC alignment, battery fallback/averaging, weather ticker, calendar date query, security, menus, pause/resume: pass.
- Original group/fan suite: native/virtual fixture and room collapse, Cottage service targeting, mixed/unavailable groups, fan speed and toggle, dialog dispatch and menu Back: pass.
- Original settings suite: 12/24-hour time, ticker height/customization, logo, filtered selectors and persistence: pass.
- New simulated suite: nine registered pages; horizontal pointer swipe within the card; media player pause and volume_set requests; camera selection and native More Info event; theme switching; page hide, arrow ordering and a separate real desktop pointer-drag test; media/camera filtered picker save; mock ESPN team selection and last/next game parser: pass.
- A browser navigation to a synthetic test host was blocked by the environment. Tests were rerun with a mocked localStorage and mocked ESPN fetch; live browser network access was not verified.
- Regression fixtures are simulated; not actual sports scores, household activity, camera images or media metadata. Native dialog rendering is controlled by Home Assistant. Preview screenshots use fallback fonts and mock states.
- Actual tablet gesture behavior with installed `hass-swipe-navigation`, touch drag reordering, physical media devices, camera live streams, and live ESPN/Open-Meteo access still require user-side verification. No device actions, HA writes, or GitHub remote changes were made.

- Generic repository smoke test (including desktop pointer drag): pass. A local Git bundle has tagged v1.0.0 and v1.1.0 commits; v1.0.0 JS SHA-256 matches the original. Remote deployment is not performed.
