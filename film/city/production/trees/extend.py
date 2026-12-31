# SPDX-License-Identifier: GPL-3.0-or-later
from pathlib import Path
import os,sys,numpy as np
exec(open('plane.py').read().split('class Mesh:')[0])
Path('FBX').mkdir(exist_ok=True)
for k in range(1,5):
 filename=os.path.abspath("A%d.blend"%k)
 with b.data.libraries.load(filename,link=False) as (src,dst):dst.collections=src.collections
 group=dst.collections[0]
 for o in group.objects:
  if o.name.startswith('01'):o.data.materials[0]=wood
  if o.name.startswith('06'):o.data.materials[0]=blade
  if k==1:
   verts=o.data.vertices
   a=np.empty(len(verts)*3,dtype='f');verts.foreach_get('co',a);a=a.reshape(-1,3)
   z=a[:,2];r=np.linalg.norm(a[:,:2],axis=1)
   factor=np.clip((z-7.55)/1.94,0,1)
   z-=factor*factor*(.59+.12*np.sin(a[:,0]*2))
   a[:,:2]*=(1+.105*factor[:,None])
   verts.foreach_set('co',a.ravel());o.data.update()
   if o.name.startswith('06'):print("MAIN",a.min(axis=0),a.max(axis=0))
 b.data.libraries.write(filename,{group},fake_user=True,compress=True)
 scene.collection.children.link(group)
 b.ops.object.select_all(action='DESELECT')
 for o in group.objects:
  n=int(o.name[:2]);o.select_set(True)
  if n==1:name='Bark'
  elif n==6:name='Leaves'
  elif n==7:name='Flake'
  elif n==2:name='Wound'
  elif n==5:name='Stalk'
  else:name='Shoot'
  m=b.data.materials.get(name) or b.data.materials.new(name);o.data.materials[0]=m
  if n==6:o.data.color_attributes.active_color_index=0
 b.context.view_layer.objects.active=group.objects[0]
 b.ops.export_scene.fbx(filepath=os.path.abspath('FBX/Plane%d.fbx'%k),use_selection=True,apply_scale_options="FBX_SCALE_ALL",axis_forward="-Y",axis_up="Z",mesh_smooth_type="FACE",colors_type="LINEAR",object_types={"MESH"},bake_anim=False,use_mesh_modifiers=False)
 scene.collection.children.unlink(group)
 print("Exported",k,flush=True)
