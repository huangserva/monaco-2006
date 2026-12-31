# SPDX-License-Identifier: MIT
from commonG import *

v,f,m=loadmesh('GrandGA')
start=m.index('AsphaltG')
for i,(k,t) in enumerate(zip(m,f)):
 if i>=start and k in ('Succulent','Agave','Moss','pine'):continue
 if k=='RoomGShade' and np.ptp(v[list(t),2])<.12 and np.ptp(v[list(t),:2])>.21:continue
 face(k,*v[list(t)])
# Tapered fleshy aloe / stonecrop clusters between the rim and soil.
b,t0=pathG(1452,1509,1,16)
def rosette(p,scale,seed):
 for q in range(18):
  j=(q+.5)/18;d=vec(seed+q*2.39996);l=np.cross(up,d)
  w=(1-.72*j)*scale;h=scale*(.46+.68*j)
  ring=[]
  for t in np.linspace(0,1,10):
   spine=p+d*w*t**1.27+up*h*(1.41*t-(1.03-.71*j)*t*t)+l*(.092*t*t*scale)
   rad=scale*(.021+.115*sin(t*pi)**.73)*(1-.77*t**3)
   ring.append([spine+rad*(cos(a)*l+sin(a)*.39*up) for a in np.linspace(0,tau,7)])
  skin(rand.choice(['Agave','Succulent','Fern','Moss','Evergreen']),np.array(ring))
for k in [1.14,1.53,1.87]:
 for i,x in enumerate(b(k,.313)):
  if i%5!=0 or not 422<i<871:continue
  rosette(x+vec(i)*.063,rand.uniform(.174,.315),rand.random()*6)
save('HotelGG')
v,f,m=loadmesh('LipG');pickle.dump((v,f,m),open(geom/'LipGG.pkl','wb'))
