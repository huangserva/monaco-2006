# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
s=open('bedJ.py').read()
exec(s[s.index('uv=[]'):s.index('for i in range(524')].replace(',15)',',8)').replace('18,14,20','11,12,14'))
v,t,m=loadmesh('SoilLink')
a,b,c=v[list(t[0])]
for i in np.arange(.02,.54,.027):
 for j in np.arange(.01,.945-i,.044):
  p=a*(1-i-j)+b*j+c*i
  plant(p-.024*up,rand.uniform(.214,.315),rand.randrange(3))
for i in np.arange(.01,.64,.03):
 for j in [.1,.39,.72,.97]:
  l,h,k,g=v[list(t[1])]
  p=(l*(1-i)+h*i)*(1-j)+(g*(1-i)+k*i)*j
  plant(p-.018*up,rand.uniform(.211,.29),rand.randrange(3))
np.save(geom/'RosetteVista.npy',np.asarray(uv,dtype='f')[np.asarray(I)].reshape(-1,2))
save('RosetteVista')
v,t,m=loadmesh('MuretGarden')
for f,k in zip(t,m):
 face('GravelH' if k in ('StoneD','CalcH','GraniteH','RockH','earth','GravelH') and np.mean(v[list(f),0])<345 else k,*v[list(f)])
save('JardinEte')
exec(open('bankGarden.py').read().split('at,row=')[1].split('def stone')[0].replace('frame([362.', 'at,row=frame([362.'))
trees=json.load(open('orangerie.json'))[1:]
for x,y,k in [(-28,1.6,1.03),(-29,4,1.24),(-29.5,6,1.02),(-29.5,9,1.32),(-30,12,1.42),(-26.3,4.9,.88),(-23.58,3.5,.88)]:
 trees.append([rand.randint(1,4),*(bank(x,y)-up*.77),rand.randrange(360),k])
for j in range(76):
 x=rand.uniform(-28.7,-12.4);y=rand.uniform(.4,8.9)
 trees.append([rand.randint(1,4),*(bank(x,y)-up*.74),rand.randrange(360),rand.uniform(.162,.32)])
json.dump(trees,open('genets.json','w'))
