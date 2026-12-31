# SPDX-License-Identifier: MIT
from commonG import *
from placenames import sign
s=open('icons.py').read();exec(s[s.index('def facade'):s.index('facade((226')])
def wing(a,b,z=15,floors=6,step=3.41):
 n=len(M);facade(a,b,z,floors,step,3.07,'paris')
 for i in range(n,len(M)):
  if M[i]=='wall':M[i]='Suite'
  if M[i]=='cream':M[i]='Chalk'
  if M[i]=='glass':M[i]=rand.choice(['Smoke','pane','GlassC'])
wing([252.03,479.40],[268.08,467.28],41.82,4,4)
save('BalconSquare')
json.dump([[rand.choice([1,2,3]),261.+rand.uniform(-2.8,9.),rand.uniform(478,484),44.,rand.randrange(360),rand.uniform(.87,1.7)] for j in range(12)],open('gardenLink.json','w'))
for name in ['DescentV','EndRoadN']:
 v,f,m=loadmesh(name)
 for t,k in zip(f,m):
  a=v[list(t)]
  if len(a)!=4 or k not in ('Suite','Riviera','blush','warm','wall') or np.ptp(a[:,2])<12 or abs(np.linalg.norm(a[1]-a[0])-3.9)>.04:continue
  v0,v1=a[1,:2],a[0,:2]
  u=norm(v1-v0);d=np.r_[-u[1],u[0]]
  wing(v0+d*.092,v1+d*.092,a[0,2],int(round(np.ptp(a[:,2])/3.62)),3.62)
save('RetourLink')
# Slab, bearing lines and chamber behind the cantilevered hotel.
for k,v,z,h in json.load(open(D/'buildings.json'))[0]:
 if k!=176722821:continue
 b=shapely.orient_polygons(Polygon(v).buffer(-2.125))
 prism(b,24.44,24.96,'CimentD','Suite')
 for u,w in zip(b.exterior.coords,b.exterior.coords[1:]):
  size=math.dist(u,w);theta=atan2(*(np.subtract(w,u)[::-1]));at,row=frame([*u,0],theta)
  if size<1.:continue
  for j in range(3):
   row('Suite',size/2,.0,13.06+j*3.82,size,.87,.49)
   row('Smoke',size/2,.31,15+j*3.82,size,.12,3.51)
   row('Riviera',size/2,-.47,13.64+j*3.82,size,.09,.64)
   row('iron',size/2,-.49,14.1+j*3.82,size,.07,.054)
  for x in np.linspace(0,size,2+int(size/4.2)):
   row('CimentD',x,-.12,18.91,.35,.84,11.81)
   row('CimentD',x,.58,9.29,.8,1.21,7.39)
save('DeckLink')
# Continue the gallery around the previous near-camera vanishing point.
for i in range(ix(1730),ix(1770)):
 for j in range(10):
  h=.08+.495*j
  face('glaze' if j!=1 else 'ochre',road(i,-6.23,h),road(i+1,-6.23,h),road(i+1,-6.23,h+.48),road(i,-6.23,h+.48))
for i in range(ix(1731),ix(1835)):
 for u0,u1,z0,z1 in [(5.93,5.93,0,5.03),(-6.45,6.29,4.988,4.988)]:
  face('CimentD',road(i,u0,z0),road(i+1,u0,z0),road(i+1,u1,z1),road(i,u1,z1))
at,row=frame(P[ix(1733)],atan2(*T[ix(1733)][::-1]));row('graphite',0,0,2.44,.23,16,5.3)
save('SouthLink')
v,f,m=loadmesh('SortieG')
for t,k in zip(f,m):
 if k!='GPRed':face(k,*v[list(t)])
save('ReflectionLink')
for t,k in zip(f,m):
 if k=='GPRed':face(k,*v[list(t)])
save('FireLink')
# Hotel side returns and seafront hotel wing in gap.
wing([383.18,615.53],[368.85,614.61],14.5,9,3.32)
wing([369.07,614.71],[368.04,632.45],14.5,9,3.32)
wing([367.5,560.6],[344.5,567.15],17.6,5,3.43)
wing([344.5,567.15],[329.5,581.65],17.4,6)
wing([365.4,641.8],[339.,634.3],14.,7)
save('HotelLink')
v,f,m=loadmesh('CapMartin')
for t,k in zip(f,m):
 if k=='concrete':continue
 if k in ('earth','marina','merD','PineD','sea') or abs(v[t[0],0]-370)<120 and abs(v[t[0],1]-590)<120:face(k,*v[list(t)])
save('HorizonLink')
