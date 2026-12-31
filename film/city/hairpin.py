# SPDX-License-Identifier: MIT
from detail import *
from plants import *

# Recessed service core entirely behind the four open loggias
b=Polygon(next(p for k,p,z,h in json.load(open(D/'buildings.json'))[0] if k==2093796))
pass
for start,end,count in [((369,556),(391,554),5),((391,554),(428,598),13)]:
 q=np.subtract(end,start);theta=atan2(q[1],q[0]);length=np.linalg.norm(q);dx=length/count
 at,row=frame(np.r_[start,20.35],theta)
 row('glaze',length/2,-5.36,7.15,length,4.,20.6)
 row('mirror',length/2,-1.3,2.34,length,.23,4.63)
 row('Suite',length/2,-1.2,-3.38,length,5.,6.6)
 for k in range(count*3+1):row('iron',k*dx/3,-1.1,2.23,.08,.18,4.54)
 # glass porte cochère with open lattice beams
 row('pane',length*.5,1.4,4.32,length,5.5,.13)
 for k in range(count+1):
  x=k*dx
  row('Riviera',x,3.67,2.15,.18,.18,4.25)
  for z in [3.78,4.25]:row('silver',x,1.55,z,.065,5.27,.065)
  for j in range(8):bar('pearls',at(x,j*.64-1,3.8+.43*(j%2)),at(x,(j+1)*.64-1,4.23-.43*(j%2)),.065)
 for k in range(2*count):bar('Riviera',at(k*dx/2,4.1,3.72),at((k+1)*dx/2,4.1,4.28),.05)
 row('Riviera',length*.5,4.12,3.7,length,.09,.11)
 for j in range(4):
  z=4.62+j*3.19;y=-j*.166
  row('Riviera',length*.5,y-1.62,z,length+.23,3.92,.25)
  row('cream',length*.5,y+.29,z+.026,length+.23,.16,.3)
  for k in range(count+1):
   x=k*dx
   row('Riviera',x,y-1.82,z+1.58,.23,3.94,3.22)
   if k==count:continue
   x+=.5*dx
   color=rand.choice(['RoomGB','RoomGHaze','RoomGSea','RoomGB','RoomGHaze'])
   row(color,x,y-2.81,z+1.61,dx-.21,.16,2.97)
   row('Smoke',x,y-2.711,z+.54,dx-.21,.03,.78)
   if rand.random()<.19:
    row('RoomGNew',x+rand.uniform(-.7,.7),y-2.672,z+2.46,.63,.043,.068)
    row('RoomGShade',x+.27,y-2.684,z+2.588,.67,.02,.107)
   for s in [-1,1]:
    nfold=rand.choice([4,5,7,9,10,13,18])
    for fold in range(nfold):row(rand.choice(['RoomGShade','RoomGSheer','Drape']),x+s*(dx/2-.16-.086*fold),y-2.685+.028*(fold%2),z+1.61,.09,.046,2.77)
   for s in [-1,0,1]:row('silver',x+s,y-2.62,z+1.55,.053,.08,2.98)
   for h in [.27,1.14]:row('gun',x,y+.16,z+h,dx,.052,.05)
   for s in np.arange(-dx*.48,dx*.5,.16):row('iron',x+s,y+.16,z+.71,.019,.019,.86)
   cyl('teak',at(x,y-1,z+.82),.43,.063,16);cyl('gun',at(x,y-1,z+.15),.05,.7,8)
   for s in [-1,1]:
    row('teak',x+.8*s,y-1,z+.56,.53,.51,.08)
    for u in [-.22,.22]:
     row('wood',x+s*1.02,y-1+u,z+.57,.04,.04,.96)
     row('wood',x+s*.59,y-1+u,z+.34,.04,.04,.44)
    for level in [.74,.88,1]:row('teak',x+s*1.02,y-1,z+level,.05,.53,.076)
 row('Riviera',length/2,-2.15,17.43,length+1,4.8,.45)
 row('Riviera',length/2,-.18,18.55,length,.36,.33)
 for i in range(count+1):row('Riviera',i*dx,-.18,18,.28,.36,1.12)
 for i in range(0):
  cyl('silver',at(i*dx,-2.4,17.65),.044,2.37)
  cyl('cream',at(i*dx,-2.4,19.94),1.52,.38,32,.12)

save('Terrasse')
pt,t=pathG(1452,1509,1,16)
r=np.stack([pt(o,h) for o,h in [(-.04,-.01),(.48,.002),(.58,.01),(.61,.025),(.616,.288),(.59,.296),(.59,.345),(.61,.36),(.85,.36),(.86,.321),(1.56,.322),(2,.326)]],axis=1)
skin([['AsphaltG','AsphaltG','Suite','Riviera','Suite','Chalk','Chalk','Suite','Chalk','earth','earth']]*len(t),r)

for i in range(0,len(t)-1):
 u=r[i];v=r[i+1]
 for q in [.102,.196]:bar('concrete',u[3]+up*q,v[3]+up*q,.006)
 if i%10==0:bar('concrete',u[3],u[4],.008)
 if i%4==0:
  for k in [9,10]:
   p=u[k]+(u[k+1]-u[k])*rand.uniform(.25,.78)
   succulent(p,rand.random()*6,rand.uniform(.14,.43))
 if i in [167,323,466,539,596,828,880]:date(u[10]-.05*up,rand.uniform(.43,.96),rand.uniform(.27,.43))

save('PlantedEdge')
