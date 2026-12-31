# SPDX-License-Identifier: MIT
from detail import *
def date(p,h,scale=1.,fan=False):
 root=np.array(p);cap=root+up*h;r=scale*(.256 if fan else .214)
 cyl('PhoenixBark',root-up*.06,r,h+.12,24,.77*r)
 for z in np.arange(.08,h-.23,.124):
  width=r*(1-.23*z/h)
  cyl('PhoenixLine',root+up*z,width+.003,.015,20,width+.008)
 cyl('PhoenixBark',cap-up*.36,r*.784,.46,20,r*1.58)
 for j in range(38 if fan else 27):
  a=j*2.399+rand.uniform(-.14,.14);n=vec(a);b=vec(a+pi/2)
  pitch=(j/(38 if fan else 27))**1.25
  length=scale*rand.uniform(3.53,4.46)*(1-.52*pitch)
  def f(t):return cap+length*(n*t*(1-.48*pitch*pitch)+up*((.58+1.31*pitch)*t-(1.24-.55*pitch)*t*t)+b*(.024*t*t*sin(a)))
  for k in range(39):
   t=k/39;v=f(t);w=f(t+1/39);h0=scale*(.022-.019*t)
   face('PhoenixRib',v-b*h0,w-b*h0*.91,w+b*h0*.91,v+b*h0)
   if k<4:continue
   for sign in (-1,1):
    o=v+b*h0*sign;tip=(n*rand.uniform(.36,.78)+b*sign-up*rand.uniform(.24,.69))*length*.151*sin(t*pi)**.62
    m=rand.choice(['PhoenixLeaf','PhoenixLeaf','PhoenixDeep','PhoenixMid','PhoenixMid','PhoenixDry' if j<5 else 'PhoenixLeaf'])
    span=(w-v)*.44
    ridge=up*scale*.069
    q=o+tip*.46+ridge;u=o+tip*.78+ridge*.41
    face(m,o-span*.43,o+span*.48,q+span*.94,q-span*.86)
    face(m,q-span*.86,q+span*.94,u+span*.52,u-span*.42)
    face(m,u-span*.42,u+span*.52,o+tip-up*.042*scale)
def garden(p,r,ht,count):
 p=np.asarray(p)
 for i in range(count):
  a=rand.random()*tau;t=rand.random()**.5
  q=p+r*t*vec(a)+up*ht*(1-.63*t**3)*rand.uniform(.67,1.1)
  for k in range(6):
   d=vec(k*1.05+a);e=vec(k*1.05+1.57+a);v=q+d*.105+up*rand.uniform(-.035,.09)
   m=rand.choice(['leaf','grass','palm','forest','pine','forest'] if i%9 else ['petal','cream','petal'])
   face(m,q,q+.042*d+.032*e+.04*up,v,q+.042*d-.032*e+.04*up)

def succulent(p,a,l):
 for j in range(15):
  t=a+j*2.399;u=vec(t);s=vec(t+pi/2)
  y=j/15;h=l*(.25+.66*y);b=l*(1-y*.88)
  leaf=rand.choice(['Agave','Succulent','Moss','pine','Agave'])
  for k in range(3):
   def blade(t,side):return p+u*(b*t**1.46)+up*(h*t*(1.4-.4*t)-.011*abs(side))+s*(side*l*.127*sin(pi*t)**.62)
   for side in [-1,1]:face(leaf,blade(k/3,0),blade(k/3,side),blade((k+1)/3,side),blade((k+1)/3,0))
def vine(p,scale):
 a=rand.random()*tau
 for j in range(17):
  q=p+scale*(vec(a)*(.03*sin(j)) -up*(j*.039))
  u=vec(j*2.396+a);v=vec(j*2.396+a+pi/2)*.042*scale
  b=q+(u*.074-up*.066)*scale
  face(rand.choice(['Evergreen','Moss','Fern','forest','pine']),q,q+v+u*.038,b,q-v+u*.03)
