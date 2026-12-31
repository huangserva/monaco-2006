# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
def roof(b,e):
 p=b[0];t=norm(b[1]-p);n=np.cross(up,t);r=atan2(t[1],t[0]);w=np.dot(e[1]-p,t)
 def loc(x,y,z):return p+t*x+n*y+up*z
 def row(k,x,y,z,dx,dy,dz):box(k,loc(x,y,z),(dx,dy,dz),r)
 row('SlateH',w/2,2,.43,w+.08,4,.99)
 row('SlateH',w/2,2,2.88,w-1.32,2.42,.16)
 for y,y1 in [(-.13,.77),(4.13,3.23)]:
  face('SlateH',loc(-.09,y,.84),loc(w+.09,y,.84),loc(w-.67,y1,2.96),loc(.67,y1,2.96))
  for j in np.arange(.86,w-.84,.55):
   bar('iron',loc(j,y,.84),loc(j,y1,2.96),.036)
  row('iron',w/2,y,.86,w+.2,.09,.10)
 for x,x1 in [(-.09,.67),(w+.09,w-.67)]:
  face('SlateH',loc(x,-.13,.84),loc(x,4.13,.84),loc(x1,3.23,2.96),loc(x1,.77,2.96))
 for x in np.linspace(w*.19,w*.81,3) if w>8 else []:
  row('Chalk',x,3.67,1.82,1.55,1.33,1.98)
  row('Smoke',x,4.38,1.89,1.29,.16,1.54)
  row('SlateH',x,3.73,2.86,1.82,1.72,.17)
  row('Chalk',x,4.47,1.91,.061,.08,1.58)
  row('Chalk',x,4.47,2.23,1.31,.08,.07)
  row('Chalk',x,4.41,1.08,1.74,.28,.11)
  row('iron',x,4.55,2.77,1.82,.12,.11)
for name,out in [('DescentV','ZincRue'),('EndRoadN','ZincFin'),('RetourLink','ZincAngle')]:
 v,f,m=loadmesh(name);i=0;count=0
 while i<len(f):
  if m[i]=='slate':
   first=v[list(f[i+1])]
   while i<len(f) and m[i]=='slate':
    assert len(f[i+28])==10
    last=v[list(f[i+1])];i+=29;count+=1
   roof(first-up*4,last-up*4)
  else:
   face('Smoke' if m[i]=='pane' else m[i],*v[list(f[i])]);i+=1
 assert count*17==m.count('slate')
 save(out)
