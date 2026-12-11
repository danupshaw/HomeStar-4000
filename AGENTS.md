# Home Assistant release requirements

Apply this checklist to every update distributed to users, including hotfixes. Record the results in the release issue, pull request or GitHub Release notes.

1. Choose one release number (X.Y.Z). Synchronize the integration manifest, dashboard version shown to users, distribution metadata, and bundled assets wherever the project declares a version. Check the built package as well as the source. Keep storage schema versions independent of release numbers.
2. Before publishing, upgrade a populated test installation in place from the previous distributed version. When moving from commit-based Marketplace installs to numbered releases, also test that upgrade path. Record the starting version, representative settings and history, then compare after the update and restart. Preserve configuration entries, entity identities, user selections, and recorded history. For battery history, verify older readings and maintenance records remain accessible and new records continue under the same device. Apply each check to the features the project provides. Resolve data loss before publication.
3. Tag the tested commit with its release number (normally vX.Y.Z) and publish a GitHub Release for that tag. Verify the published tag resolves to the tested commit and any attached installable files match the tested build. Mark test releases as prereleases. Issue corrections under a new version.
4. For Marketplace projects, refresh repository information in a test Home Assistant instance. Check that the available update displays the actual release number, install through Marketplace, and verify the installed number against the integration and dashboard wherever present. Record the displayed values and the upgrade outcome. A commit hash, stale number or missing update keeps Marketplace verification open.
5. Report any pending live checks explicitly. Mark the update verified only after the applicable checks pass. For projects distributed outside Marketplace, record the distribution channel and verify its installed version.

## Marketplace update notes

For every Marketplace release, including hotfixes, put a short, user-facing summary in the GitHub Release body and the same text near the top of the README in the tagged commit. Include the release number and concrete changes. Lead with any required user action or breaking change. Before installing on the upgrade test instance, open **Settings → Updates**, select the pending project update, and verify that its dialog displays the expected version and summary. Record the result with the other release checks. If the dialog cannot be inspected, record that verification as pending.

## Owner development channel
Dan wants each completed validated build distributed as a regular numbered GitHub release for normal updates through his existing custom Marketplace repository. Do not require prerelease opt-in. Regular release status is a distribution mechanism, not a declaration of public readiness. Do not submit to the general Marketplace catalog, announce or promote publicly without explicit approval. Dashboard and Companion version independently; do not bump Companion for dashboard-only changes. Keep remote validation restricted to intentional release checkpoints and report failures. Live acceptance remains pending until verified. This owner-specific distribution policy supersedes the generic prerelease recommendation above for owner development builds. Provide a comprehensive development handoff after every completed build.

## Permanent identity and timer standard

Discover dynamically. Identify persistently. Configure individually. Never hardcode the user's installation.

Never resolve a saved selection by a reused entity ID without proof of registry identity. Separate inventory, settings, and structural YAML. No physical timer action is confirmed by service acceptance or delayed notification alone. Run identity, migration, privacy and timer regression checks before release.

HomeStar independently calculates observed timer deadlines and reconciles them with provider updates. Stale sensor data, service acceptance and delayed notification events cannot confirm physical Echo behavior. Essential functionality belongs in the primary HomeStar installation. Companion provides supplementary sports and weather asset features.
