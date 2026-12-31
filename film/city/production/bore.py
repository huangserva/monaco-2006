# SPDX-License-Identifier: MIT
from commonG import *
src=open('facelift.py').read()
src=src[src.index('for k,v,z,h'):src.index("save('DeckLink')")]
exec(src.replace("   row('CimentD',x,.58,9.29,.8,1.21,7.39)","""   xy=at(x,.58,9.29)
   if np.linalg.norm(P[ix(1850):ix(2170),:2]-xy[:2],axis=1).min()>8.1:row('CimentD',x,.58,9.29,.8,1.21,7.39)"""))
save('LintelPac')
v,f,m=loadmesh('SortieG')
for t,k in zip(f,m):
 if k not in ('GPRed','signal'):face(k,*v[list(t)])
save('QuietPac')
for i in range(ix(1678),ix(1770)):
 for j in range(10):
  h=.08+.495*j
  face('glaze' if j!=1 else 'ochre',road(i,-6.23,h),road(i+1,-6.23,h),road(i+1,-6.23,h+.48),road(i,-6.23,h+.48))
for i in range(ix(1678),ix(1835)):
 for u0,u1,z0,z1 in [(5.93,5.93,0,5.03),(-6.45,6.29,4.988,4.988),(-6.4,6.4,-.047,-.047)]:
  face('graphite' if z0<0 else 'CimentD',road(i,u0,z0),road(i+1,u0,z0),road(i+1,u1,z1),road(i,u1,z1))
 if i%8==0:
  at,row=frame(P[i],atan2(*T[i][::-1]))
  row('iron',0,5.8,2.5,.34,.36,5.01)
  if i<ix(1730):row('LumCoolG',0,-4.5,4.72,2.83,.29,.049)
save('ContinuityPac')
# Fill remaining retaining wall and terminate the planter with a rounded hedge
for i in range(ix(1442),ix(1452)):
 x=road(i,W[i]+1.45,.01);y=road(i+1,W[i+1]+1.45,.01)
 face('Riviera',x,y,y-up*6,x-up*6)
for i in range(ix(1448),ix(1452)):
 for d in [1.86,2.21,2.61,3.1,3.47]:
  q=road(i,W[i]+d,.14)
  rad=rand.uniform(.25,.42)
  for j in range(6):
   a=vec(j*tau/6);b=vec((j+1)*tau/6)
   face(rand.choice(['MyrtleJ','LeavesJ','HerbJ']),q+rad*a,q+rad*b,q+up*rad*.9+.66*rad*b,q+up*rad*.9+.66*rad*a)
box('Riviera',[382.88,608.94,18.5],[.52,12.21,3.52],-.754)
save('ReturnPac')
