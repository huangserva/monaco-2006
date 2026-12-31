# SPDX-License-Identifier: MIT
"""Check archive integrity before running the generators. No third-party dependencies."""
from pathlib import Path
import csv,hashlib,json
root=Path(__file__).resolve().parent
manifest=root/'MANIFEST.tsv'
with manifest.open(encoding='utf-8') as src:
 rows=list(csv.DictReader(src,delimiter='\t'))
for row in rows:
 p=root/row['file']
 if p.stat().st_size!=int(row['bytes']) or hashlib.sha256(p.read_bytes()).hexdigest()!=row['sha256']:
  raise SystemExit('Changed file: '+row['file'])
print('Verified',len(rows),'payload files')
edit=json.loads((root/'shots/edit.json').read_text())
total=0
for i,(name,cfg) in enumerate(edit.items(),1):
 n=cfg['N']
 keys=json.loads((root/'shots'/(name+'.json')).read_text())
 required={x[-1] or x[0] for x in cfg['parts']}|{'Pilot','Optics','Grip0','Grip1'}
 if i==9:required.add('Rear')
 assert set(keys)==required,(i,set(keys)^required)
 assert cfg['id']==i and all(len(v)==n+4 for v in keys.values())
 for item in cfg['meshes']:
  assert any((root/f/(item+'.npz')).exists() for f in ['city/layers','odbl']),item
 print(name,total,total+n-17,len(keys),'tracks')
 total+=n-16
assert len(edit)==13 and total==864
print('24 fps /',total,'frames /',total/24,'seconds')

