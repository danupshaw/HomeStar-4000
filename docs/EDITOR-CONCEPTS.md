# Lighting configuration — v1.2.0

The two dedicated dashboard views are now implemented. They change only HomeStar presentation/control metadata for the current HA user (or current device if the Lighting category is overridden). Existing YAML and previously stored overrides are the starting point. Neither editor changes Home Assistant's device registry, native light group membership or area assignments, and neither executes device commands.

## Lighting Groups

- Existing groups are shown with their name, room, source (native or virtual), and membership.
- Select an existing native HA light group or create a virtual group with selected eligible light entities. Native group membership is obtained from HA when available and read-only in this UI.
- Rename, assign room, edit virtual members or remove a HomeStar group definition. Removing the definition does not delete the HA group or any bulb.
- Save validates unique group identities, nonempty membership, eligible lights and no duplicate membership across fixtures. Invalid drafts are not applied. Existing definitions are preserved until explicit Save.
- A fixture collapses into a single entry only when all members are on, selected, and mapped to its display room. A split group is shown as individual lights.

## Room Mapping

- Shows fixtures and individual lights, including original configured IDs. Filter by room, name or entity ID.
- Add a new display room label and assign a light or fixture to it using the dropdown. Labels with no assignments need not persist.
- Moving a fixture moves all members together. Moving a member independently may split a fixture. No physical relocation or HA area change occurs.
- Save changes to shared HomeStar preferences; the other editor reloads if clean, and stale unsaved drafts are rejected rather than silently overwriting a newer edit.
- Existing individual light overrides, group definitions, media/camera/calendar choices and page settings are preserved by unrelated saves.

Future refinement: a drag-and-drop room map, richer fixture previews, undo/history. These are not required for the current editors.
