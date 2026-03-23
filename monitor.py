#!/usr/bin/env python3
import json, subprocess, sys
ns = sys.argv[1] if len(sys.argv)>1 else 'default'
proc = subprocess.run(['kubectl', 'get', 'pods', '-n', ns, '-o', 'json'], capture_output=True, text=True)
if proc.returncode != 0: raise SystemExit(proc.stderr)
data = json.loads(proc.stdout)
for item in data['items']:
    phase=item['status'].get('phase')
    name=item['metadata']['name']
    restarts=sum(cs.get('restartCount',0) for cs in item['status'].get('containerStatuses',[]))
    print(f'{name}\tphase={phase}\trestarts={restarts}')
