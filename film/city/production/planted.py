# SPDX-License-Identifier: MIT
from commonG import *
s=open('bedJ.py').read()
exec(s[s.index('pt,tt=pathG'):s.index("skin([['CinderH'")])
center=np.array([371.8,588.25,22.03])
exec(s[s.index('def spot'):s.index('def cobble')])
# Connect both retaining walls where the old fan left the return open.
for a,b in [(r[0],r[-1])]:
 face('SoilH',a[-1],center,b[-1])
 for j in range(9,11):face('SoilH',a[j],b[j],b[j+1],a[j+1])
 for i in (0,-1):
  for k in range(11):
   p=r[i,k];q=r[i,k+1]
   face('CinderH',p,q,q-up*6,p-up*6)
for start,end in [(1430,1452),(1509,1533)]:
 pp,t=pathG(start,end,1,12)
 skin('CinderH',np.stack([pp(-.04,-.01),pp(1.2,-.03)],axis=1))
 a,b=pp(1.2,-.03),pp(1.2,-8.2)
 skin('CimentD',np.stack([a,b],axis=1))
for i in range(ix(1420),ix(1541)):
 face('CinderH',road(i,-W[i]+.02,-.012),road(i+1,-W[i+1]+.02,-.012),road(i+1,-W[i+1]-9.,-.14),road(i,-W[i]-9,-.14))
save('SoilLink')
exec(s[s.index('uv=[]'):s.index('for i in range(524')].replace(',15)',',8)').replace('18,14,20','11,12,14'))
for i in range(5,910,4):
 for d in [.09,.43,.81,1.1,1.43,1.74,2.04,2.33,2.62,2.92]:
  if i>105 and i<770 and rand.random()<(.63 if d<1.85 else .36):continue
  if i>805 and d<1.5:continue
  p=spot(i+rand.randrange(3),d+rand.uniform(-.09,.12))
  plant(p-.016*up,rand.uniform(.14,.24)*(1.36 if d>1.9 else .88),rand.randrange(3))
np.save(geom/'RosetteLink.npy',np.asarray(uv,dtype='f')[np.asarray(I)].reshape(-1,2))
save('RosetteLink')
