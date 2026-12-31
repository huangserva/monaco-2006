# SPDX-License-Identifier: MIT
from commonG import *
from placenames import sign
s=open('icons.py').read();exec(s[s.index('def facade'):s.index('facade((226')])
trees=[]
for side in (-1,1):
 for j,station in enumerate([1324,1340,1356]):
  q=ix(station);t=T[q];d=-side*t
  c=road(q,side*(9.65+rand.uniform(-.4,.55)),-.89);r=atan2(d[1],d[0]);u,v=c[:2]-8.5*d,c[:2]+8.5*d
  n0=len(M);facade(u,v,c[2],rand.choice([4,5,5,6]),3.62,3.25,'paris')
  base=rand.choice(['wall','Suite','blush','Riviera','warm']);ribbon=rand.choice(['canopy','GunBlue','green','GPGreen'])
  for h in range(n0,len(M)):
   if M[h]=='wall':M[h]=base
   if M[h]=='cream':M[h]='Chalk'
   if M[h]=='glass':M[h]=rand.choice(['GlassC','Smoke','pane'])
  at,row=frame(c,r)
  row('Suite',0,-2.2,-2.7,17.6,4.5,5.8)
  row(ribbon,0,.81,3.23,16.7,1.56,.24)
  for k in range(10):
   row(ribbon,k*1.67-7.52,1.57,3.08,1.65,.08,.25)
   row('silver',k*1.67-7.52,1.39,2.85,1.61,.044,.066)
  for n0 in range(2):
   i=ix(station-6+n0*8.5);pt=road(i,side*6.91,-.13);trees.append([rand.choice([1,2,3]),*pt,rand.randrange(360),rand.uniform(.68,1.16)])
  i=ix(station);p=road(i,side*6.26);cyl('iron',p,.071,5.1,14,.045)
  for a in [-1,1]:
   p0=p+up*4.84+a*.35*np.r_[d,0];bar('iron',p+up*4.32,p0,.055);cyl('cream',p0,.16,.35,8,.23);cyl('iron',p0+up*.35,.27,.2,8,.012)
save('EndRoadN');json.dump(trees,open('endtrees.json','w'))
banners('PrintGN',[(1299,1355,k,.938,1.1) for k in (-1,1)])

for j,(x,y,k,theta) in enumerate([(287,706,6,.18),(309,699,8,.2),(333,706,5,.22),(353,705,7,.32)]):
 d=vec(theta)[:2];a=np.array([x,y]);facade(a+d*12,a-d*12,26,k,3.15,3.58,'paris')
save('RimN')
