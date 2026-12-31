# SPDX-License-Identifier: MIT
from botanic import *
hour,minute=map(int,'17:14'.split(':'))
assert 0<=hour<24 and 0<=minute<60
dial='SalleE%02d%02d'%(hour,minute)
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
 for x in np.arange(-22.6,22.7,.63):row('cream',x,.37,13.27,.21,.36,.26)
 # Pair of front masonry turrets and pair of open bell towers set back on the roof
 for sg in [-1,1]:
  for u in range(9):
   x=sg*(10.2+1.47*u)
   row('creamstone',x,.43,13.89,.89,.46,.52)
   cyl('plaster',at(x,.41,14.21),.21,.49,8,.098)
  x=sg*7.74
  row('creamstone',x,-1.84,11.14,4.45,5.66,11.76)
  for z in [6.18,13.,13.82,16.86]:crown(at,row,x,z,4.8,1.06)
  for v in [-1,1]:flute(at,x+v*1.79,1.16,6.42,6.5,.21)
  for j in range(16):
   t=j*pi/8
   row('cream',x+.982*cos(t),1.35,15.34+.982*sin(t),.148,.24,.144)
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
 for j in range(19):
  t=j*pi/18
  row('plaster',2.48*cos(t),1.17,15.13+2.48*sin(t),.17,.4,.18)
 for s in [-1,1]:
  for j in range(5):
   row('plaster',s*(2.43+.55*j),.44,15.36-.27*j,.28,.65,.4)
 for j in range(10):row('cream',0,1.+j*.33,.48-j*.052,17.9,.42,.129)
 row('mirror',0,2.64,5.96,17.16,4.6,.18)
 for j in range(29):
  x=(j-14)*.61;row('gun',x,2.6,6.1,.051,4.66,.081)
  bar('canopy',at(x,.65,4.82),at(x,4.85,5.93),.062)
 for x in [-8,-4,4,8]:flute(at,x,4.62,.32,5.56,.11)
 sign(at(0,5.02,6.02),-vec(.913),'MONTE CARLO',16.97,.71,'canopy','gold')
casino()

for i,k in enumerate(M):M[i]={'creamstone':'Honey','plaster':'Chalk','cream':'Chalk','lemon':'Honey','mirror':'GlassC'}.get(k,k)
save(dial)
