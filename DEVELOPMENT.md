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
