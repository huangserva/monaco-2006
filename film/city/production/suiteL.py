# SPDX-License-Identifier: MIT
from commonG import *

v,f,m=loadmesh('RivageH')
ang=atan2(44,37)
a0=(v-np.r_[391,554,20.35])@np.stack([vec(ang),vec(ang+pi/2),up],axis=1)
keep=[];drop=[]
for t,k in zip(f,m):
 if k in ('Smoke','silver'):
  c=a0[list(t)];x,y,z=c.mean(0)
  if 0<x<58 and -4.3<y<-1.2 and (abs(c[0,2]-17.08)<.017 or abs(c[0,2]-14.78)<.017):
   drop.append(k);continue
 keep.append((t,k))
print(Counter(drop))
pickle.dump((v,*zip(*keep)),open(geom/'RivageL.pkl','wb'),protocol=5)
