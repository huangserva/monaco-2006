# SPDX-License-Identifier: MIT
from casinoC import *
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
 sign(at(40.97,4.87,4.51),-vec(angle),'MONACO',6.91,.62,'canopy','gold')
hotel()
for i,k in enumerate(M):M[i]={'slate':'Roof','plaster':'Suite','cream':'Suite','wallB':'Suite','mirror':'GlassC','creamstone':'Chalk'}.get(k,k)
save('Palace')
