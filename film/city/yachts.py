# SPDX-License-Identifier: MIT
from detail import *
def bridge(cx,cy,length,yaw,t):
 d=vec(yaw);n=vec(yaw+pi/2);o=np.r_[cx,cy,0];k=length/24
 def at(x,y,z):return o+(x*d+y*n+z*up)*k
 def rod(m,a,b,r=.043):bar(m,at(*a),at(*b),r*k)
 def band(z0,length0,w,h,start,light=False):
  prev=None;N=64
  levels=[(0,0,1,1,'foam'),(.21,-.024,.998,1,'foam'),(.28,-.16,.973,.989,'Inox'),(.77,-1.59,.91,.94,'BridgeF' if not light else 'WheelhouseF'),(.803,-1.62,.915,.94,'Smoke'),(.835,-1.62,.96,.974,'cream'),(.91,-1.53,1.013,1.046,'foam'),(1,-1.52,.91,.95,'foam')]
  for b,shift,longi,beam,m in levels:
   ring=[]
   for i in range(N):
    t0=i*tau/N
    x=math.copysign(abs(cos(t0))**.69,cos(t0));y=math.copysign(abs(sin(t0))**.69,sin(t0))
    ring.append(at(start+shift+length0*longi*x,w*beam*y*(1-.075*x),z0+h*b+.13*x))
   if prev:
    for i in range(N):
     face(m,prev[i-1],prev[i],ring[i],ring[i-1])
     if b==.77 and i in [0,4,8,14,18,23,31,40,46,50,56,60]:bar('Inox',prev[i],ring[i],.048*k)
   prev=ring
  face('foam',*prev)
 z0=1.98 if t==3 else 1.83
 band(z0,7.77,2.21,1.73,-.3)
 if t==3:
  band(z0+1.68,5.29,1.961,1.49,-.99,True);top=z0+3.17;rad=-2.95
 else:
  band(z0+1.71,4.17,1.82,1.12,-.87);top=z0+2.83;rad=-3.68
 # Swept radar arch. Two raked legs carry a curved crossbeam; rounded radomes and whip aerials.
 for sg in [-1,1]:
  for j in range(6):
   point=lambda u:at(rad-.99*u,sg*(1.54-.34*u),top-.14+1.33*u)
   a,b=j/6,(j+1)/6
   face('foam',point(a),point(a)+d*k*(.97-.64*a),point(b)+d*k*(.97-.64*b),point(b))
   bar('foam',point(a),point(b),k*.168)
  rod('silver',(rad-.93,sg*1.2,top+1.19),(rad-1.08,sg*1.2,top+2.92),.037)
  if sg==1 or t==3:
   for i,(zz,r,rr) in enumerate([(0,.17,.29),(.11,.29,.32),(.24,.32,.27),(.35,.27,.13),(.41,.13,.01)]):
    cyl('foam',at(rad-.79,.764*sg,top+1.33+zz),r*k,k*[.11,.13,.11,.06,.024][i],18,rr*k)
 for j in range(14):
  v=lambda i:(rad-.83,-1.27+2.54*i/14,top+1.19+.117*sin(pi*i/14))
  rod('foam',v(j),v(j+1),.177)
 rod('silver',(rad-.8,0,top+1.21),(rad-1.67,0,top+(3.95 if t==3 else 2.76)),.074)
 rod('foam',(rad-1.26,-1,top+2.14),(rad-1.26,1,top+2.14),.112)
 if t==1:
  for sg in [-1,1]:
   rod('silver',(-.9,sg*1.1,top),(-1.76,sg*1.1,top+1.09),.083)
  for i in range(24):
   a=i*tau/24;b=(i+1)*tau/24
   y=lambda t:at(-2.25+2.97*cos(t),1.689*sin(t),top+.96+.193*cos(t))
   face('cream',y(a),y(b),at(-2.25,0,top+1.253))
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

def hull(cx,cy,yaw,length,typ):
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

for i,(x,y,length,yaw,kind) in enumerate(json.load(open(Path(__file__).with_name('berths.json')))):
 if i in (7,8):
  hull(x,y,yaw,length,kind);bridge(x,y,length,yaw,kind)
 else:yacht(x,y,yaw,length,kind)
save('Yachts')
