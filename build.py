"""Refresh the embedded modules in the single Marketplace resource."""
from pathlib import Path
import sys
root=Path(__file__).resolve().parent
target=root/'homestar-4000.js'
old=target.read_text()
start,end='// BEGIN runtime\n','// END runtime\n'
modules=[(root/'src'/f'{name}.mjs').read_text().split('\nexport {')[0].rstrip() for name in ('identity','bindings','monitor')]
new=old.split(start)[0]+start+'\n\n'.join(modules)+'\n'+end+old.split(end)[1]
if '--check' in sys.argv:
    if old!=new: raise SystemExit('Run python build.py before testing')
else:
    target.write_text(new)
