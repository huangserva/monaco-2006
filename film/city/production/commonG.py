# SPDX-License-Identifier: MIT
from geo import *
from PIL import Image
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter
import shutil
def loadmesh(n):return pickle.load(open(geom/(n+'.pkl'),'rb'))
def scene(t,*meshes):
 return list(meshes)
def rmesh(tag):
 src='RoadEF2'+tag;name='RoadEG'+tag
 v,f,m=loadmesh(src)
 centers=np.array([v[list(t)].mean(0) for t in f])
 j=tree.query(centers[:,:2])[1]
 side=((centers[:,:2]-P[j,:2])*L[j]).sum(1)
 surf=np.array(m);keep=np.ones(len(f),bool)
 if tag=='H':
  keep&=~((a[j]>1440)&(a[j]<1521)&(side>2.7)&np.isin(surf,['CurbRed','worn']))
 if tag=='C':
  keep&=~((a[j]>1080)&(a[j]<1270)&(side< -1)&(surf=='iron')&((centers[:,2]-Z[j])>.807))
 if tag=='P':
  keep&=~((a[j]>2777)&(a[j]<2793)&(side< -3)&np.isin(surf,['blue','worn','red']))
 if tag=='T' and False:
  keep&=~((a[j]>2040)&(a[j]<2140)&(surf=='worn')&(abs(side)>3.0))
 target='TarmacEG'+tag
 out=[(t,target if k=='TarmacEF2'+tag else k) for t,k,b in zip(f,m,keep) if b]
 np.save(geom/(name+'.npy'),np.load(geom/(src+'.npy'))[np.repeat(keep,list(map(len,f)))])
 pickle.dump((v,*zip(*out)),open(geom/(name+'.pkl'),'wb'))
 print('road',tag,sum(~keep))
def colormats(**kw):
 p=geom/'extra.json';q=json.load(open(p));q.update(kw);json.dump(q,open(p,'w'))
def paint():
 rng=np.random.default_rng(55);N=1024
 a=np.asarray(Image.open(geom/'SuiteBase.png').resize((N,N)),dtype='f')
 grain=a.mean(2);grain=(grain-grain.mean())*.66+rng.normal(0,5,(N,N))
 y,x=np.ogrid[:N,:N];mask=np.zeros((N,N),'f')
 for _ in range(175):
  u=rng.integers(N);v=rng.integers(N);r=rng.uniform(-.56,.56);b=rng.uniform(1.2,9)
  l=rng.uniform(26,171);x0=(x-u+N//2)%N-N//2;y0=(y-v+N//2)%N-N//2
  d=y0-r*x0+.00055*x0**2
  mask+=rng.uniform(.13,.54)*np.exp(-(d/b)**2-(x0/l)**4)*(.84+.16*np.sin(d*2.55))
 p=geom/'pbr.json';opts=json.load(open(p))
 for name,base in [('OxideG',[175,36,32]),('ChalkG',[202,199,184])]:
  texture=np.array(base)*(1-np.minimum(.58,mask[:,:,None]))+grain[:,:,None]
  Image.fromarray(np.clip(texture,3,252).astype('uint8')).save(geom/(name+'Base.png'))
  for s in ['Norm','Mask']:shutil.copyfile(geom/('Suite'+s+'.png'),geom/(name+s+'.png'))
  opts[name]=0
 json.dump(opts,open(p,'w'))
def pathG(start,end,side,res=16):
 x=np.arange(int(2*start)-2,int(2*end)+3)
 t=np.linspace(start,end,int((end-start)*res)+1)
 def point(dist,z):
  y=CubicSpline(x/2,np.array([road(i,side*(W[i]+dist),z) for i in x]))(t)
  return y
 return point,t
def skin(m,pts):
 n,d=pts.shape[:2];offset=len(V)
 V.extend(pts.reshape(-1,3))
 for j in range(n-1):
  for i in range(d-1):
   k=offset+d*j+i;I.append((k,k+d,k+d+1,k+1));M.append(m[j][i] if not isinstance(m,str) else m)
def kerb(start,end,side,w=.81,h=.107):
 pt,t=pathG(start,end,side,24)
 p=np.stack([pt(x,z) for x,z in [(-w,-.021),(-w,.0025),(-w+.019,.007),(-w*.55,.41*h),(-.078,h-.006),(-.037,h),(-.009,h-.009),(0,h-.031),(0,-.048)]],axis=1)
 s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,4],axis=0),axis=1))]
 skin([['OxideG' if int(q/.925)%2 else 'ChalkG']*8 for q in s],p)
 for r in (p[0],p[-1]):face('ChalkG',*r)
def banners(name,arcs):
 uv=[]
 for start,end,side,h,w in arcs:
  pt,t=pathG(start,end,side,4)
  b=pt(-.154,h-w/2);z=pt(-.154,h+w/2)
  if side<0:b=b[::-1];z=z[::-1]
  s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(b,axis=0),axis=1))]
  ends=np.searchsorted(s,np.linspace(0,s[-1],1+round(s[-1]/(8*w))))
  for n,(a0,b0) in enumerate(zip(ends,ends[1:])):
   color='panel'
   for j in range(a0,b0):
    v,u=(s[j:j+2]-s[a0])/(s[b0]-s[a0])*.996+.002
    face(color,b[j],b[j+1],z[j+1],z[j])
    uv.extend([(v,.003),(u,.003),(u,.997),(v,.997)])
 np.save(geom/(name+'.npy'),uv);save(name)

if __name__=='__main__':
 kerb(1441,1520,1);save('LipG');banners('PrintGH',[(1453,1506,-1,.576,.734)])
