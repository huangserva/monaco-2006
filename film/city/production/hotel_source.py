# SPDX-License-Identifier: MIT
from botanic import *
v,f,m=pickle.load(open(geom/'FairE.pkl','rb'))
for t,mat in zip(f,m):
 x,y,z=v[t[0]]
 if mat in ('pine','palm','leaf','forest') and 23.915<z<25.78 and 389<x<407 and abs(y-557-(x-389.75)*1.192)<1.46:continue
 if 406.72<x<407.25 and 579<y<595 and mat in ['red','silver','worn']:continue
 face(mat,*v[list(t)])
exec('def vine('+open('fairD.py').read().split('def vine(')[1].split('src=open')[0])
a1=vec(.872);a2=vec(.872+pi/2)
o=np.array([389.75,557.,24.69])
bar('Evergreen',o,o+a1*26.46,.86,.85)
for i in range(510):
 p=o+a1*rand.uniform(0,26.4)+a2*rand.uniform(.33,.56)+up*rand.uniform(-.16,.52)
 vine(p,rand.uniform(.65,1.54))
 for j in range(12):
  b=p+up*rand.uniform(-.14,.11)+vec(j*2.39)*rand.uniform(0,.16)
  face(rand.choice(['forest','Evergreen','Moss','Fern','pine']),b,b+.05*X+.07*Y,b+.06*up+.14*Y+.04*X,b+.081*up+.05*Y)
for x,y,h in [(367,560,3.63),(365.7,562,2.28),(363.9,563,3.18),(392.5,596.6,4.32),(390.3,596.,3.29)]:
 date([x,y,20.14],h,.625)
for i in range(65):
 p=np.array([388.3,595.5,20.2])+X*(i*.14)
 bar('iron',p,p+1.32*up,.033)
 for z in [.24,1.3]:bar('silver',p+z*up,p+.14*X+z*up,.046)
# Flagstone joints and continuous low parapet on sea side
for i in range(ix(1486),ix(1510)):
 j=i+1
 def wall(k):return road(k,-W[k]-5.6,0)*[1,1,0]+up*20.23
 bar('Riviera',wall(i)+up*.34,wall(j)+up*.34,.38,.8)
 bar('silver',wall(i)+up*.82,wall(j)+up*.82,.39,.067)
for i in range(ix(1457),ix(1494),2):
 q=road(i,-W[i]-.52,.76);q1=road(i+2,-W[i+2]-.52,.76)
 for h in [.15,.37]:bar('gun',q+h*up,q1+h*up,.036,.027)
save('FairF')
