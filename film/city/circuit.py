# SPDX-License-Identifier: MIT
from geo import *
for i in range(len(a)):
 j=(i+1)%len(a);s=a[i];w=W[i];w2=W[j]
 close=any(abs(s-r)<61 for r,t in shots)
 def strip(m,x,y,z=.0,h=None):
  h=z if h==None else h
  face(m,road(i,x,z),road(j,x,z),road(j,y,h),road(i,y,h))
 strip('grit',-w-.4,w+.4)
 if i%4==0 and close:
  for k in range(4):
   side=rand.choice([1,-1]);x=side*rand.uniform(w-1.7,w-.35)
   p=road(i,x,.006)+np.r_[T[i],0]*rand.random()*.42
   u=vec(rand.random()*6.28)*rand.uniform(.006,.035)
   face('tire',p-u,p+u,p+vec(rand.random()*6.28)*.018)
 if 1135.8<s<1138.3:
  for x in np.arange(-4.8,4.5,.98):strip('worn',x,x+.48,.0023)
 if close and i%33<9:strip('asphalt',-1.4+sin(s/4)*.02,-1.32,.001)
 for sign in [-1,1]:
  x=sign*w
  strip('worn',x-sign*.43,x-sign*.32,.004)
  curb=next((k for l,r,k in [(390,453,-1),(869,1035,1),(1091,1135,-1),(1305,1370,-1),(1441,1520,1),(1550,1660,-1),(2290,2380,1),(2580,2640,1),(2755,2771,1),(2779,2791,-1),(2874,2960,-1),(3110,3165,-1),(3190,3270,-1)] if l<s<r),0)
  if curb==sign:
   strip('worn' if int(s/1.35)%2 else ('blue' if 2780<s<2810 else 'red'),x-sign*(0.85 if 1442<s<1510 else 1.13),x-sign*.09,.004,.117 if 1442<s<1510 else .07)
  if i%2==0 and not (sign==1 and 1440<s<1510):
   b=(i+2)%len(a)
   def rail(k,h,e=0):return road(k,sign*(W[k]+e),h)
   if close:
    for layer in [0,.335]:
     pr=[(.09,.0),(.14,-.078),(.2,-.078),(.255,0),(.31,-.078),(.37,-.078),(.425,0)]
     for (lo,d),(hi,f) in zip(pr,pr[1:]):face('zinc',rail(i,lo+layer,d),rail(b,lo+layer,d),rail(b,hi+layer,f),rail(i,hi+layer,f))
    if i%8==0:
     bar('iron',rail(i,.02,-.09),rail(i,.77,-.09),.022,.026)
     for z in [.17,.34,.51,.68]:cyl('zinc',rail(i,z,-.102),.022,.04,6)
   else:face('zinc',rail(i,.08),rail(b,.08),rail(b,.77),rail(i,.77))
   if i%4==0:bar('iron',rail(i,-.1,.11),rail(i,.81,.11),.12,.13)
   if not 1730<s<2098 and i%8==0:
    b=(i+8)%len(a)
    if close and not (1430<s<1530 or 2720<s<2800 or 1105<s<1160 or 2090<s<2150):
     bar('iron',rail(i,.1,.24),rail(i,3.02,.24),.055)
     bar('iron',rail(i,3,.24),rail(b,3,.24),.044)
     bar('iron',rail(i,3,.24),rail(i,3.4,-.14),.05)
     for z in np.arange(.86,3,.135):
      face('iron',rail(i,z,.235),rail(b,z,.235),rail(b,z+.006,.235),rail(i,z+.006,.235))
     for f in np.arange(0,1,.036):
      p=rail(i,.76,.24)*(1-f)+rail(b,.76,.24)*f
      u=np.r_[T[i],0]*.006;face('iron',p,p+u,p+u+2.24*up,p+2.24*up)
   if sign==curb and not 1110<s<1168 and i%4==0 and close and abs(s-1480)>47:
    p=rail(i,.48,.68);box('red' if i%8 else 'worn',p,(2,.69,.93),atan2(*T[i][::-1]))
 if i%2==0 and 15<s<306 and i%16==0:
  x=(-1 if i%32 else 1)*2.3
  strip('worn',x-1.18,x+1.18,.004)
  for d in [-1,1]:bar('worn',road(i,x+d*1.16,.005),road(i-4,x+d*1.16,.005),.09,.007)
 if 2738<s<2769:strip('worn' if i%4<2 else 'red',-w-2.4,-w-.4,.002)
 if i in [2050,3600,4900]:save('CTrack'+str(i))
i=ix(219)
for v in [-6,6]:bar('iron',road(i,v),road(i,v,6),.25)
bar('iron',road(i,-6,5.8),road(i,6,5.8),.5,.85)
for v in range(-2,3):
 box('dark',road(i,v,5),(.82,.25,1.45))
 for z in [4.6,5,5.4]:box('signal',road(i,v,z),(.28,.31,.28))
for i in range(ix(219),ix(219)+2):
 for x in np.arange(-5,5,.5):face('worn' if (int(2*x)+i)%2 else 'dark',road(i,x,.006),road(i+1,x,.006),road(i+1,x+.5,.006),road(i,x+.5,.006))
save('CTrackEnd')

