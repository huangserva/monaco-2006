# SPDX-License-Identifier: MIT
from botanic import *
from pathlib import Path
import shutil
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
s=open('place.py').read().split("save('PlaceK')")[1].split("save('PalmK')")[0];exec(s)
save('Canari')
