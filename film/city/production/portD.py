# SPDX-License-Identifier: MIT
from geo import *
for k in [31900562,572935474,572935475]:
 b=Polygon(ways[k][1]).buffer(0);prism(b,-.2,1.38,'iron','teak')
 for a0 in np.arange(1,b.length,6.55):
  p=np.r_[b.exterior.interpolate(a0).coords[0],1.32];cyl('gun',p,.127,.3,7)
# Port apron with a stone vertical edge
prism(Polygon([(-310,-94),(-190,-94),(-203,-16),(-207,31),(-227,42),(-233,121),(-218,166),(-156,178),(-90,190),(-50,197),(-21,216),(-29,236),(-315,224)]),-.4,2.01,'concrete','paving')
p=Polygon(ways[167625723][1]);center=np.array(p.centroid.coords[0]);at,row=frame(np.r_[center,2.04],.19)
row('foam',0,0,.19,25.6,54,.38);row('pool',0,0,.4,19.72,49.3,.06)
for j in range(9):row('foam',-9.6+j*2.4,0,.472,.094,49.2,.084)
for j in [-1,1]:
 for i in range(8):row('cream',-8.4+i*2.4,j*24.9,.68,.59,.57,.61)
for x,y in [(0,21.6),(6.35,-19)]:
 for dx in [-1.5,1.5]:row('plaster',x+dx,y,4.8,.38,.61,9.7)
 for j in [3,6.3,9.5]:
  row('foam',x,y-1.,j,4.7,4.2,.28)
  for s in [-1,1]:row('iron',x+s*2.,y-1.,j+.64,.054,4.1,.09)
 for i in range(36):row('iron',x,y+1.2,.25*i,1.1,.051,.035)
for j in range(55):
 t=j*.15
 def path(a):return at(-5+5.45*cos(a),16+5.45*sin(a),8.7-.74*a)
 bar('blue',path(t),path(t+.15),1.53,.49)
 if j%7==0:bar('plaster',path(t),path(t)-up*(8.61-.74*t),.23)
# Modular stands with trusses and covered timing gallery
def stand(origin,theta,length,num=12,covered=True):
 at,row=frame(np.r_[origin,2.05],theta)
 for i in range(num):
  z=.59+i*.421;y=i*.83
  row('plaster',0,y,z,length,.91,.165)
  row('iron',0,y-.44,z-.18,length,.09,.43)
  for j in np.arange(-length/2+.34,length/2,.672):
   if abs(j%9.2)<1.38:continue
   row('blue',j,y,z+.21,.55,.51,.165);row('blue',j,y+.231,z+.434,.55,.09,.46)
  if i%4==3:
   row('gun',0,y+.31,z+.866,length,.054,.052)
   for j in np.arange(-length/2,length/2,2.41):row('gun',j,y+.31,z+.42,.046,.041,.86)
 h=num*.421+.5
 for x in np.linspace(-length/2,length/2,round(length/3)):
  for j in range(0,num,4):
   row('iron',x,j*.83,.25+j*.21,.114,.115,.51+j*.421)
   bar('iron',at(x,j*.83,j*.421+.48),at(x,(j+4)*.83,.08),.09)
  row('gun',x,num*.83,h*.5,.128,.128,h)
 if not covered:return
 row('plaster',0,num*.83+1.35,h,length,4.23,.28)
 row('glass',0,num*.83+1.53,h+1.31,length,3.6,2.61)
 row('foam',0,num*.83+1.07,h+2.74,length+1.,5.3,.31)
 for x in np.arange(-length/2,length/2,.94):row('cream',x,num*.83-.31,h+1.3,.068,.09,2.64)

spans=[]
def bank(start,finish,side,rows,n,canopy):
 # faceted sections aligned with local Armco tangent
 seg=(finish-start)/n
 for j in range(n):
  i=ix(start+seg*(j+.5))
  pos=road(i,side*(W[i]+1.65))[:2];ang=atan2(*T[i][::-1])+(pi if side<0 else 0)
  length=seg*(1.001 if side==1 else .965)
  stand(pos,ang,length,rows,canopy)
  spans.append([start+seg*j,side,round(ang,3),pos.round(1).tolist(),round(length,2),rows,canopy])
bank(2653,2743,1,17,5,True)
bank(2603,2650,1,13,4,False)
bank(2556,2595,-1,13,3,False)
bank(2790,2821,-1,14,2,False)
for j in range(3):
 p0=[-258.48+3.81*j,-25.9-j*19.83];stand(p0,1.76,19.75,10,False);spans.append([None,-1,1.76,p0,19.75,10,False])
