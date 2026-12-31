# SPDX-License-Identifier: MIT
from commonG import *
from collections import Counter
# Rebuild the clipped viewing sector from the source grids and leave a clean hand-off to the quay walls.
v,f,m=loadmesh('Harbour3')
for t,k in zip(f,m):
 if len(t)==3 and k in ('concrete','PineH','RockH','rock','CalcH'):continue
 p=v[list(t)]
 if k=='paving' and p[:,2].min()>1.99:k='ApronF'
 if k in ('slate','cream','iron','silver') and -216<p[0,0]<-203 and -59<p[0,1]<-40 and p[:,2].max()>=4:continue
 face(k,*p)
save('QuayB2')
v,f,m=loadmesh('SierraD')
for t,k in zip(f,m):
 if k=='marina':continue
 p=v[list(t)].copy();x,y,z=p.mean(0)
 if x>680 or y<-375:continue
 for a in p:
  if -312<a[0]<-13 and -130<a[1]<224:
   a[2]=min(a[2],np.clip((-a[0]-273)/13,0,1)*3-1.44)
  if -341<a[0]<-280 and -150<a[1]<205:a[2]=max(a[2],1.82)
 face('PineH' if k=='ridge' else 'RockH' if k=='rock' else 'GraniteH',*p)
v,f,m=loadmesh('DistantD')
for t in f:
 if v[t[0],0]<670:face('PineH',*v[list(t)])
save('MountainB2')
# Complete city to the west of the previous still camera's frustum.
v,f,m=loadmesh('CascadeD')
for t,k in zip(f,m):
 p=v[list(t)];x,y,z=p.mean(0)
 if x>165 or y< -125 or y>1300:continue
 if y>190 and abs(x+226)<.406*y+15:continue
 if y<192 and x> -278:continue
 if z>195 and y<300:continue
 face(dict(slate='terra',wallB='Riviera',plaster='Suite').get(k,k),*p)
save('HillsideB2')
