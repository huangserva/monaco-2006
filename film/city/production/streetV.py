# SPDX-License-Identifier: MIT
from commonG import *
from placenames import sign
s=open('icons.py').read();exec(s[s.index('def facade'):s.index('facade((226')])
trees=[]
for side in (-1,1):
 for j,station in enumerate([1181,1197,1213,1229,1245,1261,1277,1293,1309]):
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
save('DescentV');json.dump(trees,open('descent.json','w'))
banners('PrintGV',[(1181,1299,k,.938,1.1) for k in (-1,1)])
for i in range(ix(1934),ix(2020)):
 at,row=frame(P[i],atan2(*T[i][::-1]))
 for j in range(10):
  z=.08+j*.495
  face('glaze' if j!=1 else 'ochre',road(i,-6.23,z),road(i+1,-6.23,z),road(i+1,-6.23,z+.481),road(i,-6.23,z+.481))
 row('iron',0,-6.208,2.53,.015,.011,5.04)
for i in range(ix(1940),ix(2096),2):
 at,row=frame(P[i],atan2(*T[i][::-1]))
 for z in [.18,.51]:
  row('Inox',0,-5.068,z,1.012,.128,.29)
  for k in (-1,1):row('silver',0,-4.99,z+.091*k,1.014,.055,.043)
 if i%6==0:row('iron',0,-5.19,.47,.104,.19,.94)
save('WallTV')
for i in range(ix(2097),ix(2198)):
 face('worn',road(i,-.052,.004),road(i+1,-.052,.004),road(i+1,.052,.004),road(i,.052,.004))
at,row=frame(P[ix(2097)],atan2(*T[ix(2097)][::-1]))
for z,height,deep,k in [(5.28,.72,.55,'CimentD'),(5.69,.16,.81,'Suite'),(5.83,.116,.65,'iron'),(5.93,.082,.6,'silver')]:
 row(k,.0,2.26,z,deep,17.23,height)
for j in range(18):
 row('iron',0,10.784,5.92+j*.0,.22,.21,.66);row('iron',-.15,-6+j,6.21,.05,.055,1.03)
for h in (5.96,6.32,6.7):row('iron',-.15,2.44,h,.077,17.12,.066)
row('CimentD',-.1,10.68,5.34,.68,.44,.92)
save('LintelV')
