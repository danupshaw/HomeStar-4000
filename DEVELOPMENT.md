# Development and release checks

- No scheduled or ordinary push-triggered validation during unfinished development. Documentation-only changes do not trigger functional checks.
- Run focused tests locally as needed. Run the complete GitHub Actions validation deliberately at each completed version or before publishing a release. Do not publish stable releases with known failed checks; record results and any pending live tests honestly.
- Cancel superseded validation runs for the same ref; consolidate commits and validation where practical.
- Do not create recurring testing/notification automations without owner approval. Warn Dan Upshaw before initiating batches of remote checks that may send multiple GitHub emails. Do not suppress failure results or modify personal notification settings.
- Preserve existing installation and release mechanisms. Manual testing may still be required; unfinished work may remain untested without generating recurring emails.

## Identity kernel

Run `node tests/identity.mjs`. This is a pure test, not a live HA migration. See docs/IDENTITY-ARCHITECTURE.md.


## Timer and legacy configuration checks

Run `python tests/v220.py` against the distributed JavaScript to cover structured Alexa queues and existing timer controls with mocked Home Assistant. The older browser suites use `tests/legacy-dashboard.yaml` to exercise populated static dashboards. The distributable `dashboard.example.yaml` uses the installation-neutral strategy. See [timer architecture](docs/TIMER-ARCHITECTURE.md) for dependency boundaries and open release gates.

## Building 2.4.0

Edit the runtime modules in src and the surrounding application in homestar-4000.js. Run `python build.py` to refresh the embedded code. Use `python build.py --check` to detect drift. Ship only homestar-4000.js. Fetch tag v2.3.1 for tests/v240.py, which loads the actual previous resource against a simulated HA account before reloading the candidate. Use the numbered workflow for a single validation and publication gate. It compares the downloaded asset and tagged commit after publication. Record Marketplace observation separately.

### 2.4.1 corrective checks

Fetch v2.3.1 and v2.4.0 before running tests/v241.py. The upgrade must recover readable values, including during a delayed registry response and after a request fails. Check the rendered screens, scoped settings and timing of late state arrival. Preserving stored strings alone is insufficient.

### 2.4.2 migration checks

Run tests/v242.py with two clean browser contexts and one synthetic user-data store. Confirm that subsequent opens perform no repeated migration writes. The v241 test permits binding metadata writes and compares the remaining group fields to their original values. The v240 test checks confirmation and inference independently.
