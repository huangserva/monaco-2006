# SPDX-License-Identifier: MIT
from geo import *
def figure(p,r):
 if rand.random()<.12:return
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
src=open('crowdE.py').read()
def form(m,p,t,rr,r):
 v=vec(r);w=vec(r+pi/2)
 rings=[]
 for z,a,b in rr:rings.append([p+up*z*t+v*a*cos(i*tau/10)+w*b*sin(i*tau/10) for i in range(10)])
 for a,b in zip(rings,rings[1:]):
  for i in range(10):face(m,a[i-1],a[i],b[i],b[i-1])

def seats(origin,theta,length,num):
 at,row=frame(np.r_[origin,2.05],theta)
 for i in range(num):
  z=.59+i*.421;y=i*.83
  for j in np.arange(-length/2+.34,length/2,.672):
   if abs(j%9.2)<1.38:continue
   p=at(j,y,z-.44)
   if p[1]<32 or abs(p[0]+226)>.40*(p[1]-7)+2:continue
   figure(p,theta)
for s,side,r,p,l,num,c in json.load(open('../stands.json')):
 if s and s<2750:seats(p,r,l,num)
# Place a short uncovered return at the foot of the quay. Keep the pool and Armco clear.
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


origin=(-237.55,43.18);angle=.29;length=12.6
stand(origin,angle,length,9,False);seats(origin,angle,length,9)
at,row=frame([*origin,2.05],angle)
for x in [-6.3,0,6.3]:
 row('metal',x,-.406,1.,.079,.08,1.62)
row('metal',0,-.41,1.69,length,.064,.064)
for k in [-1,1]:
 p=at(k*3.15,-.45,.84);d=vec(angle)*3.14;h=up*.386
 face('panel',p-d-h,p+d-h,p+d+h,p-d+h)
for j in range(2):
 x=-230.6+3.88*j;y=47.7+1.173*j
 at,row=frame([x,y,2.05],angle)
 for i in [-1,1]:
  for k in [-1,1]:row('silver',i*1.81,k*1.81,1.16,.066,.066,2.32)
 for i in range(4):
  a1=vec(angle+.785+1.571*i);a2=vec(angle+.785+1.571*(i+1));p=at(0,0,2.32);u=p+2.75*a1;v=p+2.75*a2;w=p+1.52*up
  for q in range(4):
   def e(t,k):return p+((1-k)*a1+k*a2)*2.75*(1-t)+up*1.52*(t**1.31)
   face('foam',e(q/4,0),e(q/4,1),e((q+1)/4,1),e((q+1)/4,0))
  face('cream',u,v,v-.225*up,u-.225*up)
 row('iron',0,.34,.52,3.56,1.63,1.04)
 row('teak',0,.34,1.06,3.64,1.71,.08)
# Mooring cables, yacht pennants and stays.
for x,y,l,a0,k in json.load(open('../berths.json')):
 if x>-151 or y<22 or abs(x+226)>.54*y+9:continue
 at,row=frame([x,y,0],a0);s=l/24
 if k==5:
  top=at(s,0,27.8*s)
  for i in [-1,1]:
   bar('iron',at(0,2.64*s*i,1.6*s),top,.029)
   for z in [10,17]:
    bar('cream',at(s,0,s*z),at(s,s*2.01*i,s*(z+.22)),.067)
    bar('gun',at(s,2.01*s*i,(z+.22)*s),top,.019)
  for j in range(3):
   flag=at(s,0,(21-j*1.86)*s);face(['red','foam','blue'][j],flag,flag+X*1.05+.18*Y-.28*up,flag-.43*up)
 if x< -204:
  for k in [-1,1]:bar('gun',at(10*s,1.12*k*s,1.34*s),at(13.3*s,2.57*k*s,1.29),.046)

at,row=frame(np.r_[origin,2.05],angle)
for j in [2,5,8]:
 h=.59+j*.421
 for i in np.arange(-6.15,6.2,1.9):row('iron',i,j*.83-.44,h+.51,.041,.054,1.02)
 row('silver',0,j*.83-.44,h+1.02,length,.05,.048)
# Upper gallery, return glazing
for i in [0,1]:
 p=json.load(open('../stands.json'))[4-i]
 at,row=frame(np.r_[p[3],2.05],p[2]);h=p[5]*.421+.5
 for j in range(6):
  row('silver',9.04,12.88+j*.74,h+1.32,.114,.056,2.63)
 for j in [.16,.91,2.54]:row('cream',9.08,15.58,h+j,.16,5.03,.052)
# End taper along inner curb stays within the original shoulder
v,f,m=pickle.load(open(geom/'RoadEP.pkl','rb'))
q=min([v[list(t)] for t,k in zip(f,m) if k=='worn' and len(t)==4 and abs(v[t[3],2]-2.27)<.006],key=lambda p:np.linalg.norm(p[0,:2]-[-229.383,19.917]))
p1,p2=q[1],q[2];j=tree.query(p1[:2])[1];print('taper',j/2,p1,p2)
if 2788<j/2<2800:
 for k in range(10):
  u=(k+1)/10
  o=road(j+k+1,-W[j+k+1]+.16,.004);n=o+np.r_[L[j+k+1],0]*(1-u**1.6)*1.03
  o[2]=2.204+.066*(1-u**1.6)
  face('blue' if (k//3)%2==0 else 'worn',p1,n,o,p2)
  p1,p2=n,o
save('Virage')
