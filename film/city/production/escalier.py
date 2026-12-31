# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
v,f,m=loadmesh("CapClean")
for t,k in zip(f,m):
 if k=='earth' and v[t[0],1]<536:continue
 if k=='earth' and v[t[0],0]<325:continue
 face(k,*v[list(t)])
save("CapJ")
s=open('bankBase.py').read()
s=s[s.index('for k,v,z,h'):s.index("save('Residence')")]
s=s.replace("'Suite','Riviera'","'blush','Riviera'").replace("row('Riviera',l/2,-.16,height,l,.75,.19)","row('blue',l/2,-.34,height,l,1.11,.20)").replace("row('silver',x,-.46,height+h0,w,.05,.046)","row('blue',x,-.88,height+h0,w,.07,.069)").replace("row('iron',x+.42*w,-.46,height+.51,.035,.043,1.05)","row('blue',x+.42*w,-.88,height+.51,.049,.053,1.05)\n    row('pane',x,-.795,height+.55,w-.072,.043,.78)").replace("w*.77","w*.69")
exec(s,globals())
save('AzurRose')
# Sloping garden at the outside of the hairpin, x east y north. Exclude hotel corner.
at,row=frame([362.,571.35,21.79],-.36)
grove=[]
def top(x,y):return 1.38-.115*x+.54*y+.19*sin(x*.87+.41*y)+.26*sin(y*1.21+x*.36)
def bed(x,y):return at(x,-y,top(x,y))
for x in np.arange(-29,6,.48):
 for y in np.arange(0,22,.53):
  p=[bed(x+a,y+b) for a,b in [(0,0),(.48,0),(.48,.53),(0,.53)]]
  face('PineD' if y>9 else rand.choice(['StoneD','GravelH','GravelH','earth']),*p)
 for z in range(7):
  h=top(x,0);row('StoneD',x+.24,.012,h-z*.335-.175,.48,.68,.347)
 row('Chalk',x+.24,.13,h+.037,.534,.88,.118)
for x in np.arange(-28,5.5,2.9):
 for y in [3.4,7.8,13.6,17.6]:
  if abs(x+8.5)<1.4 or (x>2 and y<5):continue
  pos=bed(x+rand.random(),y+rand.random())-[0,0,.55]
  grove.append([rand.randint(1,4),*pos,rand.randrange(360),rand.uniform(.79,1.45)])
for x in np.arange(-27,5,.93):
 if abs(x+8.5)<1.4:continue
 pos=bed(x,1.04)
 grove.append([0,*pos,.36*180/pi,.67])
for i in range(53):
 y=.33*i;z=2.44+.182*i
 row('StoneD',-8.5,-y,z-1.41,2.91,.35,2.81)
 row('Suite',-8.5,-y,z,2.9,.35,.084)
 for x in [-9.9,-7.1]:
  if i%2==0:cyl('Chalk',at(x,-y,z+.46),.079,.966,14)
  if i>0:bar('Suite',at(x,-y,z+.97),at(x,-y+.33,z+.788),.145)
# prickly pear pads with curved surfaces and tapered edges
for x in np.arange(-25,5,1.25):
 if abs(x+8.5)<1.6:continue
 o=bed(x,.5)
 for k in range(6):
  a0=rand.uniform(0,tau);v0=vec(a0);n=vec(a0+pi/2);base=o+v0*.09
  for j in range(rand.randrange(2,5)):
   t0=rand.uniform(.08,.78);d=up*cos(t0)+v0*sin(t0);size=rand.uniform(.28,.52);u=np.linspace(0,pi,10)[:,None,None];ang=np.linspace(0,tau,14)[None,:,None]
   skin(rand.choice(['PineD','Shoot','Grove']),base+size*((.5-.5*np.cos(u))*d+np.sin(u)*(.265*n*np.cos(ang)+.094*np.cross(n,d)*np.sin(ang))))
   base=base+.86*size*d
save('Marches')
json.dump(grove,open('orangerie.json','w'))
