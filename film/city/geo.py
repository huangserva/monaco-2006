# SPDX-License-Identifier: MIT
from track import *
from math import sin,cos,atan2,tau,pi
import random as rand, pickle, mapbox_earcut
rand.seed(81)
geom=D/'geo';geom.mkdir(exist_ok=True)
V=[];I=[];M=[]
pal=dict(wall='e5c9a4',blush='dba88d',lemon='ebd5a5',cream='f9e8cc',warm='cbab87',lime='e4e2d5',slate='505466',terra='b75f41',tile='d67e55',concrete='9b9691',road='55535a',asphalt='444345',tire='29292c',mark='ded9c9',kerb='c72124',blue='1164a0',metal='a3a9ae',iron='475058',glass='354d62',pane='668b9a',dark='18202b',gold='bf9144',palm='4c702a',leaf='819f39',pine='27442b',earth='867259',rock='998778',foam='f8f7ed',sea='166686',pool='24a7c2',wood='9c6541',lamp='ffd089',lamp2='fff4cf',light='fffaf0',shade='c6b7ae',green='115342',signal='e42918')
def face(m,*v):
 k=len(V);V.extend(v);I.append(tuple(range(k,k+len(v))));M.append(m)
def save(n):
 print(n,len(I),len(V),flush=True)
 with open(geom/(n+'.pkl'),'wb') as f:pickle.dump((np.asarray(V,np.float32),I,M),f,protocol=5)
 V.clear();I.clear();M.clear()
 (geom/'pal.json').write_text(json.dumps(pal))
up=np.array([0.,0.,1.]);X=np.array([1.,0.,0.]);Y=np.array([0.,1.,0.])
def vec(angle):return np.array([cos(angle),sin(angle),0.])
def box(m,p,s,r=0):
 p=np.asarray(p);x=vec(r)*s[0]*.5;y=vec(r+pi/2)*s[1]*.5;z=up*s[2]*.5
 solid(m,[p-x-y-z,p+x-y-z,p+x+y-z,p-x+y-z],2*z)
def solid(m,base,h,roof=None):
 k=len(V);n=len(base);V.extend(base);V.extend([b+h for b in base]);I.extend([tuple(reversed(range(k,k+n))),tuple(range(k+n,k+2*n))]);M.extend([m,roof or m])
 for i in range(n):
  b=k+(i+1)%n;I.append((k+i,b,b+n,k+n+i));M.append(m)
def bar(m,p,q,w,h=None):
 p=np.asarray(p);q=np.asarray(q);d=q-p
 x=np.array([-d[1],d[0],0])
 if np.linalg.norm(x)<1e-6:x=X
 x=norm(x);y=norm(np.cross(d,x))*(h or w)*.5;x=x*w*.5
 solid(m,[p-x-y,p+x-y,p+x+y,p-x+y],d)
def cyl(m,p,r,h,N=12,r2=None):
 p=np.asarray(p);ring=[vec(tau*j/N) for j in range(N)]
 if r2==None:solid(m,[p+r*x for x in ring],up*h);return
 for i,d in enumerate(ring):face(m,p+ring[i-1]*r,p+d*r,p+d*r2+up*h,p+ring[i-1]*r2+up*h)
 face(m,*[p+x*r2+up*h for x in ring])
def prism(p,z,h,m,roof):
 t=np.array(p.exterior.coords)[:-1];t=np.vstack([t]+[np.array(r.coords)[:-1] for r in p.interiors]) if p.interiors else t
 end=np.cumsum([len(r.coords)-1 for r in [p.exterior,*p.interiors]]).astype(np.uint32)
 for i in mapbox_earcut.triangulate_float64(t,end).reshape(-1,3):face(roof,*[np.r_[v,h] for v in t[i]])
 for r in [p.exterior,*p.interiors]:
  for v,w in zip(r.coords,r.coords[1:]):face(m,(*v,z),(*w,z),(*w,h),(*v,h))
def bush(p,r,ht=None):
 p=np.asarray(p);ht=ht or r
 for i in range(7):
  d=vec(i*tau/7);e=vec((i+1)*tau/7)
  face(rand.choice(['pine','palm','leaf']),p+.77*r*d,p+.83*r*e,p+ht*up*.72+e*.55*r,p+ht*up*.9+d*.52*r)
  face(rand.choice(['palm','leaf']),p+ht*up*.9+d*.56*r,p+ht*.83*up+e*.65*r,p+ht*up)
def palm(p,h):
 p=np.array(p);cyl('wood',p,.24,h,12,.14)
 for j in np.arange(0,h,.2):cyl('earth',p+j*up,.206,.06,9,.19)
 for i in range(27):
  d=vec(i*2.4);side=vec(i*2.4+pi/2);reach=rand.uniform(1.9,4.4);peak=rand.uniform(-1.95,2.6)
  def f(t):return p+up*(h+2.6*t*(1-t)+t*peak)+reach*t*d
  for k in range(15):
   a=f(k/15);b=f((k+1)/15);w=.5*sin((k+.7)*pi/15)**.6
   face('palm',a-side*.035,b-side*.035,b+side*.035,a+side*.035)
   for s in [-1,1]:
    v=w*(side*s+.61*d-.55*up)
    face(rand.choice(['pine','palm','palm','leaf']),a,b,b+.82*v,a+v)

pal.update(paving='b1a090',plaster='dfded6',pearls='faf7ef',marina='15486c',zinc='b3b5b7',worn='dddace',red='be2727',ochre='bb8d52',grit='5d5e62',cement='898887',patina='42615e',canopy='10363a',auburn='905843',goose='9ea497',gun='282e33',bronze='8d6633',mirror='274353',lagoon='117993',creamstone='e2c899',grout='817468',glaze='c6bcac',lampA='ffb954',lampW='fff1cb',graphite='403e3b',pitch='1a2130',silver='8d9296',teak='b78056',wallB='f4e5df',petal='c22e4d',forest='3b582c',grass='749040',straw='73703c')
def frame(p,theta):
 d=vec(theta);n=vec(theta+pi/2)
 def at(x=0,y=0,z=0):return np.asarray(p)+d*x+n*y+up*z
 def row(m,x,y,z,w,b,h):box(m,at(x,y,z),(w,b,h),theta)
 return at,row
def arch(m,at,x,y,z,r,w,ratio=1,t1=0,t2=pi,N=18):
 for a1,a2 in zip(np.linspace(t1,t2,N+1),np.linspace(t1,t2,N+1)[1:]):
  def pt(a,k):return at(x+cos(a)*k,y,z+ratio*sin(a)*k)
  face(m,pt(a1,r),pt(a2,r),pt(a2,r+w),pt(a1,r+w))
