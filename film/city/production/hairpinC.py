# SPDX-License-Identifier: MIT
from botanic import *
# Recessed service core entirely behind the four open loggias
b=Polygon(next(p for k,p,z,h in json.load(open(D/'buildings.json'))[0] if k==2093796))
prism(b.buffer(-3.95),1,38.35,'wallB','plaster')
for start,end,count in [((369,556),(391,554),5),((391,554),(428,598),13)]:
 q=np.subtract(end,start);theta=atan2(q[1],q[0]);length=np.linalg.norm(q);dx=length/count
 at,row=frame(np.r_[start,20.35],theta)
 row('glaze',length/2,-5.36,7.15,length,4.,20.6)
 row('mirror',length/2,-1.3,2.34,length,.23,4.63)
 row('cement',length/2,-1.2,-3.38,length,5.,6.6)
 for k in range(count*3+1):row('iron',k*dx/3,-1.1,2.23,.08,.18,4.54)
 # glass porte cochère with open lattice beams
 row('pane',length*.5,1.4,4.32,length,5.5,.13)
 for k in range(count+1):
  x=k*dx
  row('plaster',x,3.67,2.15,.18,.18,4.25)
  for z in [3.78,4.25]:row('silver',x,1.55,z,.065,5.27,.065)
  for j in range(8):bar('pearls',at(x,j*.64-1,3.8+.43*(j%2)),at(x,(j+1)*.64-1,4.23-.43*(j%2)),.065)
 for k in range(2*count):bar('plaster',at(k*dx/2,4.1,3.72),at((k+1)*dx/2,4.1,4.28),.05)
 row('plaster',length*.5,4.12,3.7,length,.09,.11)
 for j in range(4):
  z=4.62+j*3.19;y=-j*.166
  row('plaster',length*.5,y-1.62,z,length+.23,3.92,.25)
  row('cream',length*.5,y+.29,z+.026,length+.23,.16,.3)
  for k in range(count+1):
   x=k*dx
   row('plaster',x,y-1.82,z+1.58,.23,3.94,3.22)
   if k==count:continue
   x+=.5*dx
   row(rand.choice(['mirror','pitch','glass','mirror']),x,y-2.81,z+1.61,dx-.21,.16,2.97)
   for s in [-1,1]:row(rand.choice(['paving','shade','wallB']),x+s*1.47,y-2.7,z+1.61,.65,.05,2.75)
   for s in [-1,0,1]:row('silver',x+s,y-2.62,z+1.55,.053,.08,2.98)
   for h in [.27,1.14]:row('gun',x,y+.16,z+h,dx,.052,.05)
   for s in np.arange(-dx*.48,dx*.5,.16):row('iron',x+s,y+.16,z+.71,.019,.019,.86)
   cyl('teak',at(x,y-1,z+.82),.43,.063,16);cyl('gun',at(x,y-1,z+.15),.05,.7,8)
   for s in [-1,1]:
    row('teak',x+.8*s,y-1,z+.56,.53,.51,.08)
    for u in [-.22,.22]:
     row('wood',x+s*1.02,y-1+u,z+.57,.04,.04,.96)
     row('wood',x+s*.59,y-1+u,z+.34,.04,.04,.44)
    for level in [.74,.88,1]:row('teak',x+s*1.02,y-1,z+level,.05,.53,.076)
 row('plaster',length/2,-2.15,17.43,length+1,4.8,.45)
 row('plaster',length/2,-.18,18.55,length,.36,.33)
 for i in range(count+1):row('plaster',i*dx,-.18,18,.28,.36,1.12)
 for i in range(1,count,3):
  cyl('silver',at(i*dx,-2.4,17.65),.044,2.37)
  cyl('cream',at(i*dx,-2.4,19.94),1.71,.42,12,.12)
 if count>5:
  row('plaster',length-3.,.38,10.84,6.1,.38,13.68)
  sign(at(length-3.,.63,15.86),-vec(theta),'MONACO',5.7,1.48,'plaster','gun')
  sign(at(length-3.,.7,13.82),-vec(theta),'MONTE CARLO',5.66,.87,'plaster','bronze')
  row('plaster',length*.43,5.8,3.,2.2,.65,6.4)
  sign(at(length*.43,6.18,4.86),-vec(theta),'MONACO',1.31,1.68,'plaster','iron')
