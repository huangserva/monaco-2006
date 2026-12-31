# SPDX-License-Identifier: MIT
from detail import *

# Replace the concrete-looking skin over the existing barrier supports
pt,t=pathG(2757,2808,1,10)
for tier in (0,.335):
 prof=[(.087,-.012),(.131,-.089),(.146,-.102),(.161,-.105),(.192,-.105),(.207,-.102),(.25,-.03),(.262,-.03),(.302,-.102),(.321,-.105),(.36,-.105),(.375,-.097),(.431,-.014)]
 p=np.stack([pt(o,h+tier) for h,o in prof],axis=1)
 skin([['Inox','Inox','silver','Inox','metal','Inox','iron','Inox','silver','Inox','metal','Inox']]*len(t),p)
 for j in range(5,len(t)-1,27):
  for ix0 in range(12):
   u,v=p[j,ix0],p[j,ix0+1];bar('iron',u,v,.011)
  for offset in [-1,1]:
   for ix0 in (3,9):
    c=p[j+offset,ix0];d=np.r_[L[round(t[j]*2)],0]
    e=np.cross(up,d);o=c-d*.016
    for k in range(10):
     def point(j,t):return c-d*t+(.024-.25*t)*(up*sin(j*.2*pi)+e*cos(j*.2*pi))
     face('silver',point(k,0),point(k+1,0),point(k+1,.018),point(k,.018))
    face('metal',*[point(k,.018) for k in range(10)])
save('GalvaG')

kerb(2779,2805,-1,1.038,.081);save('VirageLipV')
for sign in [1,-1]:
 for i in range(ix(1080),ix(1152),8):
  p=road(i,sign*(W[i]-.096))
  d=np.r_[T[i],0];n=np.r_[L[i]*-sign,0]
  for layer in [.0,.335]:
   for h in [.17,.34]:
    for dl in [-.047,.047]:
     q=p+up*(layer+h)+dl*d
     for j in range(10):
      def cap(t,q=q,d=d):return q+.020*(d*cos(t)+up*sin(t))
      a0=j*tau/10
      face('silver',cap(a0),cap(a0+tau/10),q+n*.012)
    if rand.random()<.65:
     q=p+n*(-.017)+up*(layer+h+.016)
     for j in range(6):
      q1=q+d*rand.uniform(.093,.272)+up*rand.uniform(-.002,.002)
      face('silver',q,q1,q1+.0025*up,q+.002*up)
      q=q1

save('Fasteners')
