# SPDX-License-Identifier: MIT
from detail import *
for i in range(ix(1730),ix(2097)):
 s=a[i];r=atan2(*T[i][::-1]);at,row=frame(P[i],r)
 def strip(m,x,y,z,h=None,i=i):
  face(m,road(i,x,z),road(i+1,x,z),road(i+1,y,z if h==None else h),road(i,y,z if h==None else h))
 strip('CimentD',9.1,-6.25,5.09);strip('grout',-6.25,-6.25,-.1,5.09)
 strip('plaster',5.22,9.1,.085);strip('plaster',7.81,7.81,0,1.04)
 strip('zinc',7.78,7.85,1.06)
 if i%14==0:
  row('plaster',0,8.36,2.53,1.18,1.33,5.06)
  row('CimentD',0,8.42,4.81,1.68,1.43,.44)
  row('concrete',0,6.7,4.89,.51,4.9,.39)
  row('iron',0,7.8,1.33,.06,.06,.66)
  row('grout',0,.04,5.08,.025,12.4,.015)
 for side in [-1,1]:
  x=side*5.23
  strip('iron',x-.32,x+.32,4.92)
  strip('gun',x-.32,x-.32,4.91,5.085)
  if i%2==0:
   row('graphite',0,x,4.81,.74,.48,.225)
   row('lampA' if i%4==0 else 'lampW',0,x,4.69,.62,.37,.026)
 if s>2020:
  for j in range(10):
   z=.08+j*.495
   face('glaze' if j!=0 else 'ochre',road(i,-6.23,z),road(i+1,-6.23,z),road(i+1,-6.23,z+.48),road(i,-6.23,z+.48))
  row('grout',0,-6.216,2.53,.012,.01,5.04)
 strip('worn',-.052,.052,.004)
 if s>2095:strip('CimentD',-6,8.9,5.15)
# Real club uses multiple decks above the quay, rounded ends with recessed core
for k,v,z,h in json.load(open(D/'buildings.json'))[0]:
 if k==176722821:prism(Polygon(v),13.,31.,'cream','CimentD')
for i in range(ix(2097),ix(2198)):
 for sign in [-1,1]:
  for dist,h in [(6.3,1.22), (5.84,.74)]:
   if sign==1 and dist<6:continue
   face('CimentD',road(i,sign*dist,.0),road(i+1,sign*dist,.0),road(i+1,sign*dist,h),road(i,sign*dist,h))

for i in range(ix(2097),ix(2198)):
 at,row=frame(P[i],atan2(*T[i][::-1]))
 def plate(m,x,z,w,h,i=i):
  face(m,road(i,x,z),road(i+1,x,z),road(i+1,w,h),road(i,w,h))
 plate('CimentD',-7.8,0,-7.8,8.1)
 plate('Suite',-7.8,.13,-6.2,.13)
 for j in range(4):plate('Suite',-7.77,.04+2*j,-7.77,2+2*j)
 for z in [1.33,1.48,8.06,8.7,9.22]:plate('iron',-7.66,z,-7.66,z+.048)
 if i%7==0:
  row('grout',0,-7.745,4,.03,.02,8)
  row('Inox',0,-7.67,8.65,.095,.095,1.42)
  for j in range(4):
   for x in (-.23,.23):row('grout',x,-7.734,.26+2*j,.047,.036,.047)
 if i%28==0:
  cyl('Inox',at(0,-7.62,.05),.105,8,12)
  for z in [1,4,7]:row('iron',0,-7.6,z,.28,.27,.05)
  row('gun',.64,-7.667,2.64,.79,.24,.81)
  for j in range(8):row('silver',.64,-7.53,2.3+j*.095,.77,.118,.035)
 if i%15==0:
  row('iron',0,6.32,1.97,.06,.07,1.52)
 for z in [1.26,2.61]:plate('iron',6.32,z,6.32,z+.052)
for i in range(ix(2010),ix(2097)):
 at,row=frame(P[i],atan2(*T[i][::-1]))
 if i%14==0:
  row('iron',0,-2.95,5.067,.024,6.25,.021)
 if i%42==0 and abs(a[i]-2083)>10:
  row('GPRed',0,-6.,1.87,.75,.31,1.15)
  row('graphite',0,-5.83,1.91,.58,.052,.85)
  row('signal',0,-5.8,1.84,.19,.038,.5)
 for x in [-1.52,2.13]:
  face('grout',road(i,x,5.08),road(i+1,x,5.08),road(i+1,x+.02,5.08),road(i,x+.02,5.08))
 for z in [1.53,2.1]:bar('iron',road(i,7.8,z),road(i+1,7.8,z),.042)
 if i%2==0:row('iron',0,7.8,1.57,.052,.053,1.12)

save('LouisPort')
from scipy.ndimage import gaussian_filter1d
v,f,m=loadmesh('LouisPort')
for k,tri in zip(m,f):
 if k in ('lampW','lampA','worn'):continue
 p=v[list(tri)]
 if k=='graphite' and p[:,2].min()>11 and np.ptp(p[:,2])<.27:continue
 face(k,*p)

for j,i in enumerate(range(ix(1730),ix(2097),3)):
 at,row=frame(P[i],atan2(*T[i][::-1]))
 for x in [-5.23,5.23]:
  row('graphite',0,x,4.817,.74,.48,.196)
  row('LumCoolG' if j%2 else 'LumWarmG',0,x,4.70,.54,.328,.042)
for i in range(ix(2010),ix(2097)):
 def pt(i,u,h):return road(i,u,h)
 for u,v,h0,h1,k in [(9,10.88,5.066,5.066,'CimentD'),(10.88,10.88,5.066,5.61,'Suite'),(9.1,9.1,4.997,5.565,'Suite'),(9.1,10.88,5.,5.,'Suite')]:
  face(k,pt(i,u,h0),pt(i+1,u,h0),pt(i+1,v,h1),pt(i,v,h1))
# Smooth the paint only, keep same road mesh. Limit lateral drift outside the surveyed bend.
i0=ix(1730);i1=ix(2097);ids=np.arange(i0,i1+1);t=np.linspace(i0,i1,8*(i1-i0)+1)
q=P[ids].copy()
b=np.exp(-((ids/2-2076.7)/9)**4)
q[:,:2]+=(gaussian_filter1d(q[:,:2],sigma=7.7,axis=0)-q[:,:2])*b[:,None]
v=CubicSpline(ids,q)(t)
delta=np.gradient(v[:,:2],axis=0)
nn=np.c_[-delta[:,1],delta[:,0],t*0];nn/=np.linalg.norm(nn,axis=1)[:,None]
skin('worn',np.stack([v+up*.004+nn*d for d in (-.052,.052)],axis=1))
save('SortieG')
