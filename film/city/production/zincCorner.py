# SPDX-License-Identifier: MIT
from proj13 import *
import shapely
from shapely.geometry import MultiPoint,LineString
s=np.load(D/'track.npz');P=s['P'];W=s['W'];L=s['L']
track=cKDTree(P[:,:2])
barrier=LineString((P[:,:2]-L*W[:,None])[2580:2740])
res=[]
build=''
for n,a,b in [('ZincFin',6938,13813),('ZincAngle',46626,49476)]:
 v,f,m=load(n);ids=np.unique(np.concatenate(f[a:b]))
 assert not np.intersect1d(ids,np.concatenate(f[:a]+f[b:])).size
 assert m[a]=='Suite' and len(ids)>10000
 before=v.copy()
 for step in [0,1]:
  if step:v[ids,:2]+=[2.45,-1.95]
  for label,idx in [('整栋',ids),('柱脚及裙楼',ids[v[ids,2]<38.0])]:
   d,j=track.query(v[idx,:2]);h=d-W[j]
   poly=MultiPoint(v[idx,:2]).convex_hull
   res.append([n,label,'后' if step else '前',len(idx),round(float(min(h)),4),round(float(barrier.distance(poly)),4)])
   if step:assert barrier.distance(poly)>.78
  d,j=track.query(v[:,:2])
  if step:assert min(d-W[j])>.78
 name='Recul'+n
 pickle.dump((v,f,m),open(D/'geo'/(name+'.pkl'),'wb'),protocol=5)
 build=build.replace("'"+n+"'","'"+name+"'")
 print(res[-2:],flush=True)
