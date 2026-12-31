# SPDX-License-Identifier: MIT
from commonG import *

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
kerb(2779,2803,-1,1.038,.081);save('VirageLipG')
