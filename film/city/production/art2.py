# SPDX-License-Identifier: MIT
from commonG import *
from placenames import sign
from scipy.spatial import cKDTree
at,row=frame((156.85,482.55,43.52),-.628)
for x in (3.75,29.92,48.58):
 for r,w,y in [(1.42,.34,1.14),(1.62,.075,1.19),(1.73,.071,1.15),(1.45,.07,1.24)]:
  arch('Suite',at,x,y,18.58,r,w,1.303,N=96)
  for t0,t1 in zip(np.linspace(0,pi,97),np.linspace(0,pi,97)[1:]):
   for a in (r,r+w):
    face('Suite',*[at(x+cos(t)*a,d,18.58+sin(t)*a*1.303) for t,d in [(t0,y),(t1,y),(t1,.75),(t0,.75)]])
sign(at(40.97,5.54,4.84),-vec(-.628),'MONACO',7.04,.69,'canopy','gold')
save('ArcParis2')
v,f,m=loadmesh('PalaceGA')
for face0,mt in zip(f,m):
 p=v[list(face0)]
 if mt=='gold' and len(face0)==3 and p[:,0].mean()>189:continue
 face(mt,*p)
save('Palace2')
from geo import *
def figure(p,r):
 if rand.random()<.12:return
 r+=rand.uniform(-.62,.62);t=rand.uniform(.84,1.04)
 x=vec(r);y=vec(r-1.57)
 p=p+rand.uniform(-.04,.04)*x+y*rand.uniform(-.09,.17)
 jersey=rand.choice(['GunBlue','iron','cream','GPGreen','GPRed','plaster','shade','gun','JerseySky','Denim','JerseyC','GPRed','foam','slate','iron','Denim','GunBlue'])
 skin=rand.choice(['earth','wall','teak','warm','warm'])
 hair=rand.choice(['gun','earth','teak','dark','wood'])
 form(jersey,p,t,[(.637,.149,.123),(.86,.157,.133),(1.145,.17,.128),(1.293,.211,.135),(1.329,.21,.121),(1.379,.10,.097),(1.39,.053,.049)],r)
 hd=p+y*rand.uniform(0,.086)
 form(skin,hd,t,[(1.35,.062,.059),(1.423,.061,.061),(1.473,.076,.091),(1.57,.094,.115),(1.638,.076,.083),(1.66,.022,.023)],r)
 form(hair,hd-.042*y,t,[(1.483,.081,.072),(1.603,.1,.098),(1.66,.083,.072),(1.677,.03,.032)],r)
 if rand.random()<.44:
  cap=rand.choice(['GPRed','dark','cream','blue','gun'])
  form(cap,hd,t,[(1.578,.105,.117),(1.658,.099,.115),(1.689,.057,.08),(1.695,.032,.032)],r)
  box(cap,hd+1.586*t*up+y*.13,(.174,.146,.014),r)
 for a in [-1,1]:
  u=p+x*.177*a+up*1.28*t;v=p+x*.216*a+up*rand.uniform(.94,1.08)*t+y*rand.uniform(.0,.19)
  bar(jersey,u,u*.31+.69*v,.112)
  bar(skin,u*.31+.69*v,v,.084)
  bar(skin,v,v+y*.236+up*rand.uniform(-.045,.29)-x*.058*a,.073)
  form('Denim',p+x*.083*a,t,[(.45,.069,.085),(.71,.093,.124),(.77,.082,.105)],r)
src=open('crowdE.py').read()
def form(m,p,t,rr,r):
 v=vec(r);w=vec(r+pi/2)
 rings=[]
 for z,a,b in rr:rings.append([p+up*z*t+v*a*cos(i*tau/10)+w*b*sin(i*tau/10) for i in range(10)])
 for a,b in zip(rings,rings[1:]):
  for i in range(10):face(m,a[i-1],a[i],b[i],b[i-1])


sign([-249.178,150.61,8.643],vec(-.3202),'MONACO',15.04,1.23,'GunBlue','foam')
for x,y in [(-255,111),(-253.3,111.1),(-252.6,110),(-243.7,105),(-242,104),(-234,105),(-234,96),(-233,94),(-245.2,103),(-250,111)]:
 p=np.array([x,y,2.01]);figure(p,.7)
 for i in [-1,1]:bar('Denim',p+X*.078*i,p+X*.078*i+up*.59,.113)
for x,y in [(-252,111),(-246,103),(-235,96)]:
 for j in [0,1]:
  box('gun',[x+.93*j,y,2.39],(.79,.58,.76));box('silver',[x+.93*j,y,2.67],(.805,.588,.048))
 cyl('iron',[x-1,y,2.01],.16,.72)
save('QuayProps2')
v,f,m=loadmesh('QuaiJ')
fans=[];flags=[]
for t,k in zip(f,m):
 p=v[list(t)];x,y,z=p.mean(0)
 if k=='blue' and x< -262.6 and 118<y<132 and z<5.3: continue
 if len(t)==3 and k in ('red','foam','blue'):flags.append((k,p));continue
 if k in ['earth','warm','wall','wood','teak','GPRed','JerseyC','JerseySky','Denim','GPGreen','GunBlue','shade','dark'] or k in ('gun','slate','iron','cream','plaster','foam') and np.ptp(p,axis=0).max()<.35:
  fans.append((k,p));continue
 face(k,*p)
save('Tribune2')
for k,p in fans:face(k,*p)
save('Supporters2')
for k,p in flags:face(k,*p)
save('Fanion2')
v,f,m=loadmesh('MarinaJ');fleet=[];rocks=[]
for t,k in zip(f,m):
 p=v[list(t)];x,y,z=p.mean(0)
 if k in ('StoneD','CalcH','RockH','rock','GraniteH') and y>241:rocks.append((k,p));continue
 if y>33 and y<133 and x>-225 and x< -142 and k not in ('marina','paving','concrete','pool','PineH','rock','StoneD') and z>-.6:fleet.append((k,p));continue
 face(k,*p)
save('Harbour2')
for k,p in fleet:face(k,*p)
save('Boats2')
for k,p in rocks:face(k,*p)
save('Cliff2')
