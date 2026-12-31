# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
# Inside face of the gallery curb and continuous dark plinth extending 45 cm below road
for i in range(ix(1788),ix(2180)):
 for side in (-1,1):
  def pt(k,u,z):return road(k,side*(W[k]+u),z)
  for m,a0,h0,a1,h1 in [('graphite',.20,-.51,.20,.204),('gun',.20,.204,1.35,.204),('graphite',-.02,-.045,4.36,-.045)]:
   face(m,pt(i,a0,h0),pt(i+1,a0,h0),pt(i+1,a1,h1),pt(i,a1,h1))
save('GalerieBase')
# The seaward end is open. The hotel has a return with recessed landings, not a city block.
at,row=frame([369,556,20.35],atan2(-2,22))
row('Riviera',-.43,-2.14,8.52,.73,5.61,17.11)
row('Suite',-.79,-1.73,8.61,.55,6.02,17.22)
for j in range(4):
 z=4.62+j*3.19
 row('ShadeC',-.44,1.322,z+1.57,.92,.12,2.12)
 row('Chalk',-.44,1.58,z+.32,1.25,.55,.312)
 for x in [-.99,.11]:row('Suite',x,1.44,z+1.57,.108,.34,2.96)
row('Chalk',-.47,-1.39,17.45,1.42,6.54,.33)
save('HotelEnd')
v,f,m=loadmesh('HorizonLink')
for k,t in zip(m,f):
 p=v[list(t)];x0,y0,z0=p.mean(0)
 if 360<x0<390 and 608<y0<658 and k not in ('earth','PineD','sea','merD','marina'):continue
 face(k,*p)
save('CapClean')
# Map 161733281, 8 storeys with recessed balconies. Undocumented details are approximations.
for k,v,z,h in json.load(open(D/'buildings.json'))[0]:
 if k!=161733281:continue
 b=shapely.orient_polygons(Polygon(v).buffer(-.12));prism(b,z-.6,z+h,'Suite','Riviera')
 for a0,a1 in zip(b.exterior.coords,b.exterior.coords[1:]):
  l=math.dist(a0,a1)
  if l<1.28:continue
  at,row=frame([*a0,z],atan2(*(np.subtract(a1,a0)[::-1])))
  for j in range(8):
   height=j*(h/8)
   row('Riviera',l/2,-.16,height,l,.75,.19)
   for i in range(max(round(l/3.49),1)):
    w=l/max(round(l/3.49),1);x=w*(i+.5)
    row(rand.choice(['RoomGHaze','ShadeC','RoomGSea','RoomGB']),x,-.132,height+1.55,w*.77,.066,2.48)
    row('Suite',x,-.21,height+1.52,.064,.135,2.52)
    if rand.random()>.65:row('RoomGShade',x+w*.193,-.195,height+1.47,.33*w,.027,2.33)
    for h0 in [.41,.73,1.03]:row('silver',x,-.46,height+h0,w,.05,.046)
    row('iron',x+.42*w,-.46,height+.51,.035,.043,1.05)
save('Residence')
