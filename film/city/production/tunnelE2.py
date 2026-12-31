# SPDX-License-Identifier: MIT
from geo import *
v,f,m=pickle.load(open(geom/'LouisE.pkl','rb'))
for t,k in zip(f,m):
 p=v[list(t)]
 if k in ('cream','CimentD') and p[:,2].max()>30.95:continue
 face(k,*p)
for k,v,z,h in json.load(open(D/'buildings.json'))[0]:
 if k!=176722821:continue
 b=shapely.orient_polygons(Polygon(v).buffer(-2))
 prism(b,24.95,35.33,'Riviera','CimentD')
 for u,w in zip(b.exterior.coords,b.exterior.coords[1:]):
  size=math.dist(u,w);theta=atan2(*(np.subtract(w,u)[::-1]))
  at,row=frame([*u,0],theta)
  if size<.6:continue
  for j in range(3):
   row('Suite',size/2,-.7,24.98+j*3.4,size,1.55,.24)
   row('Smoke',size/2,-.1,26.69+j*3.4,size*.975,.22,2.72)
   for h0 in [.44,1.07]:row('paving',size/2,-1.43,24.98+j*3.4+h0,size,.16,.14)
  for s0 in np.arange(.6,size,4):row('cement',s0,-.27,30,.22,.58,10.4)
# Continuous undercroft, block light at the real deck, leave bays open
for i in range(ix(1930),ix(2097)):
 if i%21==0:
  at,row=frame(P[i],atan2(*T[i][::-1]));row('Suite',0,8.35,(24.96-Z[i]+5.12)*.5,1.15,1.,24.96-Z[i]-5.12)
 for j in [-6.2,0]:
  face('cement',road(i,j,24.93-Z[i]),road(i+1,j,24.93-Z[i+1]),road(i+1,j+7,24.93-Z[i+1]),road(i,j+7,24.93-Z[i]))
save('LouisPort')
for name in ['SierraD','DistantD','MouillageD']:
 v,f,m=pickle.load(open(geom/(name+'.pkl'),'rb'))
 for t,k in zip(f,m):
  p=v[list(t)];x,y,z=p.mean(0)
  if k!='marina' and name!='MouillageD' and (x<170 or y>400+(x-240)*1.7 or y<80-.18*(x-240)):continue
  face('PineD' if k=='ridge' else k,*p)
save('LouisBay')
