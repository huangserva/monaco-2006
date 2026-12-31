# SPDX-License-Identifier: MIT
from commonG import *
from scipy.ndimage import gaussian_filter1d
v,f,m=loadmesh('LouisPort')
for k,tri in zip(m,f):
 if k in ('lampW','lampA','worn'):continue
 p=v[list(tri)]
 if k=='graphite' and p[:,2].min()>11 and np.ptp(p[:,2])<.27:continue
 face(k,*p)
colormats(LumWarmG='ffe4b6',LumCoolG='d0e7ff')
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
