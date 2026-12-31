# SPDX-License-Identifier: MIT
from geo import *
def figure(p,r):
 if rand.random()<.058:return
 r+=rand.uniform(-.62,.62);t=rand.uniform(.84,1.04)
 x=vec(r);y=vec(r-1.57)
 p=p+rand.uniform(-.04,.04)*x+y*rand.uniform(-.09,.17)
 jersey=rand.choice(['GunBlue','iron','cream','GPGreen','GPRed','plaster','shade','gun','JerseySky','Denim','JerseyC','GPRed','foam','slate','iron','Denim','GunBlue'])
 skin=rand.choice(['earth','wall','teak','warm','warm'])
 hair=rand.choice(['gun','earth','teak','dark','wood'])
 form(jersey,p,t,[(.637,.149,.123),(.86,.157,.133),(1.145,.17,.128),(1.293,.211,.135),(1.329,.21,.121),(1.379,.10,.097),(1.39,.053,.049)],r)
 hd=p+y*rand.uniform(0,.086)
 form(skin,hd,t,[(1.35,.062,.059),(1.423,.061,.061),(1.473,.076,.091),(1.57,.094,.115),(1.638,.076,.083),(1.66,.022,.023)],r)
 form(hair,hd-.042*y,t,[(1.483,.081,.072),(1.603,.1,.098),(1.66,.083,.072),(1.677,.03,.032)],r)
 if rand.random()<.44:
  cap=rand.choice(['GPRed','dark','cream','blue','gun'])
  form(cap,hd,t,[(1.578,.105,.117),(1.658,.099,.115),(1.689,.057,.08),(1.695,.032,.032)],r)
  box(cap,hd+1.586*t*up+y*.13,(.174,.146,.014),r)
 for a in [-1,1]:
  u=p+x*.177*a+up*1.28*t;v=p+x*.216*a+up*rand.uniform(.94,1.08)*t+y*rand.uniform(.0,.19)
  bar(jersey,u,u*.31+.69*v,.112)
  bar(skin,u*.31+.69*v,v,.084)
  bar(skin,v,v+y*.236+up*rand.uniform(-.045,.29)-x*.058*a,.073)
  form('Denim',p+x*.083*a,t,[(.45,.069,.085),(.71,.093,.124),(.77,.082,.105)],r)

def form(m,p,t,rr,r):
 v=vec(r);w=vec(r+pi/2)
 rings=[]
 for z,a,b in rr:rings.append([p+up*z*t+v*a*cos(i*tau/6)+w*b*sin(i*tau/6) for i in range(6)])
 for a,b in zip(rings,rings[1:]):
  for i in range(6):face(m,a[i-1],a[i],b[i],b[i-1])

def seats(origin,theta,length,num):
 at,row=frame(np.r_[origin,2.05],theta)
 for i in range(num):
  z=.59+i*.421;y=i*.83
  for j in np.arange(-length/2+.34,length/2,.672):
   if abs(j%9.2)<1.38:continue
   p=at(j,y,z-.44)
   if p[1]<32 or abs(p[0]+226)>.40*(p[1]-7)+2:continue
   figure(p,theta)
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



for station,side,r,p,l,num,covered in json.load(open(Path(__file__).with_name('stands.json'))):
 stand(p,r,l,num,covered)
 seats(p,r,l,num)
save('Stands')
