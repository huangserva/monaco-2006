# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
v,f,m=loadmesh('PromG')
# Street-level spectators consist of connected ten-sided bodies and arm segments. Fence is iron; public stairs and upper balcony remain.
c=np.array([v[list(t)].mean(0) for t in f]);d,idx=tree.query(c[:,:2]);sg=((c[:,:2]-P[idx,:2])*L[idx]).sum(1)
mask=(a[idx]>=1087.5)&(a[idx]<1111)&(sg>=W[idx]+.51)&(c[:,2]<48.5)&~np.isin(m,['iron','Chalk','Suite'])
from collections import Counter
print(Counter(np.array(m)[mask]),mask.sum())
for i,(k,t) in enumerate(zip(m,f)):
 if not mask[i]:face(k,*v[list(t)])
save('PromQuiet')
s=open('icons.py').read();exec(s[s.index('def facade'):s.index('facade((226')].replace("if style=='paris':\n  for j in range(count):","if False:\n  for j in range(count):") ,globals())
wing=open('facelift.py').read();exec(wing[wing.index('def wing'):wing.index("save('BalconSquare')")].replace('41.82,4,4','41.82,4,3.61') ,globals())
assert 'slate' not in M
o=np.r_[252.03,479.40,56.21];t=norm(np.r_[16.05,-12.12,0]);n=np.cross(up,t);w=math.hypot(16.05,12.12)
def corner(x,y,z):return o+t*x+n*y+up*z
for y in [-4.13,.61]:
 face('SlateH',corner(-.18,y,1.36),corner(w+.18,y,1.36),corner(w-1.47,-1.8,2.91),corner(1.47,-1.8,2.91))
 for j in np.arange(.05,1,.116):
  a1=corner(-.18+1.65*j,y+(-1.8-y)*j,1.361+j*1.55)
  bar('iron',a1,a1+t*(w+.36-3.3*j),.025)
for x,mx in [(-.18,1.47),(w+.18,w-1.47)]:face('SlateH',corner(x,-4.13,1.36),corner(x,.61,1.36),corner(mx,-1.8,2.91))
bar('iron',corner(1.47,-1.8,2.92),corner(w-1.47,-1.8,2.92),.075)
save('SlateWing')
