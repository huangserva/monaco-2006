# SPDX-License-Identifier: MIT
from commonG import *
for name,dst in [('Harbour2','Harbour3'),('RoadEGP','RoadE2P')]:
 v,f,m=loadmesh(name);keep=[]
 for t,k in zip(f,m):
  p=v[list(t)];x,y,z=p.mean(0);bad=False
  if name=='Harbour2':
   bad=k in ('iron','gun','blue','Riviera') and -247<x< -224.7 and -15<y<26 and z>1.93
  elif k=='iron' and z>3.04 and -236<x< -225 and -20<y<23:bad=True
  keep.append(not bad)
 f2,m2=zip(*[(t,k) for t,k,b in zip(f,m,keep) if b]);print(name,sum(keep),len(f))
 pickle.dump((v,f2,m2),open(geom/(dst+'.pkl'),'wb'))
 if name=='RoadEGP':np.save(geom/(dst+'.npy'),np.load(geom/(name+'.npy'))[np.repeat(keep,list(map(len,f)))])