# pavement to hotel follows route grade, open to sea 
for i in range(ix(1438),ix(1525)):
 def pt(k,d,delta=.0):
  p=road(k,-d);p[2]=Z[k]-.12+(20.2-Z[k])*max(0,min(1,(d-5)/10))+delta;return p
 for u,v,m,h in [(4.62,6.1,'concrete',0),(6.1,6.55,'tile',0),(6.55,17,'paving',0),(17,26,'cement',-.03)]:
  face(m,pt(i,u,h),pt(i+1,u,h),pt(i+1,v,h),pt(i,v,h))
 if 1452<a[i]<1497:
  p=road(i,-W[i]-.49)
  for j in range(5):cyl('graphite' if (i+j)%6 else 'tire',p+j*.224*up,.31,.213,14)
  if i%14==0:
   sign(road(i,-W[i]-.24,.97),-np.r_[T[i],0],'MONACO',3.8,.5,'gun','foam')
c=np.array([371.8,588.25,22.12])
for z,r,h,m in [(-2.5,5.71,2.36,'auburn'),(-.18,3.69,.7,'creamstone'),(.5,3.76,.128,'plaster'),(.62,3.47,.04,'forest')]:cyl(m,c+z*up,r,h,72)
for i in range(15):garden(c+vec(i*tau/15)*2.68+up*.67,.73,.34,173)
date(c+.62*up,2.52,.64,True)
for i in range(4):date(c+.65*up+1.14*vec(i*pi/2),.52,.42,True)
for x,y in [(385,564),(400,596)]:date((x,y,20.3),4.15,.7)

for i in range(ix(1458),ix(1495)):
 p=road(i,-W[i]-1.3,.14)
 cyl('pine',p,.62,.91,8)
 garden(p+up*.76,.55,.42,65)
for i in range(6):
 p=np.array([407.,580.+i*2.32,20.1])
 cyl('silver',p,.047,6.8,9)
 for j in range(6):
  def flap(x,y):return p+up*(6.6-y-.06*x)+vec(1.73)*x+X*.115*sin(5*x+y)
  for h,m in [(0,'red'),(.46,'worn')]:face(m,flap(j*.24,h),flap(j*.24+.24,h),flap(j*.24+.24,h+.46),flap(j*.24,h+.46))
for j in range(36):
 p=np.array([389.75+j*.47,557+j*.56,24.47])
 bush(p,.59,1.15)
 cyl('forest',p-.36*up,.38,.88,8)
for j in range(5):
 p=np.array([391.,595.3+j*2.35,20.1])
 cyl('silver',p,.046,6.61,10)
 for i0 in range(7):
  for k in range(2):
   def flap(x,y):return p+Y*x+X*.127*sin(x*6+y)+up*(6.57-.13*x-y)
   face(['red','cream'][k],flap(i0*.22,k*.44),flap((i0+1)*.22,k*.44),flap((i0+1)*.22,(k+1)*.44),flap(i0*.22,(k+1)*.44))
for j in range(37):
 ang=j*tau/37
 box('paving',c+vec(ang)*3.72+up*.19,(.12,.596,.626),ang)
for i in range(ix(1469),ix(1489),8):
 j=i+8;p=road(i,-W[i]+.08,.62);q=road(j,-W[j]+.08,.62)
 sign((p+q)*.5,norm(p-q),'MONACO' if i%16==2 else 'MONTE CARLO',math.dist(p,q),.846,'red','cream')
save('Fair')
