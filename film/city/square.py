# SPDX-License-Identifier: MIT
from detail import *
from plants import garden,date,succulent
def ring(at,x,z,profile,arc):
 pts=np.array([[at(x+r*cos(t),y,z+r*sin(t)) for r,y in profile] for t in np.linspace(0,arc,145)])
 skin('Chalk',pts)

hour,minute=map(int,'17:14'.split(':'))
assert 0<=hour<24 and 0<=minute<60
dial='SalleG%02d%02d'%(hour,minute)
def cupola(p,r,h,material,ribs,pattern=False):
 p=np.array(p)
 nv,nu=(12,48) if pattern else (36,160)
 for k in range(nv):
  a0=k*pi/(nv*2);a1=(k+1)*pi/(nv*2)
  for j in range(nu):
   def v(u,a):return p+up*(h*sin(a))+vec(u*tau/nu)*r*cos(a)
   m=rand.choice(['creamstone','gold','ochre','patina','cream']) if pattern and k<9 and j%2==k%2 else material
   face(m,v(j,a0),v(j+1,a0),v(j+1,a1),v(j,a1))
   if j%(nu//8)==0:bar(ribs,v(j,a0),v(j,a1),.11)
 for z,ra,ra1,ht,ma in [(0,.21,.17,.18,material),(.17,.16,.09,.27,ribs),(.43,.115,.12,.16,material),(.57,.09,.01,.94,ribs)]:cyl(ma,p+up*(h+z*r*.74),ra*r,.74*ht*r,18,r*ra1)
def crown(at,row,x,z,w,y=0,mat='plaster'):
 for u,v,q in [(0,.22,.43),(.18,.085,.24),(.32,.12,.37)]:
  row(mat,x,y,z+u,w+.7*q,q,v)
def rail(at,row,x,y,z,w,old=False):
 for h in [.13,.88,1.]:row('gun',x,y,z+h,w,.04,.05)
 for u in np.linspace(x-w/2,x+w/2,int(w/.14)+1):
  row('gun',u,y,z+.51,.025,.027,.98)
 if old:
  for u in np.arange(x-w/2+.17,x+w/2,.33):
   for k in [1,-1]:
    pts=[at(u+.109*cos(t),y,z+.50+.29*sin(t)*k) for t in np.linspace(0,pi,6)]
    for a,b in zip(pts,pts[1:]):bar('gun',a,b,.019)
def bay(at,row,x,z,ww,h,rounded=False,y=.08,bal=0,ornate=False):
 r=ww/2;z1=z+h
 row('paving',x,y,z+.5*h,ww+.29,.22,h+.22)
 window=rand.choice(['Smoke','GlassC','BronzeC','ShadeC'])
 row(window,x,y+.128,z+.5*h,ww,.055,h)
 k0=int((x*213+z*117)%37)
 for sg in [-1,1]:
  span=ww*(.074+.27*((k0*5+sg+61)%21)/21)
  if k0%7==0:span=ww*.48
  for jj in range(9):
   t=jj/9
   def a(v,hh):
    return at(x+sg*(r-.026-span*v*(1-.16*sin(pi*hh))),y+.163+.007*cos(v*25),z+.02+hh*(h-.05))
   for zz in [.0,.25,.5,.75]:
    face(['Drape','Veil','ShadeC','Veil'][(jj+k0)%4],a(t,zz),a(t+1/9,zz),a(t+1/9,zz+.25),a(t,zz+.25))

 for sg in [-1,1]:
  row('plaster',x+sg*(r+.09),y+.226,z+.5*h,.165,.25,h+.05)
  row('creamstone',x+sg*(r-.04),y+.17,z+.5*h,.075,.09,h)
  if ornate:
   for k in range(4):row('plaster',x+sg*(r+.18),y+.23,z1-.3-k*.125,.18-k*.02,.29,.095)
 row('paving',x,y+.165,z+.5*h,.056,.063,h)
 row('cream',x,y+.19,z+h*.76,ww,.05,.066)
 if rounded:
  arch('pitch',at,x,y+.18,z1,0,r)
  arch('plaster',at,x,y+.236,z1,r,.24)
  arch('cream',at,x,y+.29,z1,r+.19,.072)
  row('plaster',x,y+.27,z1+r+.1,.285,.37,.43)
  for t in np.arange(.2,3,.32):row('plaster',x+(r+.13)*cos(t),y+.26,z1+(r+.13)*sin(t),.096,.15,.096)
 else:crown(at,row,x,z1+.03,ww+.48,y+.218)
 row('plaster',x,y+.29,z-.1,ww+.48,.48,.22)
 if bal:
  row('plaster',x,y+.38,z-.13,ww+.59,.94,.17)
  rail(at,row,x,y+.79,z,ww+.5,True)
  for sg in [-1,1]:row('gun',x+sg*(r+.24),y+.47,z+.95,.05,.64,.055)
def flute(at,x,y,z,h,r):
 for l,a,b,t in [(0,1.44,1.41,.32),(.32,1.38,1.09,.24),(.56,1,.91,h-1.1),(h-.54,1,1.55,.32),(h-.22,1.54,1.61,.22)]:cyl('plaster',at(x,y,z+l),r*a,t,14,r*b)
 for j in range(7):cyl('cream',at(x,y,z+h-.58)+vec(j*tau/7)*r*.98,.07,.41,6,.129)
def casino():
 at,row=frame((238,461,43.44),.913)
 row('creamstone',0,-10,6.4,46,19.8,16)
 row('patina',0,-10,15.42,45.7,19,2.24)
 for i in range(-23,23):
  for k in range(5):face(['creamstone','patina','cream','lemon'][(i+k*2)%4],at(i,-.24-.54*k,14.23+.62*k),at(i+1,-.24-.54*k,14.23+.62*k),at(i+1,-.78-.54*k,14.85+.62*k),at(i,-.78-.54*k,14.85+.62*k))
 for x in [-19.6,-15.38,-11.15,-4.28,0,4.28,11.15,15.38,19.6]:
  bay(at,row,x,.38,2.46,3.96,True)
  bay(at,row,x,7.18,2.12,4.21,False,.08,1,True)
  if abs(x)>10:bay(at,row,x,14.22,1.47,1.34,True,-.06)
 for x in [-22.55,-17.51,-13.3,-9.04,-6,-2.14,2.14,6,9.04,13.3,17.51,22.55]:
  flute(at,x,.26,6.45,6.32,.24)
 for z in [.28,6.13,12.68,13.38,13.81]:crown(at,row,0,z,46.5,.21)
 row('creamstone',0,.247,13.27,46.6,.33,.28)
 for x in np.arange(-22.6,22.7,.245):row('cream',x,.43,13.27,.114,.129,.175)
 # Pair of front masonry turrets and pair of open bell towers set back on the roof
 for sg in [-1,1]:
  row('creamstone',sg*16.08,.25,14.08,12.72,.46,.37)
  row('plaster',sg*16.08,.31,14.34,12.81,.49,.17)
  for u in range(0):
   x=sg*(10.2+1.47*u)
   row('creamstone',x,.43,13.89,.89,.46,.52)
   cyl('plaster',at(x,.41,14.21),.21,.49,8,.098)
  x=sg*7.74
  row('creamstone',x,-1.84,11.14,4.45,5.66,11.76)
  for z in [6.18,13.,13.82,16.86]:crown(at,row,x,z,4.8,1.06)
  for v in [-1,1]:flute(at,x+v*1.79,1.16,6.42,6.5,.21)
  ring(at,x,15.32,[(.703,1.23),(.704,1.41),(.76,1.44),(.79,1.37),(.87,1.42),(.97,1.415),(1.01,1.5),(1.071,1.49),(1.117,1.09)],tau)
  for j in range(6):
   row('plaster',x,1.14,7.11+.26*j,2.64-j*.135,.28,.14)
  for j in range(5):
   z=9.1+j*.39;cyl('patina',at(x,1.56,z),.28-.023*j,.41,12,.25-.02*j)
  for sg2 in [-1,1]:
   bar('patina',at(x,1.56,10.72),at(x+sg2*.39,1.59,10.28),.135)
   for j in range(3):row('cream',x+sg2*1.46,1.42,15.25+j*.49,.37,.42,.16)
  cyl('patina',at(x,1.54,11.07),.23,.39,14,.13)
  row('gold',x,1.46,15.37,.096,.058,1.25);row('gold',x,1.46,15.37,1.17,.058,.09)
  arch('gun',at,x,1.26,15.32,0,.72,1,0,tau,30)
  arch('plaster',at,x,1.32,15.32,.65,.25,1,0,tau,30)
  arch('plaster',at,x,1.3,10.74,0,.92,1.65,0,tau,24)
  arch('patina',at,x,1.34,10.74,0,.65,1.75,0,tau,24)
  row('plaster',x,1.38,9.06,1.37,.5,.28)
  for z1,r in [(17.11,2.43),(17.41,2.37),(17.65,2.16)]:cyl('plaster',at(x,-.86,z1),r,.31,24)
  cupola(at(x,-.86,17.85),2.25,2.68,'creamstone','gold',True)
  x=sg*5.94;row('wall',x,-8.5,17.7,3.08,3.08,4.32)
  for j in range(3):row('creamstone',x,-8.5,23.3+j*.16,1.78-.07*j,1.78-.07*j,.137)
  for j in range(8):
   t=j*pi/4
   bar('gold',at(x+cos(t)*1.66,-8.5+sin(t)*1.66,22.),at(x+cos(t)*.74,-8.5+sin(t)*.74,23.6),.091)
  for z in [18.82,19.41,21.9,23.61]:
   row('cream',x,-8.5,z,3.35 if z<23 else 1.73,3.35 if z<23 else 1.73,.25)
  for j in [-1,1]:
   for k in [-1,1]:flute(at,x+1.24*j,-8.5+1.24*k,19.49,2.43,.18)
  cyl('creamstone',at(x,-8.5,22.),1.74,1.66,8,.74)
  for j in range(6):cyl('patina',at(x,-8.5,23.7)+vec(j*tau/6)*.59,.081,1.07)
  cyl('patina',at(x,-8.5,24.77),1.,1.03,12,.12)
  cyl('gold',at(x,-8.5,25.66),.13,.72,9,.01)
 # High verdigris roof and station clock
 for sg in [-1,1]:
  face('patina',at(-5.66,-5+sg*3,14),at(5.66,-5+sg*3,14),at(3.76,-5+sg,19.78),at(-3.76,-5+sg,19.78))
  for x in np.linspace(-5.66,5.66,29):bar('green',at(x,-5+sg*3,14),at(x*.66,-5+sg,19.78),.077)
 row('patina',0,-5,19.8,7.8,2.33,.42)
 for x in np.arange(-3.67,3.8,.48):cyl('patina',at(x,-4.23,20),.136,.7,8,.045)
 cyl('patina',at(0,-5,19.83),1.16,1.27,12,.4);cyl('gold',at(0,-5,21),.059,2.43)
 row('creamstone',0,.55,14.34,5.18,.8,2.37)
 for m,y,r,w in [('creamstone',1,0,2.64),('plaster',1.13,2.13,.3),('gold',1.21,1.65,.22),('gun',1.31,0,1.61),('pane',1.38,0,1.38),('cream',1.41,0,1.26)]:
  arch(m,at,0,y,15.13,r,w,1,0,tau if r<2 and w<2 else pi,52)
 for j in range(12):
  t=j*pi/6;bar('gun',at(.97*cos(t),1.44,15.13+.97*sin(t)),at(1.22*cos(t),1.44,15.13+1.22*sin(t)),.094)
 for t,r in [(pi/2-tau*((hour%12)+minute/60)/12,.76),(pi/2-tau*minute/60,1.05)]:bar('gun',at(0,1.5,15.13),at(-r*cos(t),1.5,15.13+r*sin(t)),.112)
 for j in range(12):
  t=j*pi/6
  for s in [-1,1]:bar('iron',at(-1.025*cos(t)+.052*s*sin(t),1.49,15.13+1.025*sin(t)),at(-1.15*cos(t)+.052*s*sin(t),1.49,15.13+1.15*sin(t)),.031)
 ring(at,0,15.13,[(1.59,1.19),(1.67,1.30),(1.73,1.29),(1.78,1.17),(1.92,1.15),(1.98,1.21),(2.22,1.21),(2.27,1.29),(2.34,1.28),(2.41,1.37),(2.52,1.37),(2.58,1.31),(2.59,.29)],pi)
 for s in [-1,1]:
  face('creamstone',at(s*2.14,.88,14.04),at(s*5.51,.88,14.04),at(s*2.14,.88,15.84))
  for z,y,w,h in [(15.83,.76,.64,.19),(15.69,.74,.45,.105),(15.515,.705,.5,.178),(15.358,.72,.55,.086)]:
   bar('plaster',at(s*2.37,y,z),at(s*5.52,y,z-1.45),w,h)
  for j in range(17):
   t=j/17;bar('cream',at(s*(2.46+t*3.18),.88,15.52-t*1.45),at(s*(2.46+t*3.18),1.039,15.52-t*1.45),.086,.113)
 for j in range(10):row('cream',0,1.+j*.33,.48-j*.052,17.9,.42,.129)
 row('mirror',0,2.64,5.96,17.16,4.6,.18)
 for j in range(29):
  x=(j-14)*.61;row('gun',x,2.6,6.1,.051,4.66,.081)
  bar('canopy',at(x,.65,4.82),at(x,4.85,5.93),.062)
 for x in [-8,-4,4,8]:flute(at,x,4.62,.32,5.56,.11)
 pass
casino()

for i,k in enumerate(M):M[i]={'creamstone':'Honey','plaster':'Chalk','cream':'Chalk','lemon':'Honey','mirror':'GlassC'}.get(k,k)
save(dial)


# Hotel ground storey, piano nobile, two upper floors, mansard. Facade coordinates measured along place.
angle=-.628
def hotel():
 at,row=frame((156.85,482.55,43.52),angle)
 row('wallB',29.7,-12.65,8.2,60,24.9,20.9)
 row('slate',29.7,-13,19.66,60.,19.7,4.2)
 for k in range(4):
  t=k/4
  face('slate',at(-.12,-2.6*t,18.28+3.95*t),at(60,-2.6*t,18.28+3.95*t),at(60,-2.6*(t+.25),18.28+3.95*(t+.25)),at(-.12,-2.6*(t+.25),18.28+3.95*(t+.25)))
 for k in range(49):bar('silver',at(1.25*k,.11,18.32),at(1.25*k,-2.54,22.26),.064)
 for z in [.24,6.1,10.23,13.96,17.79,18.15]:crown(at,row,29.8,z,60.84,.18)
 for i in np.arange(.31,60,.385):row('plaster',i,.3,17.66,.172,.41,.32)
 for j in range(16):
  x=1.96+3.729*j
  # Layered applied ornament
  if j>7:bay(at,row,x,.3,2.74,3.42,True)
  for i,z in enumerate([6.68,10.71,14.52]):
   bay(at,row,x,z,1.68 if j%4 else 1.91,[2.79,2.52,2.25][i],i==0 and j%3==1,.13,(i==1 or (i==2 and j%3!=0)),True)
   if (i+2*j)%7 in (0,2,5):
    for u in [-1,1]:
     w=.22 if (i+j)%2 else .35
     row('shade' if j%3 else 'paving',x+u*(.8-w*.5),.299,z+1.1,w,.025,2.17)
     for k in range(3):row('plaster',x+u*(.8-w*.36-k*.047),.318,z+1.08,.019,.018,2.08)
   if (i+j)%4==0 and i==1:
    row('canopy',x,.81,z+.54,1.82,.28,.23)
    for q in range(7):garden(at(x-.72+.23*q,.84,z+.65),.2,.21,16)
   for s in [-1,1]:
    x1=x+1.52*s
    row('plaster',x1,.048,z+1.23,.25,.42,2.95)
    # overlapping acanthus leaves, paired volutes and projecting abacus
    for k in range(5):
     phi=-1.16+.58*k
     def petal(t,w):
      return at(x1+.245*sin(phi)*t+w*cos(phi),.29+.13*sin(t*pi)+.018*k,z+2.07+.52*cos(phi*.66)*t-w*sin(phi))
     for j0 in range(4):
      u0=j0*.25;u1=u0+.25
      for sd in [-1,1]:
       face('plaster',petal(u0,0),petal(u0,sd*(.011+.052*sin(pi*u0))),petal(u1,sd*(.011+.052*sin(pi*u1))),petal(u1,0))
    for sd in [-1,1]:
     def curl(t):return at(x1+sd*(.17+.124*(1-.08*t)*cos(t)),.395,z+2.36+.146*(1-.08*t)*sin(t))
     for tt in np.arange(0,7,.55):bar('cream',curl(tt),curl(tt+.55),.034)
    for k in range(4):row('plaster',x1,.275,z+1.98-.146*k,.272-.046*k,.21,.14)
  bay(at,row,x,18.56,1.14,1.42,True,-.19)
  row('plaster',x,-.86,19.3,1.98,1.31,1.9)
  row('gun',x,.041,19.27,1.04,.08,1.42)
  arch('pitch',at,x,.13,19.96,0,.528)
  arch('cream',at,x,.21,19.95,.56,.19)
  for s in [-1,1]:row('plaster',x+s*.64,.076,19.13,.157,.32,1.5)
  if j>7:flute(at,x-1.86,.34,.23,5.83,.28)
 for start,end in [(0,28.94),(30.2,42),(43,57)]:
  x=(start+end)*.5;w=end-start;row('plaster',x,.88,6.45,w,1.97,.33);rail(at,row,x,1.74,6.65,w,True)
  for s in np.arange(start,end,.89):
   for j in range(3):row('plaster',s,1.62-.19*j,6.14-.18*j,.177,.41,.21)
 for x in [3.75,29.92,48.58]:
  # Square cornice below fluted octagonal roof
  row('slate',x,-3.07,19.91,6.55,5.33,3.33)
  for z,r in [(20.7,3.65),(21.2,3.74),(21.44,3.57)]:cyl('slate',at(x,-2.84,z),r,.42,96)
  cupola(at(x,-2.84,21.8),3.54,3.97,'slate','iron')
  for j in range(15):
   t=j*pi/14;u=x+1.65*cos(t);v=18.58+2.15*sin(t)
   row('plaster',u,1.,v,.21,.32,.19)
  arch('paving',at,x,1.,18.74,0,1.28,1.44)
  arch('plaster',at,x,1.12,18.74,1.18,.16,1.44)
  arch('plaster',at,x,1.22,18.74,0,1.,1.5)
  for j in range(6):
   row('plaster',x,1.24,18.59+j*.208,2.08-j*.25,.247,.058)
  arch('plaster',at,x,.68,18.55,0,1.97,1.31);arch('cream',at,x,.786,18.55,1.86,.285,1.31)
  for j in range(-2,3):cyl('plaster',at(x+j*.36,.691,20.81-.16*abs(j)),.29,.98-.24*abs(j),8,.04)
  for s in [-1,1]:flute(at,x+s*1.52,.6,10.57,8.17,.23)
 # Curved northwest corner bay, five facets
 p=at(3.75,-2.4)
 for j in range(6):
  a1=angle+.465*j;o=p+3.35*vec(a1+pi/2);aa,rr=frame(o,a1)
  rr('wallB',0,-.36,8.1,1.87,.78,20.24)
  for z in [6.62,10.66,14.47]:bay(aa,rr,0,z,.92,2.41,False,.16)
  for z in [6.23,10.12,14.,17.7]:crown(aa,rr,0,z,1.74,.23)
 # Winter garden, with scalloped black-green metal surrounds
 for j in range(8):
  x=1.96+3.729*j
  row('mirror',x,2.29,2.89,3.72,.21,5.82)
  for u in np.arange(-1.79,1.8,.44):row('canopy',x+u,2.46,2.62,.057,.16,5.21)
  row('canopy',x-1.82,2.63,2.99,.235,.43,5.84)
  arch('canopy',at,x,2.7,3.91,1.72,.22,.66)
  row('green',x,2.62,5.7,3.77,.5,.52)
  for z in [.55,2.63,5.24,6.01]:row('canopy',x,2.7,z,3.78,.37,.16)
  for u in np.arange(-1.68,1.8,.32):
   h=.48+.57*(abs(u)/1.85)**2
   for k in range(4):
    row(['shade','warm','paving','creamstone'][k],x+u+k*.079,2.47,5.16-h*.5,.08,.056,h)
  for u in [-1.35,0,1.35]:
   cyl('plaster',at(x+u,4.21,.48),.47,.084,16)
   cyl('iron',at(x+u,4.21,0),.048,.48,9)
  face('cream',at(x-1.86,2.84,3.48),at(x+1.86,2.84,3.48),at(x+1.86,5.41,2.8),at(x-1.86,5.41,2.8))
  for k in np.arange(-1.8,1.8,.18):row('cream',x+k,5.4,2.7,.18,.04,.21+rand.random()*.04)
  bar('gun',at(x-1.83,2.64,1.47),at(x-1.83,5.4,2.83),.052)
 for j in range(11):
  x=2.3+j*2.34;row('paving',x,5.33,.6,2.27,.55,.43)
  for v in np.arange(-.93,1.,.31):garden(at(x+v,5.32,.78),.3,.57,31)
 for z in [5.33,5.52]:row('gold',15.12,2.89,z,29.61,.09,.07)
 # projecting arched entrance
 for j in range(23):
  def fan(t,r):return at(41.16+cos(t*pi/23)*r,.63+sin(t*pi/23)*r*.78,4.89-.09*r)
  face('pane',fan(j,.12),fan(j,6.43),fan(j+1,6.43),fan(j+1,.12));bar('gun',fan(j,0),fan(j,6.53),.092);bar('gun',fan(j,6.43),fan(j+1,6.43),.17)
 pass
hotel()
for i,k in enumerate(M):M[i]={'slate':'Roof','plaster':'Suite','cream':'Suite','wallB':'Suite','mirror':'GlassC','creamstone':'Chalk'}.get(k,k)
save('Palace')
v,f,m=loadmesh('Palace');V.extend(v);I.extend(f);M.extend(m)
at,row=frame((156.85,482.55,43.52),-.628)
for z in [.24,6.1,10.23,13.96,17.79,18.15]:
 for u,d,q in [(0,.22,.43),(.18,.085,.24),(.32,.12,.37)]:
  row('Suite',59.98,-12.18,z+u,.51+q,24.72+q,d)
  row('Suite',60.02,.0,z+u,.47+q,.49+q,d)
for i in range(5):row('Suite',59.77,-.174,2.21+3.54*i,.31,.74,3.55)
save('PalaceG')
v,f,m=loadmesh('SalleG1714')
at,row=frame((238,461,43.44),.913)
for k,t in zip(m,f):
 q=v[list(t)];p=q.mean(0)-at(0,0,0)
 x,y,z=p@vec(.913),p@vec(.913+pi/2),p[2]
 if k=='Chalk' and 1.2<y<1.69 and 15.12<z<16.4 and min(abs(abs(x)-6.28),abs(abs(x)-9.2))<.22:continue
 face(k,*q)
for s in (-1,1):
 for d in (-1,1):
  x=s*7.74+d*1.61
  row('Honey',x,1.173,15.63,.273,.248,2.31)
  row('Chalk',x,1.239,15.61,.145,.222,2.22)
  row('Chalk',x,1.196,16.78,.39,.356,.133)
  row('Chalk',x,1.165,14.42,.34,.269,.14)
 row('Chalk',s*2.34,1.006,15.102,.501,.691,.132)
save('SalleGG1714')
v,f,m=loadmesh('PalaceG');V.extend(v);I.extend(f);M.extend(m)
at,row=frame((156.85,482.55,43.52),-.628)
row('Suite',60.045,-.436,9.09,.53,1.22,17.59)
row('Suite',60.237,-.075,9.01,.235,.61,17.68)
row('Chalk',60.24,.096,9.01,.174,.33,17.59)
for z in [.24,6.1,10.23,13.96,17.79,18.15]:
 row('Suite',60.12,-.525,z+.17,.601,1.54,.331)
 row('Chalk',60.118,-.566,z+.298,.668,1.72,.126)
save('PalaceGA')
at,row=frame((156.85,482.55,43.52),-.628)
for x in (3.75,29.92,48.58):
 for r,w,y in [(1.42,.34,1.14),(1.62,.075,1.19),(1.73,.071,1.15),(1.45,.07,1.24)]:
  arch('Suite',at,x,y,18.58,r,w,1.303,N=96)
  for t0,t1 in zip(np.linspace(0,pi,97),np.linspace(0,pi,97)[1:]):
   for a in (r,r+w):
    face('Suite',*[at(x+cos(t)*a,d,18.58+sin(t)*a*1.303) for t,d in [(t0,y),(t1,y),(t1,.75),(t0,.75)]])
pass
save('ArcParis2')
v,f,m=loadmesh('PalaceGA')
for face0,mt in zip(f,m):
 p=v[list(face0)]
 if mt=='gold' and len(face0)==3 and p[:,0].mean()>189:continue
 face(mt,*p)
save('Palace2')
