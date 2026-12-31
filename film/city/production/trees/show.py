# SPDX-License-Identifier: GPL-3.0-or-later
import bpy as b,os,sys,time,math,random
from pathlib import Path
from mathutils import Vector as V
from math import sin,cos,pi,tau
os.chdir(Path(__file__).resolve().parent)
exec(open('plane.py').read().split('def barkmat')[0])
mode,samples,width,height,gpu,label=sys.argv[sys.argv.index('--')+1:]
start=time.time()
scene.render.engine='CYCLES';scene.cycles.samples=int(samples);scene.cycles.use_denoising=True
scene.cycles.max_bounces=4;scene.cycles.diffuse_bounces=2;scene.cycles.glossy_bounces=2
scene.cycles.sample_clamp_indirect=3;scene.cycles.use_adaptive_sampling=True
scene.cycles.adaptive_threshold=.055
scene.render.resolution_x=int(width);scene.render.resolution_y=int(height)
scene.render.resolution_percentage=100;scene.render.image_settings.file_format='PNG'
scene.render.filepath=os.path.abspath('work/'+label+'.png')
scene.render.threads_mode='FIXED';scene.render.threads=6
if gpu=='gpu':
 pref=b.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.refresh_devices()
 for d in pref.devices:d.use=(d.type=='OPTIX')
 assert any(d.use for d in pref.devices)
 scene.cycles.device='GPU'
scene.view_settings.view_transform='AgX';scene.view_settings.look='AgX - Medium High Contrast'
scene.view_settings.exposure=.65 if mode!='macro' else .82
random.seed(197)
scene.world=b.data.worlds.new('Overcast skylight');scene.world.use_nodes=True;nt=scene.world.node_tree
bg=nt.nodes.get('Background')
sky=node('TexCoord').outputs['Normal'];coord=sky;split=node("SeparateXYZ");feed(split,0,sky)
cloud=ramp(noise(3.6,5),[(.24,'abbac8'),(.55,'d1dae0'),(.74,'f7f9fa')])
feed(bg,'Color',mix(cloud,'879398',ramp(split.outputs[2],[(.01,0),(.24,.94)])));feed(bg,'Strength',1.48)
def load(k):
 with b.data.libraries.load(os.path.abspath('A%d.blend'%k),link=True) as (a,z):
  z.collections=a.collections[:]
 return z.collections[0]
def instance(c,p,a=0,s=1):
 o=b.data.objects.new(c.name,None);scene.collection.objects.link(o);o.instance_type='COLLECTION';o.instance_collection=c;o.location=p;o.rotation_euler.z=a;o.scale=(s,)*3
def point(o,p,t):
 o.location=p;o.rotation_euler=(V(t)-V(p)).to_track_quat('-Z','Y').to_euler()
def cam(p,t,lens,dof=0):
 data=b.data.cameras.new('Camera');o=b.data.objects.new('Camera',data);scene.collection.objects.link(o)
 point(o,p,t);scene.camera=o;data.lens=lens;data.clip_end=2000;data.clip_start=.015
 if dof:data.dof.use_dof=True;data.dof.focus_distance=(V(t)-V(p)).length;data.dof.aperture_fstop=dof;data.dof.aperture_blades=7
 return o
sun=b.data.lights.new('Diffuse key','SUN');sun.energy=1.36;sun.angle=1.1;sun.color=(1,.958,.87)
light=b.data.objects.new('Sun',sun);scene.collection.objects.link(light);point(light,(-6,-3,8),(0,0,0))
collection=scene.collection
def box(p,dim,m,bev=0):
 x,y,z=(u/2 for u in dim);mesh=b.data.meshes.new('Block')
 mesh.from_pydata([(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[],[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)])
 o=b.data.objects.new('Block',mesh);collection.objects.link(o);o.location=p;mesh.materials.append(m)
 if bev:
  mod=o.modifiers.new('Arris','BEVEL');mod.width=bev;mod.segments=2
 return o
def surface(name,colors,scale,rough):
 m=mat(name,colors[0],rough);speck=noise(scale,4,.69)
 feed(bs,0,ramp(speck,[(.23,colors[0]),(.75,colors[1])]))
 feed(bs,'Roughness',ramp(noise(.92,5),[(.35,rough*.46),(.64,rough*1.3)]));bump(speck,.003,.57)
 return m
paver=surface('Rain polished granite',('494c50','90918b'),125,.36)
black=surface('Cast iron',('191c1a','383934'),63,.48)
soil=surface('Loam',('1b1511','4b3c2a'),49,.82)
stake=mat('Stake','71523b')
litter=[mat("Wet litter",s,.29) for s in ['645131','895e25','5b6324','9f772b','663e27']]
def pit(x):
 state=random.getstate()
 for i in range(32):
  a=U(0,tau);p=V((x,0,0))+rad(a)*U(.41,.97);p.z=.016 if max(abs(p.x-x),abs(p.y))<.757 else .001
  a=U(0,tau);d=rad(a)*U(.07,.132);w=rad(a+pi/2)*.54*d.length
  me=b.data.meshes.new("Discard")
  arr=[(0,0),(.53,-.19),(.38,-.45),(.94,-.81),(.49,-.77),(.54,-1.1),(.21,-.86),(0,-1.73),(-.25,-.90),(-.67,-1.14),(-.48,-.73),(-1,-.64),(-.54,-.48),(-.64,-.23),(-.32,-.08)]
  me.from_pydata([p+Z*.009]+[p+w*u+d*(t+.62)*.56+Z*U(.001,.012) for u,t in arr],[],[(0,j+1,1+(j+1)%len(arr)) for j in range(len(arr))])
  o=b.data.objects.new('Litter',me);collection.objects.link(o);me.materials.append(choice(litter))
 random.setstate(state)
 box((x,0,-.062),(1.54,1.54,.066),soil)
 for i in [-1,1]:
  box((x+i*.72,0,-.006),(.075,1.515,.052),black,.008)
  box((x,i*.72,-.006),(1.38,.075,.052),black,.008)
 for j in range(-16,17):
  u=j*.041;v=max(0,.194-u*u)**.5
  for s in [-1,1]:box((x+u,s*(.695+v)/2,-.005),(.026,.695-v,.035),black,.003)
 for j in range(-3,4):
  v=j*.18;u=max(0,.194-v*v)**.5
  for s in (-1,1):box((x+s*(.695+u)/2,v,-.009),(.695-u,.021,.033),black)
def single():
 instance(load(1),(0,0,0))
 pit(0)
 for s in [-1,1]:
  box((s*20.75,0,-.062),(40,75,.12),paver)
  box((0,s*19.13,-.062),(1.5,36.76,.12),paver)
 if mode=='hero':cam((1.5,-16.5,3.25),(0,0,4.98),39)
 else:
  for i in range(4):instance(b.data.collections.get("Platanus 01"),(U(-9,9),U(11,22),U(-1.6,-.35)),U(0,tau),U(.80,1.17))
  cam((.14,-1.88,2.83),(.259,-.262,3.057),51,6.3)
if mode=='row':exec(open('row.py').read())
else:single()
