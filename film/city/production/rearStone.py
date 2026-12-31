# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
for k,v,z,h in json.load(open(D/'buildings.json'))[0]:
 if k!=161733281:continue
 b=shapely.orient_polygons(Polygon(v).buffer(-.12))
 prism(b,2,z-.60,'StoneD','Suite')
 for a0,a1 in zip(b.exterior.coords,b.exterior.coords[1:]):
  le=math.dist(a0,a1)
  at,row=frame([*a0,z],atan2(*(np.subtract(a1,a0)[::-1])))
  for j in range(2):
   h=-.6-j*3
   row('Suite',le/2,-.24,h,le,.54,.27)
   for u in range(max(1,round(le/2.85))):
    w=le/max(1,round(le/2.85));x=w*(u+.5)
    row('ShadeC' if u%2 else 'Smoke',x,-.19,h-1.57,w*.82,.12,2.45)
    row('silver',x,-.272,h-1.54,.068,.092,2.42)
    row('blush',x-w*.46,-.24,h-1.57,w*.16,.276,2.92)
# Cover the DEM skirt behind the far building, outside the street width.
at,row=frame([351,666,11],.32)
for i in range(-7,8):
 x=i*3.45
 row('blush',x,0,4.4,3.47,2.51,19.7)
 for j in range(4):
  z=j*3.12+3.1
  row('Suite',x,-1.63,z,3.46,1.25,.238)
  row('ShadeC',x,-1.36,z+1.47,2.26,.29,2.47)
  for k in range(3):row('iron',x,-2.19,z+.42+.28*k,3.44,.042,.04)
for i in range(ix(1519),ix(1555)):
 for sg in (-1,1):
  def r(j,d):return road(j,sg*(W[j]+d),-.12)
  face('GravelH',r(i,0),r(i+1,0),r(i+1,15),r(i,15))
save('GaleriesRose')
