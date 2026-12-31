# SPDX-License-Identifier: MIT
from geo import *
exec('def form('+open('printF.py').read().split('def form(')[1].split('exec("for i in range(ix(1087)')[0].replace('tau/10','tau/6').replace('range(10)','range(6)'))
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
exec('def stand('+open('portD.py').read().split('def stand(')[1].split('spans=[]')[0])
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
save('Rascasse')
d=json.load(open('trees.json'));d['P']=[[j%4+1,-286+5.8*j,203+(j%5)*1.37,6.29,127*j%360,rand.uniform(.96,1.53)] for j in range(23)]
json.dump(d,open('trees.json','w'))
