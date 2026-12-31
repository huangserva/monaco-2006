# SPDX-License-Identifier: GPL-3.0-or-later
import numpy as np
for i,o in enumerate([ob for ob in scene.objects if ob.instance_collection][:4]):
 vlist=[];polys=0;tris=0
 b.context.view_layer.update()
 for child in o.instance_collection.objects:
  a=np.empty(len(child.data.vertices)*3,dtype='f')
  child.data.vertices.foreach_get('co',a)
  a=a.reshape(-1,3)
  a=a@np.array(o.matrix_world.to_3x3(),dtype='f').T
  vlist.append(a);polys+=len(child.data.polygons);tris+=len(child.data.loop_triangles)
 a=np.vstack(vlist)
 print('CLEARANCE',o.name,'pedestrian',a[a[:,1]<-.9,2].min(),'vehicle',a[a[:,1]<-4.,2].min()+.135 if a[:,1].min()<-4 else 'no overhang','height',a[:,2].max(),'span',np.ptp(a,axis=0),'polygons',polys,'triangles',tris,flush=True)
