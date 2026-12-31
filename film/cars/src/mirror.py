# SPDX-License-Identifier: GPL-3.0-or-later
import bpy,os,sys,numpy as np,bmesh
from pathlib import Path
g=Path(__file__).resolve().parents[1]/'models'
file=g/'Shell2_F05_Body.fbx'
bpy.ops.wm.read_factory_settings(use_empty=True)
bpy.ops.import_scene.fbx(filepath=str(file),use_custom_normals=True)
o=next(o for o in bpy.context.scene.objects if o.type=='MESH')
me=o.data;slots=[m.name for m in me.materials];print('BASIS',o.name,o.matrix_world,len(me.polygons))
v=np.empty((len(me.vertices),3),dtype='f');me.vertices.foreach_get('co',v.ravel())

from math import *
import mathutils
x,y,z=.229,-.649,.719
shapes=[('Rosso',x,.041,.079,.036,.49),('Seal',x-.034,.008,.075,.033,.47),('Chrome',x-.037,.007,.069,.027,.52)]
bm=bmesh.new();bm.from_mesh(me)
drop=[]
for name,c,h,w,d,p in shapes:
 mask=(np.abs((v-[c,y,z])/[h,w,d])**(2/p)).sum(1)
 match=np.abs(mask-1)<.00015
 faces=[f for f in bm.faces if f.material_index==slots.index(name) and all(match[a.index] for a in f.verts)]
 print(name,len(faces),flush=True)
 assert len(faces)>=288
 drop.extend(faces)
drop.extend(f for f in bm.faces if f.material_index==slots.index('MirrorPane'))
bmesh.ops.delete(bm,geom=drop,context='FACES')
layer=bm.loops.layers.uv.active
def sp(x,p):return copysign(abs(x)**p,x)
def face(vs,m,uvs):
 f=bm.faces.new(vs);f.smooth=True;f.material_index=slots.index(m)
 for k,l in enumerate(f.loops):l[layer].uv=uvs[k]
for name,c,h,w,d,p in shapes:
 N=104;M=216
 a=[]
 for i in range(N+1):
  u=pi*(i/N-.5);cu=cos(u)
  row=[]
  for j in range(M):
   t=tau*j/M
   row.append(bm.verts.new((c+h*sp(cu*cos(t),p),y+w*sp(cu*sin(t),p),z+d*sp(sin(u),p))))
  a.append(row)
 for i in range(N):
  for j in range(M):
   ij=[(i,j),(i+1,j),(i+1,j+1),(i,j+1)]
   face([a[h0][k%M] for h0,k in ij],name,[(h0/N,k/M) for h0,k in ij])
# Dense version of original curved reflective insert. Smooth elliptic rounding restricted to corners.
N=192;M=88
a=[]
for i in range(N+1):
 row=[]
 for j in range(M+1):
  u,vv=2*i/N-1,2*j/M-1
  ax,ay=abs(u),abs(vv)
  da=max(0,(ax-.82)/.18);db=max(0,(ay-.60)/.40)
  ux=copysign(min(ax,.82)+.18*da*sqrt(1-db*db*.5),u)
  vy=copysign(min(ay,.60)+.4*db*sqrt(1-da*da*.5),vv)
  row.append((bm.verts.new((x-.04520+.00043*(ux**2+vy**2),y+.068*ux,z+.0263*vy)),((ux+1)*.5,(vy+1)*.5)))
 a.append(row)
for i in range(N):
 for j in range(M):
  vs,uvs=zip(*[a[jj][kk] for jj,kk in [(i,j),(i+1,j),(i+1,j+1),(i,j+1)]])
  face(vs,'MirrorPane',uvs)
bm.to_mesh(me);bm.free();me.validate();me.update()
o.name=me.name='Oval_F05_Body';o.select_set(True);bpy.context.view_layer.objects.active=o
bpy.ops.export_scene.fbx(filepath=str(g/(o.name+'.fbx')),use_selection=True,object_types={'MESH'},mesh_smooth_type='FACE',use_tspace=True,axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_ALL',bake_anim=False)
print('DONE',len(me.polygons),flush=True)
