## HomeStar 4000+ 2.4.1

**Update in place and reload HomeStar on each display.** Keep your existing profile, browser data and backups. You do not need to reset the dashboard or reselect your devices.

- Restores live readings and timer selections after the 2.4.0 upgrade when saved references match the current registry without conflicting evidence. Existing registry bindings take priority. HomeStar retries temporary registry failures.
- For remaining mismatches, open **Settings → Dashboard configuration & profiles → Review saved references**. Check any devices you replaced before the first successful registry match.
- Moves the monitoring explanation into **Timers & Alarms Settings → Timer Monitor** and hides the empty alert panel. Companion is unchanged.

## Verification

Automated tests load the published 2.3.1 and 2.4.0 dashboard files with synthetic data and check displayed readings after the upgrade. Verify your own readings, assignments and mobile layout after reloading. A first match cannot establish whether an address was reused before HomeStar had any identity records.
