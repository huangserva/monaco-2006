# SPDX-License-Identifier: MIT
from commonG import *
from placenames import sign
s=open('icons.py').read();exec(s[s.index('def facade'):s.index('facade((226')])
for i in range(ix(1770),ix(2020)):
 at,row=frame(P[i],atan2(*T[i][::-1]))
 for j in range(10):
  z=.08+j*.495
  face('glaze' if j!=1 else 'ochre',road(i,-6.23,z),road(i+1,-6.23,z),road(i+1,-6.23,z+.481),road(i,-6.23,z+.481))
 row('iron',0,-6.208,2.53,.015,.011,5.04)
for i in range(ix(1770),ix(2020),2):
 at,row=frame(P[i],atan2(*T[i][::-1]))
 for z in [.18,.51]:
  row('Inox',0,-5.068,z,1.012,.128,.29)
  for k in (-1,1):row('silver',0,-4.99,z+.091*k,1.014,.055,.043)
 if i%6==0:row('iron',0,-5.19,.47,.104,.19,.94)
save('WallFast')

for j in range(6):
 i=ix(1342+j*6)
 p=P[i];d=L[i]
 if j%2==0:
  facade(p[:2]+(j-2)*9*d-11*d,p[:2]+(j-2)*9*d+11*d,27,6+j,3.08,3.3,'paris')
save('VistaFast')
