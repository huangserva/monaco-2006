# SPDX-License-Identifier: MIT
from geo import *
import re
from shapely.geometry import Point
coast=shapely.line_merge(shapely.MultiLineString([p for t,p in ways.values() if t.get('natural')=='coastline']))
p=np.array(max(coast.geoms,key=lambda x:x.length).coords)
if p[0,0]>p[-1,0]:p=p[::-1]
land=Polygon([*p, (5400,4000),(-3000,4000),(-3000,-2300)]).buffer(0)
print('land',len(p),land.contains(Point(0,0)),land.contains(Point(150,520)),flush=True)
shapely.prepare(land)
def level(q):
 q=np.array(q)
 d,i=tree.query(q);j=a[i];z=elev(q)
 shore=shapely.distance(land.boundary,shapely.points(q))
 z=np.minimum(z,2+np.maximum(0,shore-6)*.53)
 surf=np.clip((d-W[i]-1)/26,0,1)
 z=np.where((j>1720)&(j<2097),np.maximum(z,Z[i]+5.9),np.maximum(1.2,z)*surf+(Z[i]-.19)*(1-surf))
 z=np.where((q[:,0]>128)&(q[:,0]<258)&(q[:,1]>448)&(q[:,1]<569),np.minimum(z,42.6),z)
 z=np.where((q[:,0]>347)&(q[:,0]<404)&(q[:,1]>551)&(q[:,1]<578),np.minimum(z,20),z)
 return z
xx,yy=np.meshgrid(np.arange(-2450,2660,16),np.arange(-1690,2920,16))
q=np.stack([xx.ravel(),yy.ravel()],axis=1)
z=level(q);z[~shapely.contains_xy(land,*q.T)]=-3
np.savez(D/'terrain.npz',x=xx,y=yy,z=z.reshape(xx.shape))
# Triangular terrain, fine near the waterfront
from scipy.spatial import Delaunay
xx,yy=np.meshgrid(np.arange(-410,500,5),np.arange(-350,768,5))
q=np.unique(np.vstack([q, np.stack([xx.ravel(),yy.ravel()],axis=1),p,pts[::3]+L[::3]*(W[::3]+.4)[:,None],pts[::3]-L[::3]*(W[::3]+.4)[:,None]]),axis=0)
z=level(q)
z[~shapely.contains_xy(land.buffer(.2),*q.T)]=-2
d,i=tree.query(q);z=np.where((d<W[i]+1.7)&((a[i]<1725)|(a[i]>2094)),Z[i]-.41,z)
for (s,t),g in zip(shots,gs):
 k=ix((s+t)/2);mask=(abs(a[i]-a[k])<26)&(d<W[i]+3)
 z[mask]=Z[k]+(q[mask]-pts[k])@g-.44
p3=np.column_stack([q,z])
for tri in Delaunay(q).simplices:
 v=p3[tri];h=v[:,2]
 if max(h)<0:continue
 face(('rock' if max(h)-min(h)>8 else rand.choice(['pine','palm','earth'])) if min(h)>60 else ('concrete' if max(h)<48 else 'earth'),*v)
face('sea',(-3000,-4000,0),(5100,-4000,0),(5100,4000,0),(-3000,4000,0))
save('Earth')
build=[]
class Areas(o.SimpleHandler):
 def area(self,o):
  t=dict(o.tags)
  if 'building' not in t or t.get('building') in ('no','roof'):return
  for r in o.outer_rings():
   p=np.array(xy.transform(*zip(*[(n.lon,n.lat) for n in r]))).T
   b=Polygon(p).buffer(0).simplify(.45)
   if b.area<18 or b.geom_type!='Polygon':continue
   if max(abs(p.mean(0)))>2100:continue
   build.append((b,t,o.orig_id()))
Areas().apply_file(str(Path(__file__).resolve().parents[1]/'odbl/mc.osm.pbf'),locations=True)
za=level([b.centroid.coords[0] for b,t,k in build]);stats=Counter();data=[]
for n,((b,t,k),base) in enumerate(zip(build,za)):
 c=np.array(b.centroid.coords[0]);d,i=tree.query(c)
 def val(key):
  try:return float(re.search('[0-9.]+',t.get(key,'')).group())
  except:return None
 h=val('height');fl=val('building:levels')
 stats['height' if h else 'levels' if fl else 'estimate']+=1
 h=h or (fl or (rand.randint(4,9) if b.area>230 else rand.randint(2,5)))*3.16
 if k in [2093796,8280869,161769674,157719654]:
  base,h={2093796:(14,27),8280869:(42,28),161769674:(41,19),157719654:(41,12)}[k]
 data.append([k,list(b.exterior.coords),base,h])
 if k in [2093796,8280869,161769674,157719654]:continue
 if h<1:continue
 if len(I)>116000:save('Town'+str(n))
 if d<85 and not 1720<a[i]<2096 and shapely.distance(b,LineString(pts[max(i-65,0):i+65]))<W[i]+.15:
  b=b.difference(LineString(pts[max(i-65,0):i+65]).buffer(W[i]+.38))
  if b.geom_type!='Polygon' or b.area<18:continue
 wall=rand.choice(['cream','lime','lemon','blush','wall','warm','cream']);roof=rand.choice(['terra','tile','shade','concrete','cream'])
 top=base+h
 prism(b,base-8,top,wall,roof)
 if b.area>170:
  pt=b.representative_point();sz=min(6,pt.distance(b.boundary)*1.65)
  if sz>1:box('shade',(pt.x,pt.y,top+.48),(sz,sz*.78,.96))
 if max(abs(c))>1220:continue
 floor=max(1,int(fl or round(h/3.22)));height=h/floor
 for l,r in zip(b.exterior.coords,b.exterior.coords[1:]):
  length=math.dist(l,r)
  if length<4.6:continue
  normal=norm(np.subtract(r,l));tang=np.r_[normal,0];start=np.r_[l,base]
  out=np.r_[left(normal),0]*(1 if not b.exterior.is_ccw else -1)
  near=min(np.linalg.norm(c-pts[ix(s)]) for s,m in shots)<150
  if not near and out@(np.array([0.,0.,0.])-start)<0:continue
  count=max(1,int(length/(3.3 if near else 5.6)));dx=length/count
  balcony=rand.random()<.45
  for f in range(1,floor+1):
   z=start+up*((f-.8)*height)+out*.085
   if balcony and near:
    bar('cream',z+out*.34,z+tang*length+out*.34,.9,.17)
    bar('iron',z+out*.78+up*.86,z+tang*length+out*.78+up*.86,.055,.07)
   for j in range(count):
    pt=z+tang*dx*(j+.17)
    u=.62*dx*tang;v=.58*height*up
    face(rand.choice(['glass','pane','glass','dark']),pt,pt+u,pt+u+v,pt+v)
    if near:bar('lime',pt+u*.54,pt+u*.54+v,.14)
save('TownEnd')
print('buildings',len(data),stats,flush=True)
(D/'buildings.json').write_text(json.dumps([data,dict(stats),p.tolist()]))

