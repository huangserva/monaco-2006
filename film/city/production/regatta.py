# SPDX-License-Identifier: MIT
from commonG import *
at,row=frame([-261.61368,8.0204,2.08],pi+.097)
for j in range(4):
 h=.06+j*3.49
 row('Chalk',2.775,.1,h,5.7,.55,.23)
 row('Smoke',2.775,.13,h+1.79,5.2,.19,2.92)
 for x in [.18,1.43,2.77,4.1,5.35]:row('Suite',x,.24,h+1.81,.14,.24,3.42)
 for z in [.34,.75,1.18]:row('silver',2.775,.52,h+z,5.74,.092,.06)
 row('Suite',2.775,.35,h+.14,5.8,.84,.22)
for id in (2757,2864):
 i=ix(id);v=np.r_[L[i],0]
 from placenames import sign
 sign(P[i]+up*6.43+np.r_[T[i],0]*.51,v,'MONACO',14.92,1.22,'GunBlue','foam')
save('GalleryPac')
s=open('quayLink.py').read();exec(s[s.index('def tent'):].replace('range(10):truck','range(0):truck').replace('ServiceLink','ServicePac'))
