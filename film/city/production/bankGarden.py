# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
# A continuous sloped limestone garden. Use a single surface material with stone relief instead of dissimilar checker tiles.
v,f,m=loadmesh('Marches')
for j,(k,t) in enumerate(zip(m,f)):
 p=v[list(t)]
 if k in ('earth','GravelH','PineD','StoneD') and len(t)==4 and .22<np.ptp(p[:,0])<1.0 and .22<np.ptp(p[:,1])<1.0 and np.ptp(p[:,2])>.062:
  k='GravelH'
 face(k,*p)
at,row=frame([362.,571.35,21.79],-.36)
def top(x,y):return 1.38-.115*x+.54*y+.19*sin(x*.87+.41*y)+.26*sin(y*1.21+x*.36)
def bank(x,y):return at(x,-y,top(x,y))
def stone(x,y,r):
 p=bank(x,y)-up*.079
 a0=rand.uniform(0,6.28);v0=vec(a0);w=vec(a0+pi/2)
 r0=rand.uniform(.63,1.2)
 vs=[r*(cos(a)*v0+r0*sin(a)*w)*rand.uniform(.76,1.1) for a in np.arange(10)*pi*.2]
 vs=np.array(vs+[vs[0]])
 vs[:,2]+=.54*np.dot(vs,-vec(-.36+pi/2))-.11*np.dot(vs,vec(-.36))
 t=[p+scale*vs+up*r*h+v0*r*.1*h for scale,h in [(1,-.4),(.91,.33),(.61,.59),(.18,.75),(.002,.775)]]
 skin(rand.choice(['StoneD','CalcH','GraniteH','RockH','GravelH']),np.array(t))
for j in range(590):
 x=rand.uniform(-27.7,4.8);y=rand.uniform(.5,10.7)
 if abs(x+8.5)<2:continue
 stone(x,y,rand.uniform(.17,.68))
save('MuretGarden')
r=json.load(open('villas.json'))
for j in range(88):
 x=rand.uniform(-27.5,4.6);y=rand.uniform(1.9,9.4)
 if abs(x+8.5)<2.9:continue
 r.append([0,*bank(x,y),rand.randint(0,360),rand.uniform(.5,.84)])
json.dump(r,open('gardenStone.json','w'))
