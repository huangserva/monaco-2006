# SPDX-License-Identifier: MIT
from geo import *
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
