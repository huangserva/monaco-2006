# SPDX-License-Identifier: MIT
from commonG import *
v,f,m=loadmesh('SalleG1714')
at,row=frame((238,461,43.44),.913)
for k,t in zip(m,f):
 q=v[list(t)];p=q.mean(0)-at(0,0,0)
 x,y,z=p@vec(.913),p@vec(.913+pi/2),p[2]
 if k=='Chalk' and 1.2<y<1.69 and 15.12<z<16.4 and min(abs(abs(x)-6.28),abs(abs(x)-9.2))<.22:continue
 face(k,*q)
for s in (-1,1):
 for d in (-1,1):
  x=s*7.74+d*1.61
  row('Honey',x,1.173,15.63,.273,.248,2.31)
  row('Chalk',x,1.239,15.61,.145,.222,2.22)
  row('Chalk',x,1.196,16.78,.39,.356,.133)
  row('Chalk',x,1.165,14.42,.34,.269,.14)
 row('Chalk',s*2.34,1.006,15.102,.501,.691,.132)
save('SalleGG1714')
v,f,m=loadmesh('PalaceG');V.extend(v);I.extend(f);M.extend(m)
at,row=frame((156.85,482.55,43.52),-.628)
row('Suite',60.045,-.436,9.09,.53,1.22,17.59)
row('Suite',60.237,-.075,9.01,.235,.61,17.68)
row('Chalk',60.24,.096,9.01,.174,.33,17.59)
for z in [.24,6.1,10.23,13.96,17.79,18.15]:
 row('Suite',60.12,-.525,z+.17,.601,1.54,.331)
 row('Chalk',60.118,-.566,z+.298,.668,1.72,.126)
save('PalaceGA')
