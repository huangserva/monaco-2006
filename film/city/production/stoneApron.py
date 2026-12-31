# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
v,f,m=loadmesh('RoadEGH')
center=np.array([v[list(t)].mean(0) for t in f])
k=tree.query(center[:,:2])[1]
keep=(a[k]>1330)&(a[k]<1637)
print("Far track culled",sum(~keep))
np.save(geom/'RoadEApron.npy',np.load(geom/'RoadEGH.npy')[np.repeat(keep,list(map(len,f)))])
for t,mt,b in zip(f,m,keep):
 if b:face(mt,*v[list(t)])
save('RoadEApron')
at,row=frame([362.,571.35,21.79],-.36)
def top(x,y):return 1.38-.115*x+.54*y+.19*sin(x*.87+.41*y)+.26*sin(y*1.21+x*.36)
# Return both sides of every outer masonry terrace all the way to the next lower retaining wall.
for x in np.arange(-29,6,.48):
 h=top(x,0);row('StoneD',x,-1.58,h/2-4.18,.54,3.38,8.18+h)
 for j in range(17):
  z=h-2.49-j*.337
  row(rand.choice(['StoneD','StoneD','GravelH']),x+.04,.107,z,.49,.59,.331)
for x in [-28.88,5.97]:
 for y in np.arange(0,22,.49):
  h=top(x,y);row('StoneD',x,-y,h/2-4.12,.62,.64,h+7.98)
# Roadside set-back, railings and ground under the bank.
grove=json.load(open('orangerie.json'))
for i in range(ix(1435),ix(1471)):
 def verge(k,d,z):return road(k,-W[k]-d,z)
 for d0,z0,d1,z1 in [(.3,-.12,5.2,.04),(5.2,.04,12,.8),(12,.8,22,.83)]:
  face('GravelH',verge(i,d0,z0),verge(i+1,d0,z0),verge(i+1,d1,z1),verge(i,d1,z1))
 for z in [.126,.47,.815]:
  bar('StoneD',verge(i,1.88,z),verge(i+1,1.88,z),.56,.354)
 bar('Suite',verge(i,1.88,1.04),verge(i+1,1.88,1.04),.68,.142)
 if i%2==0:
  cyl('Suite',verge(i,1.88,1.42),.063,.71,12)
  grove.append([0,*verge(i,3.6,.19),rand.randrange(360),.74])
 if i%9==0 and i<ix(1460):grove.append([rand.randrange(1,5),*verge(i,6.1,-.012),rand.randrange(360),.69])
 bar('Suite',verge(i,1.88,1.81),verge(i+1,1.88,1.81),.185,.147)
for i in range(11):
 x=-34+i*.97;grove.append([rand.randrange(1,5),*at(x,-3.6,3.64),rand.randrange(360),1.09])
json.dump(grove,open('villas.json','w'))
save('Terrasse')
