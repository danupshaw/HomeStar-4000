# Proposed simplified updates — future, not implemented in v1.1.0

## Goal
Install the custom frontend resource once, then get stable releases through the normal Home Assistant Marketplace/HACS update workflow where supported, without repeatedly copying JS, editing the resource URL or replacing dashboard YAML.

## Release pipeline
- Source repository uses stable tagged versions and release notes. CI checks JS syntax and runs Chromium tests with mock HA data and service calls before a release is published.
- Publish a versioned compiled single-file custom card plus generic example config. Keep personal entity choices and location in local browser settings or private dashboard configuration.
- Package the repository as a compatible frontend custom-card repository after checking current Marketplace/HACS documentation and licensing. Register the resource once; supported versioned resource URLs should cause a fresh browser fetch on update.
- Keep stable and optional test releases separate. Update notifications are desirable by default; automatic installation should be opt-in only after compatibility checks and with a rollback mechanism.
- Avoid overwriting existing dashboards or localStorage on code-only upgrades. When a schema change is needed, migrate preferences with a versioned migration and document any new dashboard view or configuration keys. Retain a previous known-good JS and configuration.
- A future one-click export/import of preferences would make migrations and multi-device setup simpler. A user can restore a prior release without losing their customized selections.

## Status
The local Git bundle includes an initial CI workflow and tags; no remote repository, hosted releases, Marketplace listing, automated updater, or settings export/import exists yet. Native HA frontend refresh may still be required after updating a resource. No automatic installation is enabled by this release.
