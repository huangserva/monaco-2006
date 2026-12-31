# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
import csv
from scipy.spatial import cKDTree
v,f,m=loadmesh('RakeFinal');d,idx=tree.query(v[:,:2]);h=d-W[idx]-.57
def cut(t,k):
 p=[]
 for a,b in zip(t,t[1:]+t[:1]):
  if h[a]>=0:p.append(v[a])
  if h[a]*h[b]<0:
   x,y=(a,b) if h[a]>=0 else (b,a)
   u=v[x].copy();w=v[y].copy()
   for _ in range(18):
    mid=(u+w)*.5;l,j=tree.query(mid[:2])
    if l-W[j]>.57:u=mid
    else:w=mid
   p.append(u)
 if len(p)>=3:face(k,*p)
for t,k in zip(f,m):cut(tuple(t),k)
p=np.array(V);d,idx=tree.query(p[:,:2]);print('Min',min(d-W[idx]),flush=True);assert min(d-W[idx])>.53
save('StandClipped')
