# SPDX-License-Identifier: GPL-3.0-or-later
"""Build and export both race cars. Use Blender 4.2 in background mode."""
from pathlib import Path
import os
B=Path(__file__).resolve().parents[1]
for src in ['form','rolling','aero','monocoque','pontoons','driver']:
 code=B/'src'/(src+'.py')
 exec(compile(code.read_text(),str(code),'exec'))
def driver_assembly():
 start();chassis();cowling();interior()
 for s in [-1,1]:
  pods(s);foundation(s);foreplanes(s);tail(s)
 rear_planes();suspension()
 finish(car+'_Body')

def materialise():
 for m in bpy.data.materials:
  if not m.users:continue
  m.use_nodes=True;nt=m.node_tree;bs=nt.nodes.get('Principled BSDF')
  bs.inputs['Base Color'].default_value=m.diffuse_color
  bs.inputs['Roughness'].default_value=.234 if m.name not in ['Rubber','Tread','Core'] else .51
  if m.name in ['Alloy','Bolt','Machined','Rim','Gold','Hot','Tempered','Oxide','Chrome','Rotor','Glass','DarkSteel','NutR','NutB','Wire']:
   bs.inputs['Metallic'].default_value=.85
  def sample(prefix,linear=False):
   tn=nt.nodes.new('ShaderNodeTexImage');tn.image=bpy.data.images.load(str(B/'tex'/(prefix+'.png')),check_existing=True)
   if linear:tn.image.colorspace_settings.name='Non-Color'
   tn.location=(-640,80-200*len(nt.nodes))
   return tn
  if m.name.endswith('_Number'):
   tn=sample(m.name)
   nt.links.new(tn.outputs[0],bs.inputs['Base Color']);nt.links.new(tn.outputs[1],bs.inputs['Alpha'])
  if m.name in ['Rosso','Azzurro','Sun','Milk','Ocean','Sky','Pearl','HBlue']:
   bs.inputs['Coat Weight'].default_value=.88;bs.inputs['Coat Roughness'].default_value=.169
   normal='Clear';rough='Clear'
  elif m.name in ['Carbon','Rubber','Tread','Flank','Skid','Channel','Sipe']:
   rough='Twill' if m.name=='Carbon' else m.name;normal='Twill' if m.name in ['Carbon','Skid'] else m.name if m.name in ['Channel','Tread','Sipe'] else 'Rubber'
   nt.links.new(sample(('Cool'+rough) if rough in ['Rubber','Flank'] else rough+'_C').outputs[0],bs.inputs['Base Color'])
  else:continue
  if m.name=='Tread':
   nt.links.remove(bs.inputs['Base Color'].links[0]);bs.inputs['Base Color'].default_value=(.03155,.03288,.03561,1);bs.inputs['Roughness'].default_value=.68;continue
  node=nt.nodes.new('ShaderNodeNormalMap');node.location=(-235,-350)
  nt.links.new(sample(normal+'_N',True).outputs[0],node.inputs['Color']);nt.links.new(node.outputs[0],bs.inputs['Normal'])
  nt.links.new(sample(rough+'_R',True).outputs[0],bs.inputs['Roughness'])
 # Save relocatable paths to adjacent texture files.
 bpy.ops.wm.save_as_mainfile(filepath=str(B/'models'/(car+'.blend')),compress=False)
 bpy.ops.file.make_paths_relative()
 bpy.ops.wm.save_as_mainfile(filepath=str(B/'models'/(car+'.blend')),compress=False)
for F in [True,False]:
 bpy.ops.wm.read_factory_settings(use_empty=True);bpy.context.preferences.filepaths.save_version=0
 K='F' if F else 'R';C='Rosso' if F else 'Azzurro'
 car='F05' if F else 'R01'
 if K not in os.getenv('FILM_CARS','FR'):continue
 for name,h in palette.items():
  mt=bpy.data.materials.new(name);mt.diffuse_color=tuple((int(h[j:j+2],16)/255)**2.2 for j in [0,2,4])+(1,)
 # Retain existing solved kinematics verbatim, including all rod hinge locations.
 contract=json.load(open(B/'rig'/(K+'.json')))
 manifest={};rods=contract['rods']
 wheel_xyz={c:contract['mesh'][car+'_Wheel_'+c][0] for c in rods}
 driver_assembly()
 mechanism()
 for c in ['FL','FR','RL','RR']:
  front=c[0]=='F';s=1 if c[1]=='L' else -1
  wheel(s,front);finish(car+'_Wheel_'+c,wheel_xyz[c])
  hub(s,front);finish(car+'_Hub_'+c,wheel_xyz[c])
 for c,rr in rods.items():
  for j,(a,b) in enumerate(rr):
   o=bpy.data.objects[car+'_Link'].copy();bpy.context.collection.objects.link(o)
   o.name=car+'_Arm_'+c+str(j)
   d=bpy.data.objects[car+'_Wheel_'+c].location+V(b)-V(a)
   o.location=a;o.rotation_euler=d.to_track_quat('X','Z').to_euler();o.scale.x=d.length
 lk=bpy.data.objects[car+'_Link'];lk.hide_render=True;lk.hide_set(True)
 (B/'checks'/(K+'.json')).write_text(json.dumps(dict(mesh=manifest,rods=rods),indent=2))
 materialise()
 print('FILM06 CAR_READY',car,sum(x[2] for x in manifest.values())+23*manifest[car+'_Link'][2],flush=True)

