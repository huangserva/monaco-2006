# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
s=open('facelift.py').read()
src=s[s.index('for k,v,z,h'):s.index("save('DeckLink')")]
exec(src.replace("if size<1.:continue","if size<1. or min(u[0],w[0])>273:continue").replace("   row('CimentD',x,.58,9.29,.8,1.21,7.39)","""   xy=at(x,.58,9.29)
   if np.linalg.norm(P[ix(1850):ix(2170),:2]-xy[:2],axis=1).min()>8.1:row('CimentD',x,.58,9.29,.8,1.21,7.39)"""))
save('LintelCove')
v,f,m=loadmesh('RoadEGT')
c=np.array([v[list(t)].mean(0) for t in f]);j=tree.query(c[:,:2])[1]
d=((c[:,:2]-P[j,:2])*L[j]).sum(1)
keep=~((d>1)&(np.asarray(m)=='iron')&(c[:,2]-P[j,2]>.86))
print('Upper guard deleted',sum(~keep))
out=[(t,k) for t,k,take in zip(f,m,keep) if take]
np.save(geom/'RoadECove.npy',np.load(geom/'RoadEGT.npy')[np.repeat(keep,list(map(len,f)))])
pickle.dump((v,*zip(*out)),open(geom/'RoadECove.pkl','wb'))
s=open('bedJ.py').read()
exec(''.join(open('bedJ.py').readlines()[39:53]).replace(',15)',',8)').replace('18,14,20','11,12,14'),globals())
for i in range(ix(1446),ix(1452)):
 for dd in np.arange(1.34,4.15,.3):
  for dj in [-.115,.127]:
   p=road(i,W[i]+dd+rand.uniform(-.087,.087),.015)+np.r_[T[i],0]*dj
   plant(p,rand.uniform(.24,.35),rand.randrange(3))
np.save(geom/'RosetteCove.npy',np.asarray(uv,dtype='f')[np.asarray(I)].reshape(-1,2))
save('RosetteCove')
