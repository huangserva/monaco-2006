# SPDX-License-Identifier: GPL-3.0-or-later
import bpy as b,os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
scene.name='PlaneGrove | July | Platanus'
for i in range(1,5):
 with b.data.libraries.load(os.path.abspath('A%d.blend'%i),link=False) as (src,dst):
  dst.collections=src.collections
 group=dst.collections[0]
 ob=b.data.objects.new(group.name,None);scene.collection.objects.link(ob);ob.instance_type="COLLECTION";ob.instance_collection=group;ob.location.x=[-16.25,-5.15,5,15][i-1]
 group.asset_mark()
 group.asset_data.description=['Mature plane, pollarded, fresh bole sprout','Broad crown, low spreading scaffold','Young central leader, narrow crown','Upright mature plane'][i-1]
unique={}
for im in list(b.data.images):
 if not im.packed_file:continue
 key=Path(im.filepath).name
 if key in unique:
  im.user_remap(unique[key]);b.data.images.remove(im)
 else:unique[key]=im
for a in b.context.screen.areas:
 if a.type=='VIEW_3D':
  sp=a.spaces.active;sp.region_3d.view_distance=32;sp.region_3d.view_location=(0,0,4.8);sp.region_3d.view_rotation=(.79335,.60876,0,0);sp.overlay.show_overlays=False
  sp.shading.color_type='MATERIAL';sp.shading.show_cavity=True
for m in b.data.materials:
 if m.name.startswith('Plane | living'):m.diffuse_color=(.087,.154,.04,1)
 elif m.name.startswith('Plane | flaking'):m.diffuse_color=(.24,.20,.151,1)
 else:m.diffuse_color=(.098,.069,.038,1)
assert len([im for im in b.data.images if im.packed_file])>=1
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('PlaneGrove.blend'),compress=True)
b.ops.wm.open_mainfile(filepath=os.path.abspath('PlaneGrove.blend'))
assert not b.data.libraries
for ob in b.context.scene.objects:
 c=ob.instance_collection
 print(c.name,len(c.objects),sum(len(o.data.polygons) for o in c.objects),sum(len(o.data.loop_triangles) for o in c.objects),bool(c.asset_data))
for im in b.data.images:
 if im.type=='IMAGE':print(im.name,im.size[:],bool(im.packed_file))
