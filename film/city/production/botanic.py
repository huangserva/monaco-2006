# SPDX-License-Identifier: MIT
from placenames import *
def date(p,h,scale=1.,fan=False):
 p=np.asarray(p);cap=p+h*up
 cyl('earth',p,scale*.25,h,18,scale*.158)
 for i in np.arange(0,h-.25,.16):
  cyl('wood' if rand.random()<.35 else 'earth',p+i*up,scale*(.27-i*.08/h),.13,9,scale*(.295-i*.08/h))
 cyl('earth',cap-.5*up,.2*scale,.65,10,.45*scale)
 for j in range(29 if not fan else 38):
  a=j*2.399+rand.uniform(-.2,.2);n=vec(a);s=vec(a+pi*.5);pitch=(j/(29 if not fan else 38))**1.4
  l=scale*rand.uniform(2.85,4.38)*(1-.5*pitch)
  def f(t):return cap+l*(n*t+(t*(.58+1.43*pitch)-t*t*(1.24-.59*pitch))*up)
  if fan:
   for b in range(4):bar('straw',f(.125*b),f(.125*(b+1)),.034*scale)
   q=f(.5)
   m=rand.choice(['forest','forest','palm','pine','palm','grass'])
   for k in range(-16,17):
    t=k/16.;v=n*(.4-.14*t*t)+s*.33*t
    rise=up*(.52*pitch-.21-.065*t*t)
    length=rand.uniform(.86,1.07);dr=rand.uniform(.21,.29)*(1.1-.5*pitch)
    def leaf(u):return q+l*((v+rise)*u*length-dr*up*u*u)
    for b in range(3):
     start=b/3.;end=(b+1)/3.
     w=.029*l*(.4 if b==0 else .32)
     face(m,leaf(start)-s*w,leaf(start)+s*w,leaf(end)+s*w*.63,leaf(end)-s*w*.63)
   continue
  for k in range(32):
   t=k/32;v=f(t);b=f(t+.03125);w=scale*(.019-.014*t)
   face('straw',v-s*w,b-s*w,b+s*w,v+s*w)
   if k<3:continue
   for side in [-1,1]:
    q=v+s*w*side;d=(b-v)*.56;reach=(n*rand.uniform(.3,.85)+s*side-up*rand.uniform(.2,.75))*l*.142*(sin(t*pi)**.65)
    e=q+reach*.55+.05*scale*up
    m=rand.choice(['forest','forest','palm','pine','straw','palm'])
    face(m,q,q+d,e+d*.75,e);face(m,e,e+d*.75,q+reach-.06*up)
def garden(p,r,ht,count):
 p=np.asarray(p)
 for i in range(count):
  a=rand.random()*tau;t=rand.random()**.5
  q=p+r*t*vec(a)+up*ht*(1-.63*t**3)*rand.uniform(.67,1.1)
  for k in range(6):
   d=vec(k*1.05+a);e=vec(k*1.05+1.57+a);v=q+d*.105+up*rand.uniform(-.035,.09)
   m=rand.choice(['leaf','grass','palm','forest','pine','forest'] if i%9 else ['petal','cream','petal'])
   face(m,q,q+.042*d+.032*e+.04*up,v,q+.042*d-.032*e+.04*up)
