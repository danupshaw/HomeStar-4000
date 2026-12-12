# Registry identity in 2.4.2

HomeStar embeds the identity kernel, preference adapter and monitor in its one distributed file. A registry snapshot indexes entity registry IDs separately from entity IDs. Home Assistant's installation-created user UUID scopes proofs to the account that owns the synchronized preferences. Other installations and users must review imported references. A restoration of the entire HA database including its UUIDs retains that namespace.

The strategy builds defaults from current state and registry capabilities. Explicit selections take precedence. The application listens for entity, device, area and label registry updates. It refreshes after reconnection and discards superseded registry responses. Missing permissions can limit discovery. Disabled or hidden rows are excluded. Unavailable resources keep their identities. A missing registry row is uncertain when inventory is incomplete.

Each preference category carries its own reference map alongside original fields. The raw records remain suitable for recovery. Projection replaces fields, map keys, room assignments, ticker ordering, device selections and speaker links together. A renamed registry entry wins over an unrelated entity reusing the old address. Structural YAML uses a separate dashboard binding group. Custom room names can remain literal. Device and area references use registry keys. These cannot provide continuity when HA itself replaces a registry identity.

### One-time migration

Only references without a binding enter the legacy resolver. The active profile must have loaded, and the registry must be available. First observations from 2.4.1 can supply an earlier registry key even after a rename. Existing saved keys always win. An address with a stored key resolves through that key alone. Removal, a disabled entry or incomplete inventory cannot cause a lookup by the original address.

| Evidence | Behavior |
| --- | --- |
| Previous explicit registry binding, deliberate selection or user confirmation | Follow the established registry identity. User confirmation records which resource the user intended. |
| Inferred first match | Check the registry, state, associated device and any conflicting information. Preserve the inferred status and key even if the entity subsequently moves. Review is available for replacements predating tracking. |
| Ambiguous or previously absent reference | Store a blocked entry. Reuse of that address cannot activate it automatically. The user can select a registry entry in review. |
| Incomplete startup data | Defer the decision until the registry, preferences and relevant states arrive. |

The first observed association cannot verify an entity's history before observation. Neither a similar label nor an exact current address establishes that history. An inference stays labeled as such after being saved.

Automatic migration adds binding metadata to the active preference group. Browser overrides stay in the device record. Shared bindings use HA user data, with the existing conflict check and a readback after writing. Base configuration references use the dashboard binding category. Migration preserves the original spelling and ordering, including unknown extension fields. An unchanged profile requires no repeated binding writes. The old browser observation map remains available for recovery.

### Review and recovery

Review is explicit. The migration journal identifies references by field and path. Manually confirming one category downloads the previous configuration and retains a local recovery snapshot. Shared writes check the previous record before replacement. Browser overrides use a single storage record. HA user data offers no transaction spanning categories or simultaneous browser clients. A subsequent group can be reviewed independently. Copy and export preserve proofs. Sharing reuses the same profile, subject to per-browser overrides. Keep backup JSON private.

The source guard scans the built resource, modules and example YAML. Synthetic test fixtures, local backups and real configuration do not belong in the release asset. Review new distributable files separately before changing the package.
