# SPDX-License-Identifier: MIT
from geo import *
# Preserve DEM surface. Cut tunnel daylight cone. Add displacement to the distant hills.
p,faces,mat=pickle.load(open(geom/'Earth.pkl','rb'))
tri=np.array([t for t in faces if len(t)==3])
c=p[tri].mean(1)
v=np.array([-.891,-.454]);r=np.array([.454,-.891])
q=c[:,:2]-[237.2,307.6];d=q@v;l=q@r
for j,t in enumerate(tri):
 x,y,z=c[j]
 if (-98<d[j]<105 and -11<l[j]<89) or (345<x<437 and 543<y<620 and z>16):continue
 if -295<x<-145 and -93<y<220 and z>1.8:continue
 if -204<x<150 and -91<y<(193+.16*x):continue
 if 150<x<268 and 126<y<227 and z>1.25:continue
 m=mat[j] if z<61 else ['forest','forest','pine','straw','rock'][int(2+1.2*sin(.025*x)+1.1*sin(.047*y))]
 face(m,*p[t])
face('marina',(-3500,-4500,0),(8500,-4500,0),(8500,5100,0),(-3500,5100,0))
save('Coast')
# dense built fabric with balconies in viewsheds
data,stats,coast=json.load(open(D/'buildings.json'))
part=0
for k,v,z,h in data:
 if k==585654707:
  prism(Polygon(v),-.1,2.13,'concrete','paving')
  continue
 if k in [2093796,8280869,161769674,157719654,8269572,176722821] or h<1:continue
 b=Polygon(v);c=np.array(b.centroid.coords[0]);top=z+h
 d,i=tree.query(c)
 if d<85 and shapely.distance(b,LineString(pts[max(i-65,0):i+65]))<W[i]+.15:
  b=b.difference(LineString(pts[max(i-65,0):i+65]).buffer(W[i]+.38))
  if b.geom_type!='Polygon' or b.area<18:continue
 x,y=c
 wall=rand.choice(['wallB','cream','blush','plaster','warm','lemon','lime','wall']);roof=rand.choice(['tile','terra','shade','cement','cream'])
 prism(b,z-9,top,wall,roof)
 if np.linalg.norm(c)>1150:continue
 pt=b.representative_point();sz=min(7,pt.distance(b.boundary)*1.63)
 if sz>1.35:box('shade',(pt.x,pt.y,top+.72),(sz,sz*.78,1.44))
 floor=max(1,round(h/3.2));dy=h/floor
 for l,r in zip(b.exterior.coords,b.exterior.coords[1:]):
  length=math.dist(l,r)
  if length<3.8:continue
  n=norm(np.subtract(r,l));t=np.r_[n,0];out=np.r_[left(n),0]*(1 if not b.exterior.is_ccw else -1);o=np.r_[l,z]
  if out@(np.array([-153.,60.,0.])-o)<0 and out@(np.array([259.,329.,0.])-o)<0:continue
  bal=rand.random()<(.8 if y<400 else .52);near=np.linalg.norm(c)<640;count=max(1,int(length/(3.4 if near else 5.8)));dx=length/count
  for j in range(floor):
   a1=o+up*(dy*j+.18)+out*.07
   if bal:
    for w,u,f,g,m in [(.9,.9,.12,.93,'shade'),(.97,.97,.86,1.0,'cream'),(.97,.97,.01,.21,wall),(.0,1.03,.09,.1,'plaster')]:
     if not near and g<.22:continue
     p=a1+out*w+up*f;q=a1+out*u+up*g
     face(m,p,p+length*t,q+length*t,q)
   for step in range(count):
    p=a1+(step+.09)*t*dx;q=p+(.85 if bal else .53)*t*dx;v=up*(.8 if bal else .64)*dy
    face(rand.choice(['dark','mirror','pane','glass','gun']),p,q,q+v,p+v)
    if near and bal:face(wall,q,q+.98*out,q+.98*out+dy*up,q+dy*up)
 if len(I)>105000:save('Blocks'+str(part));part+=1
save('Blocks'+str(part))
