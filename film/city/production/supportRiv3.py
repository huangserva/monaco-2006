# SPDX-License-Identifier: MIT
from geo import *
import shutil,sys
from pathlib import Path
k=sys.argv[1]
name='Belvedere'+k
rand.seed(4483)
trees=[]
def treeadd(x,y,z,h):trees.append([rand.randint(1,4),x,y,z,rand.randint(0,359),h])
def stone(base,angle,width,depth,low,high,arches=0):
 at,row=frame([base[0],base[1],0],angle)
 row('grout',width*.5,depth/2,(low+high)/2,width,depth,high-low)
 row('StoneD',width*.5,depth/2-.23,high-.24,width+.34,depth+.76,.48)
 row('paving',width*.5,-.20,high-.59,width+.02,.64,.21)
 bottom=max(8.,low)
 for z in np.arange(bottom,high-.5,.62):
  x=0
  while x<width-.05:
   w=min(width-x,rand.uniform(.95,2.15));h=min(.60,high-.48-z)
   if h>.075:row(rand.choice(['rock','StoneD','StoneD','shade','grout','StoneD']),x+w*.5,-.083,z+h*.5,w-.028,rand.uniform(.2,.30),h-.03)
   x+=w
 if arches:
  w=width/arches
  for i in range(arches):
   x=w*(i+.5);r=w*.36;z=high-r-1.9
   row('rock',i*w+.18,-.25,(high+7)/2,.62,.53,high-7.5)
   row('graphite',x,-.34,(z+6)/2,2*r,.12,z-6)
   row('iron',x,-.45,(z+7)/2,2*r-.74,.19,z-7)
   for s in (-1,1):
    row('paving',x+s*(r+.17),-.31,(z+6)/2,.34,.64,z-6)
    row('shade',x+s*(r+.17),-.38,z,.58,.75,.33)
   for u in np.linspace(0,pi,15)[:-1]:
    t=u+pi/14
    def pt(b,rd,y):return at(x+rd*cos(b),y,z+rd*sin(b))
    face('graphite',at(x,-.405,z),pt(u,r+.03,-.405),pt(t,r+.03,-.405))
    face(rand.choice(['paving','shade','plaster']),pt(u,r,-.54),pt(t,r,-.54),pt(t,r+.36,-.54),pt(u,r+.36,-.54))
  for i in range(1,arches):
   row('rock',i*w,-.27,high-1.16,.73,.74,1.22)
# Stepped embankment from quayside to the upper street
stone((-157,207.8),.042,60.,8.5,1.,12.20,10)
stone((-137,220),.091,45.,14.,2.5,16.6,7)
stone((-137.10,219.9),pi/2+.091,14.5,1.15,2.5,16.64,3)
for x,y,z in [(-140,218,11.94),(-141,214,11.93),(-138,215,11.93),(-139,211,11.93),(-136,215,11.93),(-142,216,11.93)]:
 treeadd(x,y,z,.68+abs(x%1.4)*.14)
stone((-126,231),.024,31.,12.8,5,19.4)
stone((-120,247),.071,32.,14.,7.,23.45)
stone((-108.4,267.3),.082,24.,11.5,10.,26.56)
stone((-115,283.1),.013,24.5,19.,13.,38.8)
stone((-113.2,295.5),.018,24.,10.,21.,48.36)
# return wall and arcade carry the cream apartment corners under all projecting balconies
stone((-97.7,229.42),.168,51.,20.,2.,20.31,9)
stone((-97.7,229.42),pi/2,19.9,1.,3.,20.31,4)
stone((-101,222.2),.154,47.,8.8,1.,10.37)
def rowtrees(x,y,n,spacing,z,size,drift=0):
 for j in range(n):
  treeadd(x+j*spacing+rand.uniform(-.61,.61),y+rand.uniform(-.75,.75)+drift*j,z-.23,rand.uniform(.79,1.19)*size)
rowtrees(-139,211.85,12,3.55,12.20,1.23,.14)
rowtrees(-151,209.73,18,3.03,12.20,.58,.12)
rowtrees(-134,222.44,11,3.39,16.6,.94,.32)
rowtrees(-124,232.9,7,3.65,19.4,.91,.08)
rowtrees(-118.1,249.4,7,3.8,23.45,.88,.25)
rowtrees(-110,263.33,4,3.61,24.62,1.18,.45)
rowtrees(-110.7,285.7,5,3.65,38.8,1.05)
rowtrees(-111.7,296.8,5,3.63,48.36,.81)
rowtrees(-99.5,224.2,11,3.62,10.37,1.17,.55)
rowtrees(-98.7,226.75,12,3.26,10.37,.62,.48)
rowtrees(-96.3,230.5,9,4.66,20.31,.43,.76)
for i in range(27):
 x=rand.uniform(-135.,-100.);y=rand.uniform(234.,266.)
 z=np.interp(y,[234,242,251,260,266],[15.,19.,20.,21.,23.3])
 treeadd(x,y,float(z)-.85,rand.uniform(.72,1.11))
for j in range(9):
 x=-148+j*1.36
 treeadd(x,208.74+.06*j,11.70,.32+.075*(j%3))
 treeadd(x-.52,209.76+.06*j,11.67,.23+.035*((j+2)%4))
for h in range(3):
 p=np.array([-214.9065,-13.810,5.20]);d=norm(np.array([.740,-3.943,0]))
 a=p+4*h*d;b=a+4*d
 bar('iron',a,b,.044)
 for dz in np.arange(.12,2.24,.12):bar('iron',a-up*dz,b-up*dz,.0055)
 for dx in np.arange(.12,4.,.12):bar('iron',a+d*dx,a+d*dx-up*2.24,.0055)
 bar('iron',b,b-up*2.25,.066)
with open(geom/(name+'.pkl'),'wb') as f:pickle.dump((np.asarray(V,np.float32),I,M),f,protocol=5)
print(name,len(V),len(trees),flush=True)
Path(name+'.json').write_text(json.dumps(trees))
