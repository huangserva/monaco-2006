# SPDX-License-Identifier: GPL-3.0-or-later
import bpy,json,numpy as np,os
from pathlib import Path
F=Path(__file__).resolve().parents[1]
D=F.parent
for car in ['F05','R01']:
 bpy.ops.wm.open_mainfile(filepath=str(F/'models'/(car+'.blend')),load_ui=False,use_scripts=False)
 n=car+'_Body'
 ob=bpy.data.objects[n];me=ob.data
 arr=np.empty(len(me.vertices)*3,np.float32);me.vertices.foreach_get('co',arr);a=arr.reshape(-1,3)
 nv=len(me.vertices)
 import ast, bmesh
 from mathutils import Vector as V,Matrix
 from math import *
 env=dict(globals())
 exec(ast.unparse(ast.Module(body=[n for n in ast.parse((F/'src/form.py').read_text()).body if isinstance(n,ast.FunctionDef)],type_ignores=[])),env)
 exec('def wheel_console():'+(F/'src/driver.py').read_text().split('def wheel_console():')[1].split('def helmet(')[0],env)
 env['start']();env['wheel_console']()
 pts=np.array(env['verts'])
 def code(v):return tuple(np.rint(v*100000).astype(int))
 ids=set(map(code,pts))
 idx=[i for i in np.flatnonzero((a[:,0]>.12)&(a[:,0]<.41)&(abs(a[:,1])<.17)&(a[:,2]>.4)&(a[:,2]<.69)) if code(a[i].astype(float)) in ids]
 print('turn console',len(idx),len(ids),len(pts),flush=True)
 assert len(idx)>.85*len(ids)
 o=np.array([.226,0,.553])
 alpha=0;mrot=Matrix.Rotation(radians(alpha),3,V((-1,0,.372)))
 idx=[k for k in idx if a[k,0]<.29]
 a[idx]=(a[idx]-o)@np.array(mrot).T+o
 me.vertices.foreach_set('co',arr)
 bm=bmesh.new();bm.from_mesh(me);mats=[v.name for v in me.materials]
 for sgn in [-1,1]:
  for cen,size,mat in [((.206,sgn*.13,.553),(.039,.036,.054),'Pad'),((.187,sgn*.103,.57),(.021,.022,.039),'Harness'),((.166,sgn*.132,.545),(.048,.031,.037),'Pad'),((.132,sgn*.133,.54),(.05,.033,.039),'Rosso' if car.startswith('F') else 'Azzurro')]+[((.234,sgn*.122,.521+j*.019),(.019,.025,.012),'Harness') for j in range(4)]:
   vnew=bmesh.ops.create_uvsphere(bm,u_segments=16,v_segments=10,radius=1)['verts']
   for vert in vnew:
    vert.co=mrot@V(np.array(vert.co)*size+cen-o)+V(o)
    for pol in vert.link_faces:pol.material_index=mats.index(mat if mat in mats else 'Pad');pol.smooth=True
 bm.to_mesh(me);bm.free();me.update()
 moving=set(idx)|set(range(nv,len(me.vertices)))
 for hand in [True,False]:
  obj=ob.copy();obj.data=ob.data.copy();bpy.context.collection.objects.link(obj)
  bm=bmesh.new();bm.from_mesh(obj.data);bm.verts.index_update()
  bmesh.ops.delete(bm,geom=[v for v in bm.verts if (v.index in moving)!=hand],context='VERTS')
  if hand:
   for v in bm.verts:v.co-=V(o)
  bm.to_mesh(obj.data);bm.free();obj.data.update()
  bpy.ops.object.select_all(action='DESELECT');obj.hide_set(False);obj.select_set(True);bpy.context.view_layer.objects.active=obj
  obj.location=(0,0,0);name=('Grip2_' if hand else 'Shell2_')+n
  print(name,len(obj.data.polygons),flush=True)
  bpy.ops.export_scene.fbx(filepath=str(F/'models'/(name+'.fbx')),use_selection=True,object_types={'MESH'},mesh_smooth_type='FACE',use_tspace=True,axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_ALL',bake_anim=False)