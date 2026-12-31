# SPDX-License-Identifier: MIT
from geo import *
v,f,m=pickle.load(open(geom/'TrackSteel.pkl','rb'))
k=2050
for t,s in zip(f,m):
 if s=='Tarmac':
  k+=1
  if 1420<a[k]<1540:
   def pt(i,b):return road(i,(W[i]+.4)*(b/14-1))
   for b in range(28):
    face(s,pt(k,b),pt(k+1,b),pt(k+1,b+1),pt(k,b+1))
   continue
 face(s,*v[list(t)])
np.save(geom/'TrackSlope.npy',tree.query(np.array([V[t[0]][:2] for t in I]))[1])
save('TrackSlope')
# close nearby terrace, replace the artificial reclamation with the open bay
for name in ['HTerraB','Menton']:
 v,f,m=pickle.load(open(geom/(name+'.pkl'),'rb'))
 for t,s in zip(f,m):
  p=v[list(t)];x,y,z=p[0]
  if s in ['merD','marina']:face(s,*p);continue
  if name=='Menton' and s not in ('StoneD','HazeD','PineD'):
   if x>402 and y>557:continue
   if x<372 and y<566:continue
  if name=='HTerraB' and x>415 and y>395 and x<2510 and y<1500:continue
  face(s,*p)
# small hotel-side return, no floating pillars
for i in range(15):
 p=np.array([368,556,20.31])+np.r_[-i*.84,1.1,0]
 bar('Riviera',p,p-up*20.5,.86,3.42)
 for z in [0,.13,.44]:bar('silver',p+z*up,p-.85*X+z*up,.041)
save('Roquebrune')
