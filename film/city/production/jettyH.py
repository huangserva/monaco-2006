# SPDX-License-Identifier: MIT
from commonG import *

from scipy.interpolate import LinearNDInterpolator
from pathlib import Path
colormats(PineH='394839',RockH='706a5e',CalcH='857f70',SedumH='48583a',GraniteH='68655d')
# Recut the side stands at their original module boundaries, keeping all the distant seats.
src=open('portD.py').read().split("save('BassinD')")[0].replace("bank(2653,2743,1,17,5,True)","i0=len(I);bank(2653,2743,1,17,5,True);i1=len(I)")
exec(src,globals(),globals())
bv,bf,bm=loadmesh('BassinD')
assert M==bm and np.max(abs(np.array(V)-bv))<.0001
V.clear();M.clear();I.clear()
v,f,m=loadmesh('HerculeG')
a0=m.index('pool')-bm.index('pool')
assert m[a0:a0+len(bm)]==['Riviera' if k=='plaster' else k for k in bm]
for i,(t,k) in enumerate(zip(f,m)):
 if a0+i0<=i<a0+i1 or k in ['leaf','palm','pine']:continue
 p=v[list(t)]
 if k=='PineD':k='PineH'
 if k=='rock' and p[0,1]>210:k='CalcH' if i%8==0 else 'RockH'
 face(k,*p)
v,f,m=loadmesh('SierraD');vs=np.unique(v[(v[:,0]>-389)&(v[:,0]<-163)&(v[:,1]>211)&(v[:,1]<410)&(v[:,2]>4)],axis=0)
zz=LinearNDInterpolator(vs[:,:2],vs[:,2]);trees=json.load(open('inputs/quay_trees.json'));rr=rand.Random(379)
for cx,cy in [(-310,267),(-305,287),(-316,305),(-322,329),(-283,312),(-290,284),(-233,313)]:
 for i in range(70):
  x=cx+rr.uniform(-15,15);y=cy+rr.uniform(-10,10);z=float(zz(x,y))
  if not np.isfinite(z):continue
  p=np.array([x,y,z-.73]);s=rr.uniform(.92,2.16)
  if i%7==0:
   trees['P'].append([rr.randint(1,4),x,y,z-.44,rr.randrange(359),rr.uniform(.42,.88)])
  else:
   a=rr.uniform(0,6.28)
   r=np.array([vec(a+j*tau/9)*rr.uniform(.61,1.34)*s for j in range(9)])
   r=np.r_[r,r[:1]]
   w=rr.choice(['Gravel','CalcH','GraniteH','RockH','StoneD'])
   skin(w,np.array([p+r-up,p+.82*r+up*s*.57+vec(a)*.35,p+.42*r+up*s*.97+vec(a)*.79]))
   face(w,*(p+.42*r[:-1]+up*s*.97+vec(a)*.79))
json.dump(trees,open('trees.json','w'));save('MarinaH')
st=open('portFinal.py').read()
exec(st.split('origin=(-237.55')[0].replace('s<2750','s<2653'),globals(),globals())
# Modest open seating at the bend in the quay, with no foreground occupants.
pos=(-245.65,126.6);ang=-.304
stand(pos,ang,17.6,10,False);seats(pos,ang,17.6,10)
at,row=frame([*pos,2.05],ang)
for x in np.arange(-8.8,8.9,1.6):row('iron',x,-.5,1.12,.051,.051,1.19)
for h in [1.18,1.72]:row('silver',0,-.5,h,17.6,.05,.06)
for j in [-1,1]:row('ShadeF',4.4*j,-.556,.76,8.798,.055,1.05)
angle=.29
s='for j in range(2):\n x=-230.6'+st.split('for j in range(2):\n x=-230.6')[1].split('at,row=frame(np.r_[origin,2.05]')[0]
exec(s.replace('x=-230.6+3.88*j;y=47.7+1.173*j','x=-239.3+3.88*j;y=85.+1.173*j'),globals(),globals())
exec(open('scrimG.py').read().split('# masthead fittings')[1].split('\n',1)[1].split("save('VirageGA')")[0],globals(),globals())
save('QuaiH')
# Ridges run downslope on every pitched triangle. 16 x 12 barrel tiles per repeat.
N=1024;rng=np.random.default_rng(917);y,x=np.mgrid[0:N,0:N]/N
u=x*16;w=y*12;h=.032*np.abs(np.sin(pi*u))**.82+.019*(w%1)
h+=.004*gaussian_filter(rng.normal(size=h.shape),1.8,mode='wrap')
grad=lambda i:(np.roll(h,1,i)-np.roll(h,-1,i))*N/(2*4.32)
v0=np.stack([grad(1),grad(0),np.ones_like(x)],axis=2);v0=v0/np.linalg.norm(v0,axis=2,keepdims=True)
value=1+.19*(np.abs(np.sin(pi*u))-.7)-.22*np.exp(-((w%1)/.067)**2)+rng.normal(0,.071,(12,16))[w.astype(int),u.astype(int)]+rng.normal(0,.026,x.shape)
for name,arr in [('Base',np.array([154,101,78])*value[:,:,None]),('Mask',np.repeat((190*value[:,:,None]),3,axis=2)),('Norm',128+127*v0)]:
 Image.fromarray(arr.clip(0,255).astype('uint8')).save(geom/('TuileH'+name+'.png'))
pbr=json.load(open(geom/'pbr.json'));pbr['TuileH']=0;json.dump(pbr,open(geom/'pbr.json','w'))
v,f,m=loadmesh('BordureG');m=list(m)
for i,(t,k) in enumerate(zip(f,m)):
 if k in ('tile','terra') and len(t)==3:m[i]='TuileH'
 if k in ('leaf','palm','pine'):m[i]='SedumH'
pickle.dump((v,f,m),open(geom/'CornicheH.pkl','wb'),protocol=5)
