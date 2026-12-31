# SPDX-License-Identifier: MIT
from commonG import *
s=open('bedJ.py').read()
exec(s[s.index('pt,tt=pathG'):s.index("skin([['CinderH'")])
center=np.array([371.8,588.25,22.03])
exec(s[s.index('def spot'):s.index('def cobble')]);exec(s[s.index('uv=[]'):s.index('for i in range(524')].replace(',15)',',11)'))
for i in range(420,807,5):
 for d in ([.2,.57,.93,1.37] if i<524 or i>774 else [])+[1.84,2.25,2.74,3.21,3.64]:
  if rand.random()<(.56 if d>3 else .23):continue
  p=spot(i+rand.randrange(4),d+rand.uniform(-.16,.145))
  plant(p-.021*up,rand.uniform(.092,.213)*(1.19 if d>1.9 else .83),rand.randrange(3))
np.save(geom/'RosetteV.npy',np.asarray(uv,dtype='f')[np.asarray(I)].reshape(-1,2))
save('RosetteV')
s=open('commonG.py').read()
exec(s[s.index('def kerb'):s.index('def banners')].replace(' s=np.r_', ''' h0=np.clip((end-t)/2,0,1)*np.clip((t-start)/1.5,0,1)
 h0=h0*h0*(3-2*h0)
 p[:,:,2]=2.2+(p[:,:,2]-2.2)*h0[:,None]-.003*(1-h0[:,None])
 s=np.r_'''))
kerb(2779,2805,-1,1.038,.081);save('VirageLipV')
exec(open('portFinal.py').read().split('def seats')[0].replace(' if rand.random()<.12:return','').replace("  form('Denim',","  bar('Denim',p+x*.083*a+up*.49*t,p+x*.114*a+up*.056,.122);box('gun',p+x*.114*a+up*.052+.044*y,(.13,.23,.089),r)\n  form('Denim',"))
def canopy(p,w):
 for d in [-1,1]:
  for h in [-1,1]:
   q=p+d*X*w+h*Y*w;bar('metal',q,q+2.55*up,.049)
 for i in range(4):
  q=p+vec(i*pi/2+pi/4)*w*1.414;z=p+vec((i+1)*pi/2+pi/4)*w*1.414
  bar('cream',q+2.47*up,z+2.47*up,.065,.25)
  face('foam',q+up*2.59,z+up*2.59,p+up*(2.59+.47*w))
for x,y in [(-238,10),(-236,5),(-235,0),(-233,-5),(-210,23),(-204,29),(-202,23),(-213,13),(-211,7),(-210,1),(-208,-8)]:
 p=np.r_[x,y,2.18];canopy(p,2.18)
 for j in range(6):
  q=p+rand.uniform(-1.6,1.6)*X+rand.uniform(-1.5,1.5)*Y
  box(rand.choice(['GunBlue','slate','iron','GPRed']),q+up*.385,(.96,.65,.76))
  for z in [.085,.59,.741]:box('metal',q+z*up,(.99,.68,.032))
  for a in [-1,1]:box('metal',q+.43*a*X+up*.38,(.034,.672,.74))
for x,y in [(-218,35),(-214,40),(-210,36),(-207,33),(-211,44),(-225,42)]:
 for j in range(6):figure(np.r_[x+rand.uniform(-1.51,1.51),y+rand.uniform(-1,1),2.20],-.52)
save('HarbourPropsV')
