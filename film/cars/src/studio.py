# SPDX-License-Identifier: GPL-3.0-or-later
"""Run in Blender 4.2 with a generated car file open."""
from pathlib import Path
import bpy,math
from mathutils import Vector
scene=bpy.context.scene
name=Path(bpy.data.filepath).stem
scene.render.engine='CYCLES'
scene.cycles.samples=48
scene.cycles.use_denoising=True
scene.cycles.max_bounces=5
pref=bpy.context.preferences.addons['cycles'].preferences
try:
 pref.compute_device_type='OPTIX'
 pref.get_devices()
 for d in pref.devices:d.use=d.type=='OPTIX'
 if any(d.use for d in pref.devices):scene.cycles.device='GPU'
except TypeError:pass
scene.world=bpy.data.worlds.new('Daylight')
scene.world.use_nodes=True
scene.world.node_tree.nodes.get('Background').inputs[0].default_value=(.43,.51,.65,1)
scene.world.node_tree.nodes.get('Background').inputs[1].default_value=.53
scene.render.resolution_x=3200;scene.render.resolution_y=1800;scene.render.resolution_percentage=100
scene.view_settings.view_transform='AgX'
scene.view_settings.look='AgX - High Contrast'
scene.view_settings.exposure=-1.32
scene.render.use_stamp=False
# Restrict the studio saturation lift to the painted panels.
for mat in bpy.data.materials:
 if mat.name in {'Rosso','Sun','Azzurro'} and mat.use_nodes:
  bs=mat.node_tree.nodes.get('Principled BSDF')
  base=bs.inputs['Base Color']
  rgb=list(base.default_value)[:3]
  peak=max(rgb)
  base.default_value=(*(peak*(v/peak)**1.25 for v in rgb),1.)
  bs.inputs['Coat Weight'].default_value=.56
  bs.inputs['Specular IOR Level'].default_value=.29

for m in bpy.data.materials:
 if m.name.endswith('_Number') and m.use_nodes:
  bs=m.node_tree.nodes.get('Principled BSDF')
  bs.inputs['Roughness'].default_value=.51
  bs.inputs['Specular IOR Level'].default_value=.08
scene.render.image_settings.file_format='PNG'
scene.render.filepath=str(Path(bpy.data.filepath).parents[2]/'build'/(name+'.png'))
bpy.ops.mesh.primitive_plane_add(size=400,location=(0,0,-.002))
m=bpy.data.materials.new('Floor');m.use_nodes=True
b=m.node_tree.nodes.get('Principled BSDF');b.inputs[0].default_value=(.136,.155,.19,1);b.inputs['Roughness'].default_value=.33
bpy.context.object.data.materials.append(m)
for p,power,w,h,col in [((2,-4,5),550,5,2,(1,.98,.96)),((-4,1.25,3.6),590,5,.83,(.94,.97,1)),((0,0,7),365,6,1.2,(1,1,1)),((5,3,1.8),245,4,1,(1,.97,.86))]:
 bpy.ops.object.light_add(type='AREA',location=p)
 o=bpy.context.object;o.rotation_euler=(Vector((0,0,.36))-o.location).to_track_quat('-Z','Y').to_euler()
 o.data.energy=power;o.data.shape='RECTANGLE';o.data.size=w;o.data.size_y=h;o.data.color=col
bpy.ops.object.camera_add(location=(7.65,-6.5,4.12))
cam=bpy.context.object;scene.camera=cam;cam.data.lens=68
cam.rotation_euler=(Vector((.24,0,.39))-cam.location).to_track_quat('-Z','Y').to_euler()
bpy.ops.render.render(write_still=True)
