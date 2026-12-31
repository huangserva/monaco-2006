# SPDX-License-Identifier: GPL-3.0-or-later
from pathlib import Path
import os,sys,numpy as np
exec(open('plane.py').read().split('half=[')[0])
random.seed(732)
def scan(file,sz,raw=False):
 im=b.data.images.load(os.path.abspath('scans/'+file+'.jpg'))
 if raw:im.colorspace_settings.name='Non-Color'
 im.pack()
 t=node('TexImage',image=im,projection="BOX",projection_blend=.26)
 feed(t,0,stretch(coord,(sz,sz,sz*.88)))
 return t.outputs[0]
nt=wood.node_tree;bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED');coord=next(n for n in nt.nodes if n.type=='TEX_COORD').outputs['Object']
base=bs.inputs[0].links[0].from_socket
pat=scan('japanese_sycamore_Diffuse_4k',.69)
relief=scan('japanese_sycamore_Displacement_4k',.69,True)
low=scan('bark_platanus_Diffuse_2k',.86)
lowrelief=scan('bark_platanus_Displacement_2k',.86,True)
s=node('SeparateXYZ');feed(s,0,coord)
d=node('Math',operation='MULTIPLY');feed(d,0,s.outputs[2]);feed(d,1,.42)
rise=ramp(d.outputs[0],[(.29,.05),(.9,1)])
upper=ramp(pat,[(.08,'555348'),(.19,'72705f'),(.24,'87836d'),(.31,'94937c'),(.356,'ada687'),(.46,'cab991'),(.68,'dad4b4')])
lower=ramp(low,[(.01,'3f3c33'),(.05,'655d4e'),(.089,'7e7966'),(.148,'a0997d'),(.26,'d0bb8e')])
feed(bs,0,mix(base,mix(lower,upper,rise),.72))
h=mix(low,relief,rise)
detail=bump(h,.011,.80)
detail=bump(mix(lowrelief,pat,rise),.003,.67,detail)
bump(noise(370),.001,.33,detail)
heart=mat('Aged end grain','7e6a56')
im=b.data.images.load(os.path.abspath('FBX/GrowthB.png'));im.pack()
col=node('TexImage',image=im).outputs[0];feed(bs,0,col);bump(col,.003,.79)
collar=mat('Lenticels','574a37')
fac=node('VertexColor',layer_name='Transition').outputs[0]
feed(bs,0,mix(ramp(noise(60),[(.28,'37291f'),(.55,'52422f'),(.72,'806b46')]),ramp(noise(24,5),[(.34,'594c3e'),(.61,'928c72')]),fac))
bump(noise(183),.002,.63)
def ring(center,d,a,r,height):
 z=d.normalized();x=z.orthogonal().normalized();y=z.cross(x)
 v=(x*cos(a)+y*sin(a))*(1+.059*sin(3*a)+.033*sin(7*a)+.014*sin(19*a))
 return center+r*v+z*(height+(.0033*sin(2*a)+.002*sin(5*a)+.001*cos(13*a))*min(1,r/.066))
def rim(center,d,rows,name,mat0,cap=False):
 mesh=Mesh();uv=[];n=104
 for i,(r,h) in enumerate(rows):
  for j in range(n):
   a=tau*j/n
   p=ring(center,d,a,r,h)
   mesh.v.append(p);uv.append((.5+.493*r/.052*cos(a),.5+.493*r/.052*sin(a)))
   if i:
    k=i*n+j;l=i*n+(j+1)%n
    mesh.f.append((k-n,l-n,l,k))
 if cap:mesh.f.append(tuple(range(len(mesh.v)-n,len(mesh.v))))
 o=mesh.flush(name,mat0)
 if cap:
  me=o.data;arr=np.empty(len(me.loops),dtype='i');me.loops.foreach_get('vertex_index',arr)
  me.uv_layers.new(name="Grain").data.foreach_set("uv",np.asarray(uv,dtype='f')[arr].ravel())
def graft(group):
 global collection
 collection=group
 p=V((-.048,-.197,2.883));d=V((-.37,-1,.45)).normalized()
 rim(p,d,[(.109,.063),(.101,.088),(.094,.116),(.084,.132),(.076,.147),(.069,.152),(.061,.154),(.056,.150),(.05,.144),(.047,.134),(.046,.122)],'08 | rolling callus',wood)
 rim(p,d,[(.052,.131),(.049,.134),(.045,.136),(.037,.135),(.027,.134),(.013,.134),(.004,.133)],'09 | exposed heart',heart,True)
 stem=next(o for o in group.objects if o.name.startswith('03'))
 ar=np.array([v.co[:] for v in stem.data.vertices[-54:]]).reshape(6,9,3).mean(axis=1)
 print('BRANCH_BASE',ar,flush=True)
 path=list(map(V,ar))
 rim(path[1],path[2]-path[0],[(.084,-.052),(.081,-.032),(.073,-.014),(.067,.002),(.060,.011),(.057,.017),(.052,.021),(.046,.024),(.041,.028),(.038,.032),(.036,.037),(.03,.041),(.027,.043)],'11 | branch collar',wood)
 tube0=Mesh()
 pts=[path[0],path[0].lerp(path[1],.79),path[1],path[1].lerp(path[2],.29),path[1].lerp(path[2],.64),path[2],path[2].lerp(path[3],.47),path[3],path[4],path[5]]
 tube(tube0,pts,[.054,.051,.045,.039,.031,.024,.019,.016,.013,.010],24,.105)
 graft=tube0.flush('10 | twig shoulder',collar)
 attr=graft.data.color_attributes.new('Transition','BYTE_COLOR','POINT')
 for j,v in enumerate(attr.data):
  f=[1,1,1,.94,.85,.69,.56,.42,.26,.08][j//24];v.color=(f,f,f,1)
for k in [1]:
 with b.data.libraries.load(os.path.abspath('work/v5/A%d.blend'%k),link=False) as (src,dst):dst.collections=src.collections
 group=dst.collections[0]
 for o in group.objects:
  if o.name.startswith('01'):o.data.materials[0]=wood
 if k==1:graft(group)
 b.data.libraries.write(os.path.abspath('A%d.blend'%k),{group},fake_user=True,compress=True)
 if k==1:
  scene.collection.children.link(group)
  b.ops.object.select_all(action='DESELECT')
  for o in group.objects:
   n=int(o.name[:2]);o.select_set(True)
   name={1:'Bark',2:'Wound',3:'Shoot',4:'Shoot',5:'Stalk',6:'Leaves',7:'Flake',8:'Bark',9:'End',10:'Joint',11:'Bark'}[n]
   m=b.data.materials.get(name) or b.data.materials.new(name);o.data.materials[0]=m
   if n==6:o.data.color_attributes.active_color_index=0
  b.context.view_layer.objects.active=group.objects[0]
  b.ops.export_scene.fbx(filepath=os.path.abspath('FBX/PlaneHero.fbx'),use_selection=True,apply_scale_options='FBX_SCALE_ALL',axis_forward='-Y',axis_up='Z',mesh_smooth_type='FACE',colors_type='LINEAR',object_types={'MESH'},bake_anim=False,use_mesh_modifiers=False)
  scene.collection.children.unlink(group)
 print('Grafted',k,flush=True)
