# Future editor concepts — not implemented in v1.1.0

The fixture-group editor and room-mapping editor are two independent configuration layers. Both operate on HomeStar presentation/control metadata, not the HA entity registry. No new HA helpers should be created without asking.

## Fixture-group editor

A fixture is a logical lamp, such as Salon Crown (three bulbs) or a combined pair of Lavatory Lights. The editor would list existing HomeStar fixtures, let you add, remove or rename one, select a native HA group if one exactly matches the intended members, or create a virtual HomeStar group. A filtered picker shows only eligible light entities; a preview identifies overlaps, unavailable members and conflicts. A virtual fixture never targets bulbs outside the selected members. Native group selection must show and validate actual membership.

- Collapse condition: only when all selected bulbs are on (current behavior); alternative rules could be added later.
- Whole-fixture power toggle and member controls remain available. Native group More Info is offered when one exists.
- Changes are draft-only until Save; preview and undo are desirable.

## Room-mapping editor

The room mapping governs where those fixtures and individual lights appear. It would show one column of rooms and their existing assignment counts, and a second column of selected room fixtures and individual lights. You could drag a fixture or unassigned light to a room, or use an accessible Move dropdown. Existing HA areas would be suggested, not silently applied. A display override (e.g. Front Porch Light in Outside rather than Salon) does not rename the actual HA entity or change its actual area. Move an entire fixture with its members; warn when the same light has conflicting assignments.

- The room menu includes off lights as well as on lights.
- Room-level controls operate only on explicitly assigned and selected physical lights; a mixed room's toggle turns off its currently available lights.
- A preview explains exactly which entity IDs would receive a command. No control commands execute in the editor itself.

The two editors can share one future tab called Lighting Setup. Keep the current YAML configuration and migrate it into the browser configuration only when the user explicitly saves. Include import/export to support multiple browsers.
