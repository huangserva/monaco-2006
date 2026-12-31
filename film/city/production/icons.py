# SPDX-License-Identifier: MIT
from geo import *
data,_,_=json.load(open(D/'buildings.json'))
for k,v,b,h in data:
 if k not in [161769674,157719654,8280869,2093796]:continue
 poly=Polygon(v)
 if k==2093796:
  prism(poly,14,41,'wall','shade')
 elif k==8280869:prism(poly,37,69,'cream','slate')
 elif k==161769674:prism(poly,37,61,'wall','slate')
 else:prism(poly,40,54,'lemon','cream')
def facade(a,b,base,floors,dy,spacing,style):
 p=np.r_[a,base];t=norm(np.r_[np.subtract(b,a),0]);n=np.cross(up,t);r=atan2(t[1],t[0]);length=math.dist(a,b)
 count=round(length/spacing);dx=length/count
 def block(m,x,y,z,w,d,h):box(m,p+t*x+n*y+up*z,(w,d,h),r)
 block('wall' if style!='fair' else 'cream',length/2,-1.9,floors*dy/2,length,3.9,floors*dy)
 for l in range(floors):
  z=dy*l
  block('cream',length/2,.22,z+.13,length+.32,.74,.27)
  if style=='fair':
   block('cream',length/2,1,z+.07,length,2.3,.19)
   block('lime',length/2,1.97,z+.68,length,.09,.96)
   block('iron',length/2,2.01,z+1.19,length,.085,.073)
  for j in range(count):
   x=dx*(j+.5);w=dx*(.83 if style=='fair' else .53)
   block(rand.choice(['glass','pane','dark']),x,.07,z+dy*.46,w,.12,dy*.75)
   for s in (-1,0,1):block('cream',x+s*w*.469,.16,z+dy*.47,.115,.14,dy*.76)
   block('cream',x,.18,z+dy*.64,w,.15,.105)
   if style=='fair':
    block('wall',x-.5*dx,.83,z+dy*.5,.25,2.55,dy)
    for k in range(8):block('iron',x+(k-3.5)*dx/8,1.98,z+.73,.025,.045,.92)
    continue
   for off in [-.5,.5]:block('cream',x+off*(w+.24),.19,z+.41*dy,.23,.31,.76*dy)
   for k in range(11):
    a1=pi*k/11;a2=a1+pi/11
    def arch(t):return p+n*.29+up*(z+.69*dy+sin(t)*w*.49)+X*0+vec(r)* (x+.53*w*cos(t))
    bar('cream',arch(a1),arch(a2),.26,.27)
    face('glass',p+t*x+n*.21+up*(z+.68*dy),arch(a1)-n*.08,arch(a2)-n*.08)
   block('cream',x,.31,z+.35,w+.85,.77,.21)
   if l>0:
    block('iron',x,.62,z+1.24,w+.72,.12,.1)
    for k in range(11):block('iron',x+(k-5)*(w+.68)*.1,.62,z+.77,.049,.07,.89)
   if style=='casino' or l==0:
    basept=p+t*(x-.5*dx)+n*.35+up*z
    cyl('cream',basept,.27,dy,12,.21)
    for q in [.18,.34,dy-.68,dy-.51,dy-.27]:cyl('warm' if q==.34 else 'cream',basept+up*q,.37,.17)
  block('cream',length*.5,.3,z+dy-.16,length+.5,.67,.29)
 H=dy*floors
 for z,y,d in [(.12,.34,.99),(.52,.45,1.14),(.88,.38,.9)]:block('cream',length*.5,y,H+z,length+.87,d,.26)
 for x in np.arange(.12,length,.56):block('cream',x,.28,H+1.4,.18,.19,.83)
 block('cream',length*.5,.25,H+1.97,length,.43,.24)
 if style=='paris':
  for j in range(count):
   pt=p+t*dx*(j+.5)+up*(H+.6)-n*1.8
   box('slate',pt+up*1.8,(dx+.02,4,4),r);box('cream',pt+n*2+up*1.53,(2.2,.41,2.8),r);box('glass',pt+n*2.27+up*1.54,(1.58,.15,2.1),r)
   cyl('slate',pt+up*3.7,dx*.72,2.8,10,.18)
 if style=='casino':
  for x in [length*.26,length*.74]:
   pt=p+t*x-n*1.75+up*H
   box('cream',pt,(6.2,6.,6),r)
   for h1,ra,rb in [(2.8,4.6,4.6),(3.16,4.4,3.56),(4,3.58,3.23),(5.1,3.21,2.48),(6.2,2.47,.62),(7.4,.63,.51),(8.4,.61,.04)]:
    cyl('gold' if h1<3.2 or h1>=7.4 else 'slate',pt+up*h1,ra,1.21,20,rb)
   cyl('gold',pt+8*up,.09,4,10)
  mid=p+t*length*.5+up*H
  for side in [-1,1]:bar('cream',mid+side*8*t,mid+up*4,.62,.63)
  for j in range(5):block('green',length*.5,.3+j*.41,5-j*.17,16,.6,.32)
facade((226,444),(256,478),42,3,5.7,4.4,'casino')
facade((256,478),(319,560),42,3,5.7,5.2,'opera')
facade((164,482),(210,447),42,6,4.45,3.85,'paris')
facade((110,420),(164,482),42,6,4.45,4.1,'paris')
facade((205,544),(243,580),42,2,5.7,4.6,'arcade')
facade((391,554),(428,598),21,6,3.4,4.8,'fair')
facade((369,556),(391,554),21,6,3.4,4.5,'fair')
for x,y,h in [(193,498,10),(199,511,13),(207,524,10),(219,497,12),(214,484,13),(171,511,9),(159,500,11),(165,529,13),(161,546,11),(231,474,10),(389,570,8),(395,578,9),(402,590,11),(354,570,10)]:palm((x,y,42.3 if x<310 else 20),h)
cyl('cream',(150,524,43),8,.7,48);cyl('pool',(150,524,43.7),7.6,.07,48)
for i in range(16):
 p=np.array([150,524,43.72]);d=vec(i*tau/16)
 for j in range(14):
  def jet(t):return p+t*d*5+up*10*t*(1-t)
  bar('foam',jet(j/14),jet((j+1)/14),.038)
for j in range(90):bush((rand.uniform(143,161),rand.uniform(499,513),43),rand.uniform(.7,1.7))
for h in np.arange(0,6.3,.19):
 p=np.array([371.3,589.3,20.2])+vec(h)*3.7
 bush(p,1.18,rand.uniform(1.5,2.52))
cyl('cream',(371.3,589.3,18.4),5.05,2.38,56);cyl('palm',(371.3,589.3,20.78),4.8,.095,56)
palm((371.,589.6,20.84),5.9)
for i in range(28):
 x=rand.uniform(387,400);bush((x,rand.uniform(563,575),19.3),rand.uniform(1,2.4))
save('Icons')
