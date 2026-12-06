# Marketplace releases and upgrades

Version 2.0 adds Marketplace metadata and a dashboard strategy. Follow the README migration instructions to preserve existing dashboards and per-user settings.

Stable publication is gated on live installation/upgrade testing, Marketplace validation, security review and owner approval of source/asset licensing. After these are complete, add the approved LICENSE, update the release status in README and CHANGELOG, and use the **Draft verified release** GitHub Actions workflow on main. It creates a draft, which the maintainer reviews and publishes. The dashboard release attaches the standalone JS; the Companion is installed from its versioned repository tree. Keep older releases for rollback. No catalog request is part of this workflow.

For users who add the repository from a link, Marketplace checks GitHub for updates; a GitHub connection may be required. Do not enable automatic installation by default.