bank(2890,2911,-1,10,2,False)
# Panel bridge to pit lane & support towers
for s0 in (2646,2757,2864):
 i=ix(s0);at,row=frame(P[i],atan2(*T[i][::-1]))
 for side in [-1,1]:
  row('iron',0,side*6.86,3.15,.4,.49,6.36)
  for j in range(6):bar('silver',at(-.33,side*6.9,j),at(.33,side*6.9,j+1),.07)
 row('slate',0,0,6.43,.9,15.2,1.3)
 row('cream',0,0,7.22,1.12,15.31,.14)
# yacht berth, connecting walkway, harbour furniture
for x,y,x2,y2 in [(-222,34,-198,33),(-200,33,-151,46),(-206,123,-163,120),(-95,188,-75,92),(36,221,58,98)]:
 bar('teak',(x,y,1.25),(x2,y2,1.25),2.38,.68)
for j in range(0):
 x=-228+j*3.94;y=176+j*.155
 box('shade',(x,y,3.55),(3.48,4.33,3.12),.151)
 cyl('cream',(x,y,5.07),2.75,1.,4,.18)
save('BassinD')
json.dump(spans,open('checks/spansD.json','w'))
# Low swept superstructures and open boats
from geo import *
def yacht(cx,cy,yaw,length,typ):
 # scale a loft through five chine, transom and tumblehome sections
 p=np.array([cx,cy,0]);k=length/24
 d=vec(yaw);n=vec(yaw+pi/2)
 def at(x,y,z):return p+(x*d+y*n+z*up)*k
 def line(m,x,y,w):bar(m,at(*x),at(*y),w*k)
 width=[2.49,2.64,2.24,2.51,2.67,2.9][typ];deck=[1.65,1.73,1.39,1.88,1.77,1.2][typ]
 def join(last,pts,m):
  if last is not None:
   for j in range(len(pts)):face(m,last[j-1],last[j],pts[j],pts[j-1])
  return pts
 def shape(t,z,s):
  x=(t-.5)*24
  y=width*(.92+.08*sin(t*pi))*(1-t**(3.8 if typ in [1,3] else 2.62))**.67
  return x-(1-s)*t*3.9,y*s,z+max(0,t-.56)**2*deck*1.56
 ring=None
 for z,s,m in [(-.3,.74,'dark'),(.14,.8,'dark'),(.36,.87,'iron'),(deck*.58,.96,'foam'),(.72*deck,.988,'glass' if typ in [0,2,4] else 'foam'),(deck,1,'foam'),(deck+.1,1.015,'iron')]:
  ring=join(ring,[at(x,y*sg,z1) for sg in [1,-1] for i in (range(17) if sg==1 else range(15,-1,-1)) for x,y,z1 in [shape(i/16,z,s)]],'foam' if z==deck else m)
 face('teak',*ring)
 for sg in [-1,1]:
  a=None
  for t in np.arange(0,1.01,.1):
   x,y,z=shape(t,deck+.12,1);p0=(x,sg*y,z);p1=(x,sg*y,z+.72)
   if a:line('silver',a,p1,.042)
   line('silver',p0,p1,.042);a=p1
  for t in range(5):line('gun',(-10+t*2.04,sg*width*.988,deck*.68),(-9.68+t*2.04,sg*width*.988,deck*.68),.215)
 for j in range([1,2,1,2,2,1][typ]):
  z=deck+.11+1.58*j;w=width*(.85-.1*j)
  center=[-1,-2,-.2,-2.8,-2,1][typ];l=(7.7-1.54*j) if typ!=5 else 5.
  h=.68 if typ==5 else 1.58;ring=None
  for b,bw,scale,m in [(0,1,1,'foam'),(.28,1,.97,'cream'),(.78,.95,.79 if typ in [0,2] else .9,'glass'),(.86,.95,.79 if typ in [0,2] else .89,'foam'),(.89,1.01,.76,'foam'),(1,1.02,.74,'foam')]:
   ring=join(ring,[at(center-1.68*b+scale*l*math.copysign(abs(cos(t))**.47,cos(t)),w*bw*math.copysign(abs(sin(t))**.47,sin(t)),z+h*b) for t in np.arange(0,tau,tau/16)],m)
  face('foam',*ring)
  for sd in [-1,1]:
   for a in range(-2,3):line('foam',(center+a*l*.32,sd*w,z+.24*h),(center+a*l*.291,sd*w*.96,z+.83*h),.095)
 z+=h
 if typ==5:
  line('silver',(1,0,z),(1,0,28),.18);line('silver',(1,0,3.3),(-9,0,3.5),.17)
  for a in [-11,11]:line('gun',(a,0,deck+.4),(1,0,27.9),.038)
 else:
  line('foam',(-2,0,z),(-3,0,z+1.89),.55);line('iron',(-3,0,z+1.89),(-3,0,z+3.75),.078)
  for sg in [-1,1]:cyl('cream',at(-2,sg*1.24,z),k*.499,k*.94,12,.36*k)

