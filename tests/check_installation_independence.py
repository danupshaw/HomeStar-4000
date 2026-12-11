"""Reject literal HA entity references in distributable frontend and example YAML.

This intentionally narrow guard is supplementary, not proof of total privacy.
Synthetic test fixtures are excluded. Review device/area IDs, data files,
screenshots and generated release assets separately.
"""
from pathlib import Path
import re

ROOT=Path(__file__).resolve().parents[1]
DOMAINS="light|switch|sensor|binary_sensor|climate|calendar|media_player|camera|weather|timer|lock|fan|cover|sun|person|device_tracker|input_boolean|input_number|input_text|input_select|input_datetime|update|alarm_control_panel|select|button|number|humidifier|vacuum|water_heater|remote|event|image"
literal=re.compile(r"['\"`]((?:"+DOMAINS+r")\.[a-z0-9_]+)['\"`]")
yaml_ref=re.compile(r"(?<![\w.])(?:"+DOMAINS+r")\.[a-z0-9_]+\b")
errors=[]
for p in [ROOT/"homestar-4000.js",*(ROOT/"src").glob("*.mjs")]:
    for i,line in enumerate(p.read_text().splitlines(),1):
        for m in literal.finditer(line):
            errors.append(f"{p.relative_to(ROOT)}:{i}: literal entity reference {m.group(1)}")
fixed_registry_id = re.compile(
    r"^\s*(?:-\s*)?(?:device_id|area_id)\s*:\s*(?![>{|])[^#\s]+"
)
for path in sorted(ROOT.glob("*.example.yaml")):
    for i,line in enumerate(path.read_text().splitlines(),1):
        if line.lstrip().startswith("#"):
            continue
        if yaml_ref.search(line) or fixed_registry_id.search(line):
            errors.append(f"{path.name}:{i}: installation reference in example YAML")
if errors:
    raise SystemExit("\n".join(errors))
print("PASS: distributable frontend literal and default YAML reference guard")
