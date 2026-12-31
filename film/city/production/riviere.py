# SPDX-License-Identifier: MIT
from geo import *
# Extend GLO-30 to the Cap Martin and the Ligurian coastal skyline.
xx,yy=np.meshgrid(np.arange(1200,23001,66),np.arange(-2400,18101,65))
q=np.c_[xx.ravel(),yy.ravel()]
z=elev(q).reshape(xx.shape)
a1=np.c_[q,np.clip(z.ravel()-1.2,-1.2,2100)];nx=xx.shape[1]
for i in np.where((z[:-1,:-1]>1)|(z[1:,1:]>1))[0][:0]:pass
for i,j in zip(*np.where((z[:-1,:-1]>1)|(z[1:,1:]>1))):
 k=i*nx+j;x,y,z1=a1[k];b=a1[[k,k+1,k+nx+1,k+nx]]
 if x<2580 and y<2660:continue
 m='StoneD' if np.ptp(b[:,2])>45 else ('PineD' if z1>50 else 'HazeD')
 face(m,*b)
face('merD',[-30000,-30000,-.38],[35000,-30000,-.38],[35000,23000,-.38],[-30000,23000,-.38])
for i in range(3):
 v,fac,mat=pickle.load(open(geom/f'HDistrict{i}.pkl','rb'))
 for t,m in zip(fac,mat):
  p=v[list(t)];x,y,h=p[0]
  if 454<x<777 and 555<y<894:continue
  if 418<x<721 and 540<y<985 and h<4:continue
  if x>381 and y>=555 and y<950 and 23<math.degrees(math.atan2(y-573,x-362))<45 and np.max(p[:,2])<33:continue
  if x>330 and 510<y<990 or np.linalg.norm(p[0,:2]-[380,585])<540:face(m,*p)
save('Menton')
extra=json.load(open(geom/'extra.json'));extra.update(PineD='435c60',StoneD='72786d',HazeD='758381',merD='305c73');(geom/'extra.json').write_text(json.dumps(extra))