occupied=[Polygon(ways[k][1]).buffer(.19) for k in [31900562,572935474,572935475]]
occupied.extend([LineString([a,b]).buffer(1.29) for a,b in [((-95,188),(-75,92)),((36,221),(58,98)),((-222,34),(-198,33)),((-200,33),(-151,46)),((-206,123),(-163,120))]])
moored=[]
def placeboat(x,y,a,l,t):
 d=vec(a)[:2];n=vec(a+pi/2)[:2]
 p=Polygon([[x,y]+i*d*l*.508+j*n*(l*.125+.21) for i,j in [(1,1),(1,-1),(-1,-1),(-1,1)]])
 if any(p.intersects(q) for q in occupied):return
 if p.bounds[0]<-225 or p.bounds[1]<-84:return
 occupied.append(p)
 yacht(x,y,a,l,t);moored.append([round(x,2),round(y,2),round(l,2),round(a,2),t])
for j in range(7):
 y=53+9.45*j
 placeboat(-131-.15*(y-53),y,.152+rand.uniform(-.03,.03),rand.uniform(28.,35.),[0,4,5,1,3,2,4][j])
for j in range(7):
 x=-192+j*12.5
 placeboat(x,163+(x+190)*.181,-1.37+rand.uniform(-.04,.04),rand.uniform(30,38),[3,1,4,0,5,1,2][j])
for j in range(12):
 y=41+6.43*j
 for k in [31900562,572935474]:
  c=Polygon(ways[k][1]).intersection(LineString([[-255,y],[-100,y]]))
  if c.is_empty:continue
  dx=c.bounds[0]
  l=rand.uniform(11.3,15.11)
  placeboat(dx-2.3-l*.5,y,pi+.14+rand.uniform(-.032,.032),l,[5,0,1,2,5,4][j%6])
for j in range(13):
 for x0,y0,tau0 in [(-198,39,.127),(-152,51,.151),(-17,102,.154),(-75,96,.206),(58,108,.178)]:
  for side in [1,-1]:
   y=y0+j*5.42
   if x0==-152 and (y>112 or side>0):continue
   if x0 in [-17,58,-75] and y>165 and x0!=58:continue
   x=x0-(y-y0)*tau0
   l=rand.uniform(8.1,14.7)
   if x0==-198 and side<0:l=min(l,12.5)
   placeboat(x+side*(l/2+2.87),y,rand.uniform(-.054,.054)+tau0+(pi if side<0 else 0),l,rand.choice([0,2,5,5,5,1]))
for j in range(22):
 x=-195+14*j;l=rand.uniform(22,43)
 placeboat(x,182+(x+190)*.16-l/2,-1.41+rand.uniform(-.1,.1),l,[3,4,0,1,2,5][j%6])
for j in range(9):
 for sg in [1,-1]:
  y=46+11.42*j;l=rand.uniform(20,32)
  placeboat(153-.15*(y-50)+sg*(l/2+4.4),y,.16+(pi if sg<0 else 0),l,j%6)
for j in range(15):
 y=-67+j*6.4;l=rand.uniform(10.,19.)
 placeboat(-191-.169*y+l/2,y,.13+rand.uniform(-.053,.05),l,rand.choice([0,1,5,5,2]))
for j in range(8):
 for side in [-1,1]:
  l=rand.uniform(20.5,29.75);y=51+j*8.24
  placeboat(-153-(y-49)*.154+2.8+l/2,y,.16+rand.uniform(-.023,.023),l,[3,5,1,4][j%4])
  placeboat(-99+side*5+j*1.05,132+side*4*j,1.75,l,j%6)
for j in range(13):
 x=-13+11.8*j;placeboat(x,171+(x+14)*.213,-1.358,rand.uniform(26,33),[5,4,1,2][j%4])
print('fleet',len(moored),'sail',sum(r[-1]==5 for r in moored))
json.dump(moored,open('checks/berthsD.json','w'))
save('MouillageD')
