# SPDX-License-Identifier: MIT
for start,end,count in [((369,556),(391,554),5),((391,554),(428,598),13)]:
 q=np.subtract(end,start);theta=atan2(q[1],q[0]);dx=np.linalg.norm(q)/count
 at,row=frame(np.r_[start,20.35],theta)
 for j in range(4):
  z=4.62+j*3.19;y=-j*.166
  for k in range(count):
   x=(k+.5)*dx;mat=rand.choice(['RoomGVoileJ','RoomGLinenJ','RoomGDoveJ']);extent=rand.uniform(.18,1.84)
   for s in [-1,1]:
    w=min(1.99,extent*rand.uniform(.47,1.52));n=max(2,round(w/.31));phase=rand.random()*6;d=rand.uniform(-.09,.095)
    def point(t,h):
     a=t*n*tau+phase+1.6*h*t
     return at(x+s*(dx/2-.125-w*t+d*t*sin(pi*h)),y-2.659+.015*sin(a)+.003*sin(2*a+.28),z+.18+2.758*h+.011*sin(a))
    skin(mat,np.array([[point(t,h) for t in np.linspace(0,1,n*10+1)] for h in np.linspace(0,1,6)]))
for j in range(5):
 pole=np.array([391.,595.3+j*2.35,26.67])
 def cloth(t,h):
  ph=8.4*t+1.41*h+.42*j+.31*sin(6*t-2*h)
  return pole+Y*(.035+1.423*t+.041*h*t*sin(3.1*t+j))+X*(.113*sin(ph)+.041*sin(1.82*ph-.4)+.014*sin(ph*3.2+1.75*h))*min(1,t*6)+up*(-.886*h-.119*t-.061*sin(3.44*t)+t*.048*sin(ph+.44)+.017*t*sin(ph*2-3*h))
 skin([['red' if i<16 else 'cream']*88 for i in range(32)],np.array([[cloth(t,h) for t in np.linspace(0,1,89)] for h in np.linspace(0,1,33)]))
save('DraperyJ')
pt,tt=pathG(1452,1509,1,16)
r=np.stack([pt(o+.12 if o>1 else o,h) for o,h in [(-.04,-.01),(.71,.002),(1.31,.01),(1.36,.025),(1.366,.288),(1.34,.296),(1.34,.345),(1.36,.36),(1.6,.36),(1.61,.301),(2.04,.301),(2.6,.306)]],axis=1)
skin([['CinderH','CinderH','Suite','Riviera','Suite','Chalk','Chalk','Suite','Chalk','SoilH','SoilH']]*len(tt),r)
center=np.array([371.8,588.25,22.03])
for i,(u,v) in enumerate(zip(r,r[1:])):
 for q in [.102,.196]:bar('concrete',u[3]+up*q,v[3]+up*q,.003)
 if i%14==0:bar('concrete',u[3],u[4],.004)
 face('SoilH',u[-1],v[-1],center)
save('ParterreJ')
def spot(i,d):
 p=r[i,9];q=r[i,-1]
 return p+(q-p)*d if d<=1 else q+(center-q)*(d-1)/3
def cobble(p,w):
 a=np.linspace(0,tau,13);s=rand.uniform(.48,.83)
 u=vec(rand.random()*tau);v=np.cross(up,u)
 skin(rand.choice(['PumiceH','GravelH','SlateH']),np.array([[p+w*(cos(b)*(u*cos(t)+v*s*sin(t))*(1+.16*sin(t*3+2*b))+.62*up*sin(b)) for t in a] for b in np.linspace(-1.37,1.57,8)]))
for _ in range(410):cobble(spot(rand.randrange(535,781),rand.uniform(.01,1.26)),.009+.057*rand.random()**4)
save('GravelBedJ')
uv=[]
def plant(p,w,typ):
 phase=rand.random()*tau;mat=rand.choice([0,1,2,3,4]);count=[18,14,20][typ]
 for j in range(count):
  h=(j+.55)/count;d=vec(phase+j*2.399+rand.uniform(-.12,.12));n=np.cross(up,d)
  length=w*rand.uniform(.89,1.12)*(1-.43*h);rot=.04+1.14*h+.031*typ
  t=np.linspace(0,1,15)[:,None,None];a=np.linspace(0,tau,15)[None,:,None]
  alpha=rot+(.10 if typ!=1 else .18)*t-.25*sin(h*pi)+.07*np.sin(pi*t)
  u=d*np.cos(alpha)+up*np.sin(alpha);b=np.cross(u,n)
  spine=p+length*(t*u+.13*up*h+.045*n*t*t)
  rad=length*[.214,.138,.237][typ]*(.046+np.sin(pi*t**1.19)**.65)
  pts=spine+rad*(n*np.cos(a)+b*(.38*np.sin(a)+.28*np.cos(a)**2))
  skin('EcheH'+str(mat),pts)
  uv.extend([(aa,1-tt) for tt in np.linspace(.007,.993,15) for aa in np.linspace(.003,.997,15)])
for i in range(524,775,4):
 for d in [.17,.54,.86,1.2,1.53]:
  if rand.random()>.47:continue
  p=spot(i+rand.randrange(4),d+rand.uniform(-.122,.113))
  plant(p-.015*up,rand.uniform(.062,.151)*(1.15 if d>.8 else 1),rand.randrange(3))
np.save(geom/'RosetteJ.npy',np.asarray(uv,dtype='f')[np.asarray(I)].reshape(-1,2))
save('RosetteJ')
# Mixed low-growing myrtle shoots near the back of the planter.
for i,d,w in [(613,1.02,.207),(643,.64,.141),(646,.84,.163),(683,1.16,.198),(701,.33,.104),(726,.76,.149),(740,.84,.108),(765,.43,.115),(589,.5,.122)]:
 p=spot(i,d)-.018*up
 for t in range(25):
  vec0=vec(2.399*t);z=rand.uniform(.45,1.07);a0=p+vec0*w*rand.uniform(.02,.33);b0=a0+vec0*w*(1.1-z)*1.57+up*z*w
  bar('MyrtleJ',a0,b0,.0039)
  for a in range(10):
   d0=vec(t*1.59+a*2.4);n0=np.cross(up,d0);sz=rand.uniform(.021,.046);o=a0+(b0-a0)*(.21+.078*a)
   direction=norm(d0+up*rand.uniform(.15,1.21));h0=np.cross(direction,n0)
   u=np.linspace(.004,.996,7)[:,None,None];al=np.linspace(0,tau,7)[None,:,None]
   leaf=o+sz*(u*direction+.29*np.sin(pi*u)**.7*(n0*np.cos(al)+.21*h0*np.sin(al))+.13*h0*np.sin(pi*u))
   skin(rand.choice(['MyrtleJ','LeavesJ','HerbJ'] if a<8 else ['SproutJ','HerbJ']),leaf)
save('LowMyrtleJ')
