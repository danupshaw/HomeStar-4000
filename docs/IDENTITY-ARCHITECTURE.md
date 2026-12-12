# Registry identity in 2.4.1

HomeStar embeds the identity kernel, preference adapter and monitor in its one distributed file. A registry snapshot indexes entity registry IDs separately from entity IDs. Home Assistant's installation-created user UUID scopes proofs to the account that owns the synchronized preferences. Other installations and users must review imported references. A restoration of the entire HA database including its UUIDs retains that namespace.

The strategy builds defaults from current state and registry capabilities. Explicit selections take precedence. The application listens for entity, device, area and label registry updates. It refreshes after reconnection and discards superseded registry responses. Missing permissions can limit discovery. Disabled or hidden rows are excluded. Unavailable resources keep their identities. A missing registry row is uncertain when inventory is incomplete.

Each preference category carries its own reference map alongside original fields. The raw records remain suitable for recovery. Projection replaces fields, map keys, room assignments, ticker ordering, device selections and speaker links together. A renamed registry entry wins over an unrelated entity reusing the old address. Structural YAML uses a separate dashboard binding group. Custom room names can remain literal. Device and area references use registry keys. These cannot provide continuity when HA itself replaces a registry identity.

### Legacy recovery

Version 2.4.0 required prior proof for every reference, including older profiles that had never stored a registry key. Their original values survived but could not reach state lookups. Version 2.4.1 waits for the initial preference load and registry response. It checks unbound addresses for unique registry identity, matching state, device consistency and conflicting bindings. Literal room labels are retained. Failed requests receive bounded backoff. Later state arrival triggers a fresh projection.

The first consistent match is an observation of current identity. No name-based search is used. It cannot prove who held that address before any identity data existed. A browser record per account, profile, scope and group anchors later projections to the observed registry key. Existing explicit keys take precedence. A previously absent address, conflicting evidence, or a foreign binding must not be silently reassigned. Keep browser data until reviewed preferences are saved. Copies and exports carry observed keys for the active profile.

### Review and recovery

Review is explicit. The migration journal identifies references by field and path. Saving one category downloads the previous configuration and retains a local recovery snapshot. Shared writes check the previous record before replacement. Browser overrides use a single storage record. HA user data offers no transaction spanning categories or simultaneous browser clients. A subsequent group can be reviewed independently. Copy and export preserve proofs. Sharing reuses the same profile, subject to per-browser overrides. Keep backup JSON private.

The source guard scans the built resource, modules and example YAML. Synthetic test fixtures, local backups and real configuration do not belong in the release asset. Review new distributable files separately before changing the package.
