# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
s=open('bedJ.py').read()
exec(s[s.index('uv=[]'):s.index('for i in range(524')].replace(',15)',',9)').replace('18,14,20','13,14,16'))
v,t,m=loadmesh('SoilLink')
for k in (1,2):
 a,b,c,d=v[list(t[k])]
 for u in np.arange(.014,.26,.022):
  for w in [.07,.34,.59,.87]:
   plant((1-u)*(a*(1-w)+d*w)+u*(b*(1-w)+c*w)-up*.022,rand.uniform(.202,.26),rand.randrange(3))
for i in range(8):
 w=i/7.
 plant(np.array([365.69+.475*w,591.876+.247*w,23.368-.134*w]),rand.uniform(.18,.24),rand.randrange(3))
np.save(geom/'RosetteShade.npy',np.asarray(uv,dtype='f')[np.asarray(I)].reshape(-1,2))
save('RosetteShade')
v,t,m=loadmesh('JardinEte')
at,row=frame([362.,571.35,21.79],-.36)
def top(x,y):return 1.38-.115*x+.54*y+.19*sin(x*.87+.41*y)+.26*sin(y*1.21+x*.36)
def bank(x,y):return at(x,-y,top(x,y))
# Retain stair rails. Replace the saw-toothed bank cap facing the road with a swept cornice.
for f,k in zip(t,m):
 p=v[list(f)];x,y,z=p.mean(0)-at(0,0,0);u=x*cos(-.36)+y*sin(-.36);w=x*sin(-.36)-y*cos(-.36)
 if k=='Chalk' and w<.54 and abs(z-top(u,0))<.28:continue
 if w>.01 and abs(u+8.5)>1.60 and k in ('StoneD','GravelH','RockH','CalcH','GraniteH','earth'):
  k='earth' if len(f)==4 and np.ptp(p[:,2])>.16 and np.ptp(p[:,0])>.31 else rand.choice(['SlateH','RockH']) if k=='StoneD' else 'rock'
 face(k,*p)
def cap(x):
 a=top(x-.24,0)
 return np.stack([at(x,y,a+h) for y,h in [(-.52,-.19),(.548,-.19),(.548,.129),(.482,.178),(-.52,.178)]])
for x in np.arange(-29.,6.24,.08):
 if -10<x<-7:continue
 for j,(a,b,c,d) in enumerate(zip(cap(x),cap(x)[1:],cap(x+.08),cap(x+.08)[1:])):
  face('Riviera' if j==1 else 'StoneD',a,b,d,c)
save('JardinOmbre')
# Fan the foliage down the side facing the hotel, where the stepped terrain used to end abruptly.
grove=json.load(open('genets.json'))
for x in np.arange(-28.25,5.7,.78):
 if abs(x+8.5)<2.06:continue
 for y in np.arange(.66,9.6,1.10):
  if rand.random()<.16:continue
  q=bank(x+rand.uniform(-.29,.29),y+rand.uniform(-.28,.28))
  k=rand.uniform(.125,.24);grove.append([rand.randint(1,4),*(q-up*(k*3.72)),rand.randrange(360),k])
for x in [5.16,5.78,6.03]:
 for y in np.arange(.4,18.9,.67):
  q=bank(x,y);k=rand.uniform(.275,.46)
  grove.append([rand.randint(1,4),*(q-up*(k*4.09)),rand.randrange(360),k])
json.dump(grove,open('ombrage.json','w'))
