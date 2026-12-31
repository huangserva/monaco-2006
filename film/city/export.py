# SPDX-License-Identifier: GPL-3.0-or-later
"""Rebuild shot meshes and UVs from the final polygon layers."""
import bpy,numpy as np,sys,os
from pathlib import Path
source=Path(__file__).resolve().parent/'layers'
g=Path(os.environ['D'])/'geo'
g.mkdir(exist_ok=True,parents=True)
for name in sys.argv[sys.argv.index('--')+1:]:
 bpy.ops.wm.read_factory_settings(use_empty=True)
 layer=source/(name+'.npz')
 if not layer.exists():layer=source.parents[1]/'odbl'/layer.name
 with np.load(layer,allow_pickle=False) as data:
  v=data['vertices'];loops=data['loops'];ns=data['sizes'];ids=data['materials'];slots=data['slots'].tolist()
  line=data['uv'] if 'uv' in data else None
 st=np.cumsum(ns)-ns
 if name.startswith('PrintG') and slots==['panel']:
  # Original UVs restart at each curved board, which spans several quads.
  ids=((np.cumsum(line[st,0]<.003)-1)%2).astype('i')
  slots=['BoardRed','BoardGreen']
 elif 'panel' in slots:
  mask=np.flatnonzero(ids==slots.index('panel'))
  slots+=['BoardRed','BoardGreen']
  ids[mask]=len(slots)-2+np.arange(len(mask))%2
 if name in ('Plane1','Plane2','Plane3','Plane4','Shrub'):
  slots=['Branch' if x=='wood' else x for x in slots]
 assert len(loops)==sum(ns.tolist()) and len(ns)==len(ids)
 me=bpy.data.meshes.new(name)
 me.vertices.add(len(v));me.vertices.foreach_set('co',v.ravel())
 me.loops.add(len(loops));me.loops.foreach_set('vertex_index',loops)
 me.polygons.add(len(ns));me.polygons.foreach_set('loop_start',st.astype('i'))
 for slot in slots:me.materials.append(bpy.data.materials.new('MC_'+slot))
 me.polygons.foreach_set('material_index',ids)
 if name.startswith(('Plane','Rosette')) or name in ('MountainB2','PavillonK','VoilesK','GravelBedJ','LowMyrtleJ'):
  me.polygons.foreach_set('use_smooth',np.ones(len(ns),bool))
 me.update(calc_edges=True)
 pts=v[loops];uv=me.uv_layers.new(name='UVMap')
 sz={'ApronF':6,'Tarmac':2,'Inox':2,'Lawn':2,'Roof':3,'Honey':2,'Chalk':1,'Suite':2.4,'ShadeC':2.6,'Drape':2,'Sash':2.5}
 nn=np.cross(pts[st+1]-pts[st],pts[st+ns-1]-pts[st])
 dirs=np.argmax(abs(nn),axis=1)
 uvs=pts[:,:2].copy()
 for i in [0,1]:
  test=(np.repeat(dirs,ns)==i)
  uvs[test,0]=pts[test,1-i]
  uvs[test,1]=pts[test,2]
 uvs/=np.repeat(np.array([sz.get(k,2.5) for k in slots])[ids],ns)[:,None]
 if name in ('CornicheH','CornichePins') and 'TuileH' in slots:
  for i in np.flatnonzero(ids==slots.index('TuileH')):
   a=slice(st[i],st[i]+ns[i]);z=nn[i]/(np.linalg.norm(nn[i])+1e-12)
   t=np.cross(z,[0.,0.,1.])
   if np.linalg.norm(t)<.0001:t=np.array([1.,0.,0.])
   t=t/np.linalg.norm(t);uvs[a]=pts[a]@np.column_stack([t,np.cross(z,t)])/4.32
 if name.startswith('RoadE') or name in ('MountainB2','HillsideB2','Palace2','RetraitPalace','RivageSol','RivageM','ArcadeK','ParterreK','CornicheH','CornichePins','LipGG','GalvaG','SortieG','TrottoirG','SalleGG1714'):
  uvs-=np.repeat(np.floor(uvs[st]),ns,axis=0)
 if line is not None and not name.startswith('RoadE'):uvs=line
 if 'panel' in slots and line is None:
  for i in mask:
   assert ns[i]==4
   uvs[st[i]:st[i]+4]=[(0,0),(1,0),(1,1),(0,1)]
 uv.data.foreach_set('uv',np.ascontiguousarray(uvs,dtype='f').ravel())
 if name.startswith('RoadE'):
  uv2=me.uv_layers.new(name='Line');uv2.data.foreach_set('uv',np.ascontiguousarray(line,dtype='f').ravel())
 if name=='MountainB2':
  import bmesh
  bm=bmesh.new();bm.from_mesh(me);bmesh.ops.remove_doubles(bm,verts=list(bm.verts),dist=.0006);bm.to_mesh(me);bm.free()
 me.validate();me.update()
 ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob)
 ob.select_set(True);bpy.context.view_layer.objects.active=ob
 bpy.ops.export_scene.fbx(filepath=str(g/(name+'.fbx')),use_selection=True,object_types={'MESH'},mesh_smooth_type='FACE',axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_ALL',bake_anim=False)
 print('MESH',name,len(me.polygons),flush=True)
