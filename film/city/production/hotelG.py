# SPDX-License-Identifier: MIT
from commonG import *
from botanic import *
import sys
name='GrandGA'
colormats(RoomGHaze='565d60',RoomGSea='6d8084',RoomGA='618196',RoomGB='515e68',RoomGC='8296a1',RoomGNew='e9bd81',RoomGShade='cfb694',RoomGSheer='e0d5bd',AsphaltG='575551')
src=open('fairD.py').read()
from succG import succulent,vine
src=open("hairpinC.py").read().replace("plaster","Riviera").replace("mirror','pitch','glass','mirror","GlassC','ShadeC','mirror','Smoke").replace("paving','shade','wallB","Drape','Sash','Veil").replace("prism(b.buffer(-3.95),1,38.35,'wallB','Riviera')","pass").replace("cement","Suite")
src=src.split('# pavement')[0].split(' if count>5:')[0]
src=src.replace("row(rand.choice(['GlassC','ShadeC','mirror','Smoke']),x,y-2.81,z+1.61,dx-.21,.16,2.97)",'''color=rand.choice(['RoomGB','RoomGHaze','RoomGSea','RoomGB','RoomGHaze'])
   row(color,x,y-2.81,z+1.61,dx-.21,.16,2.97)
   row('Smoke',x,y-2.711,z+.54,dx-.21,.03,.78)
   if rand.random()<.19:
    row('RoomGNew',x+rand.uniform(-.7,.7),y-2.672,z+2.46,.63,.043,.068)
    row('RoomGShade',x+.27,y-2.684,z+2.588,.67,.02,.107)''').replace("for s in [-1,1]:row(rand.choice(['Drape','Sash','Veil']),x+s*1.47,y-2.7,z+1.61,.65,.05,2.75)",'''for s in [-1,1]:
    nfold=rand.choice([4,5,7,9,10,13,18])
    for fold in range(nfold):row(rand.choice(['RoomGShade','RoomGSheer','Drape']),x+s*(dx/2-.16-.086*fold),y-2.685+.028*(fold%2),z+1.61,.09,.046,2.77)''')
src=src.replace("  cyl('cream',at(i*dx,-2.4,19.94),1.71,.42,12,.12)","  cyl('cream',at(i*dx,-2.4,19.94),1.52,.38,32,.12)")
src=src.replace("for i in range(1,count,3):","for i in range(0):")
exec(compile(src,"terrace","exec"),globals());print("rebuilt",len(I))
v,f,m=loadmesh('HotelBlockF')
start=next(i for i,k in enumerate(m) if k=='concrete')
for j,(t,k) in enumerate(zip(f,m)):
 if j<start or k in ('ApronF','GPRed','GPGreen') or k.startswith(('Banner','panel')):continue
 p=v[list(t)];c=p.mean(0)
 if np.linalg.norm(c[:2]-[371.8,588.25])<9.9 and k not in ('worn','tile','concrete'):continue
 if k=='silver' and np.ptp(p,axis=0).max()<.03:continue
 if k in ('Riviera','paving') and len(t)==4 and np.ptp(p[:,2])>1.35 and np.linalg.norm(c[:2]-[371.8,588.25])<13:continue
 face(k,*p)
pt,t=pathG(1452,1509,1,16)
r=np.stack([pt(o,h) for o,h in [(-.04,-.01),(.48,.002),(.58,.01),(.61,.025),(.616,.288),(.59,.296),(.59,.345),(.61,.36),(.85,.36),(.86,.321),(1.56,.322),(2,.326)]],axis=1)
skin([['AsphaltG','AsphaltG','Suite','Riviera','Suite','Chalk','Chalk','Suite','Chalk','earth','earth']]*len(t),r)
exec(open('fairD.py').read().split('def succulent(')[0].split("scan('Riviera'")[0] if False else 'pass')
for i in range(0,len(t)-1):
 u=r[i];v=r[i+1]
 for q in [.102,.196]:bar('concrete',u[3]+up*q,v[3]+up*q,.006)
 if i%10==0:bar('concrete',u[3],u[4],.008)
 if i%4==0:
  for k in [9,10]:
   p=u[k]+(u[k+1]-u[k])*rand.uniform(.25,.78)
   succulent(p,rand.random()*6,rand.uniform(.14,.43))
 if i in [167,323,466,539,596,828,880]:date(u[10]-.05*up,rand.uniform(.43,.96),rand.uniform(.27,.43))
save(name)
