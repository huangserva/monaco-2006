# SPDX-License-Identifier: GPL-3.0-or-later
import bpy,numpy as np
from pathlib import Path
directory=Path('layers');directory.mkdir(exist_ok=True)
trees='PlaneGrove' in bpy.data.filepath
for j in range(4 if trees else 1):
 groups=[]
 for o in bpy.data.objects:
  if o.type!='MESH':continue
  if trees:
   if int(o.name.partition('.')[2] or 0)!=j or int(o.name[:2])>7:continue
   m=['','bark','wood','trunk','wood','pine','leaf','bark'][int(o.name[:2])]
  else:m='pine' if o.name.startswith('Block') else 'leaf'
  mesh=o.data
  p=np.empty(len(mesh.vertices)*3,'f');mesh.vertices.foreach_get('co',p)
  t=np.asarray(o.matrix_world)
  v=(p.reshape(-1,3)@t[:3,:3].T+t[:3,3]).astype('f')
  l=np.empty(len(mesh.loops),'i');mesh.loops.foreach_get('vertex_index',l)
  n=np.empty(len(mesh.polygons),'i');mesh.polygons.foreach_get('loop_total',n)
  groups.append((v,l,n,m))
 off=0;names=['bark','wood','trunk','pine','leaf']
 for v,l,n,m in groups:l+=off;off+=len(v)
 np.savez_compressed(directory/(('Plane%d'%(j+1) if trees else 'Shrub')+'.npz'),vertices=np.vstack([v for v,l,n,m in groups]),loops=np.concatenate([l for v,l,n,m in groups]),sizes=np.concatenate([n for v,l,n,m in groups]),materials=np.concatenate([np.full(len(n),names.index(m),'i') for v,l,n,m in groups]),slots=np.array(names))
 print('SAVED',j,off,flush=True)
