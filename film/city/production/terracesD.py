# SPDX-License-Identifier: MIT
from geo import *
# Manually matched street elevations from the 2006/07 harbour views. Ambiguous roofs remain estimates.
near={
 161880705:(17,'gallery'),94399684:(15,'gallery'),628296653:(14,'gallery'),94399603:(8,'tile'),262421146:(5,'tile'),1081601379:(7,'tile'),94399922:(10,'tile'),
 94400108:(6,'hip'),94399506:(5,'tile'),94399461:(3,'hip'),508221117:(4,'hip'),94399966:(7,'gallery'),507048725:(4,'tile'),94399535:(9,'gallery'),
 447008630:(8,'gallery'),447008628:(5,'terrace'),447008629:(5,'gallery'),447008627:(4,'terrace'),160004394:(7,'gallery'),176722820:(6,'terrace'),176722821:(5,'gallery'),
 176802610:(6,'tile'),488664268:(4,'tile'),94252425:(6,'terrace'),1086898677:(5,'hip'),94252399:(6,'terrace'),161775596:(3,'tile'),161775595:(4,'hip'),842194005:(6,'hip'),
 94399440:(24,'gallery'),94399978:(34,'tower'),94399651:(18,'gallery'),94399872:(21,'gallery')}
rows=[]
def rooftop(b,z,kind):
 c=b.representative_point();w=min(8.,c.distance(b.boundary))
 if kind in ('hip','tile') and w>1.33:
  inner=b.buffer(-min(.7*w,4.5),join_style=2)
  if not inner.is_empty and inner.geom_type=='Polygon':
   h=min(.62*w,3.1)
   for f in shapely.get_parts(shapely.constrained_delaunay_triangles(b.difference(inner))):
    face('slate',*[(x,y,z+(h if inner.boundary.distance(shapely.Point(x,y))<.01 else .02)) for x,y in list(f.exterior.coords)[:3]])
   prism(inner,z,z+h,'terra','tile')
   if w>3.8:box('plaster',(c.x,c.y,z+h+.42),(1.14,1.17,1.14))
   return
 if w>1.2:
  box('shade',(c.x,c.y,z+.76),(w,w*1.23,1.51))
  if kind=='tower':box('cream',(c.x,c.y,z+2.22),(w*2,w*1.41,1.23))
  for a1,a2 in zip(b.exterior.coords,b.exterior.coords[1:]):
   if math.dist(a1,a2)>2.4:bar('cream',(*a1,z+.19),(*a2,z+.19),.21,.42)
data,stats,coast=json.load(open(D/'buildings.json'))
parts=0
for k,v,z,h in data:
 if k==585654707:prism(Polygon(v),-.1,2.13,'concrete','paving');continue
 if k in [8269572] or h<1:continue
 b=Polygon(v);c=np.array(b.centroid.coords[0]);x,y=c
 if k in (128840977,128840980,320119396,585654718):prism(b,-.17,2.24,'iron','paving');continue
 if x< -850 or y< -225 or y>1670 or x>1600:continue
 if -297<x<-206 and -148<y<176:continue
 if k not in near and y>285 and (b.area<42 or (y>720 and b.area<96)):continue
 d,i=tree.query(c)
 if d<85 and shapely.distance(b,LineString(pts[max(i-65,0):i+65]))<W[i]+.15 and k!=176722821:
  b=b.difference(LineString(pts[max(i-65,0):i+65]).buffer(W[i]+.38))
  if b.geom_type!='Polygon' or b.area<18:continue
 if k==176722821:z=13
 if k in [94399440,94399651,94399872,94399978]:z=float(min(elev(np.array([x,y])+np.c_[np.cos(np.arange(0,6)),np.sin(np.arange(0,6))]*42)))
 if k in near:
  fl,style=near[k]
  rows.append([k,ways.get(k,({},))[0].get('name',''),round(x),round(y),round(z,1),fl,style])
 else:
  fl=max(1,min(9,round(h/3.18)));style=rand.choice(['hip','tile','tile','gallery','terrace'])
  if y>350:fl=min(fl,rand.randint(3,7))
  if b.area<92:fl=min(4,fl)
 if z>40 and k not in near:z=max(10,z-min(.39*fl*3.12,8))
 dy=3.08 if fl>10 else 3.24
 top=z+dy*fl
 wall=rand.choice(['wallB','cream','blush','plaster','warm','lemon','lime','wall'])
 prism(b,min(z-8,float(min(elev(np.array(b.exterior.coords))))-4),top,wall,'cream' if style not in ['hip','tile'] else 'slate')
 if y<880:rooftop(b,top,style)
 if y>780 or x>610:continue
 for l,r in zip(b.exterior.coords,b.exterior.coords[1:]):
  length=math.dist(l,r)
  if length<3.25:continue
  n=norm(np.subtract(r,l));t=np.r_[n,0];out=np.r_[left(n),0]*(1 if not b.exterior.is_ccw else -1);o=np.r_[l,z]
  if out@(np.array([-270.,-99.,0.])-o)<0:continue
  bal=style=='gallery' or style=='terrace' and length>8
  close=k in near or y<300
  count=max(1,int(length/(rand.uniform(2.54,4.1) if close else 4.52)));dx=length/count
  for j in range(fl):
   a1=o+up*(dy*j+.18)+out*.055
   if bal:
    depth=(1.27 if style=='gallery' else .83)
    p=a1+out*depth
    for m,z0,z1 in [('cream',-.12,.12),('glass',.13,.81),('cream',.82,.94)]:
     if m=='glass' and j%3==0:m='shade'
     face(m,p+up*z0,p+t*length+up*z0,p+t*length+up*z1,p+up*z1)
    face('plaster',a1,p,p+t*length,a1+t*length)
   for step in range(count):
    ratio=.83 if bal else .35 if style=='tile' else .54
    p=a1+(step+.5-ratio/2)*t*dx+up*(.05 if bal else .58);q=p+ratio*t*dx;u=up*(.75 if bal else .58)*dy
    face(rand.choice(['dark','mirror','pane','glass','gun','shade']),p,q,q+u,p+u)
    if close:
     if bal and step%2==0:face(wall,q,q+out*depth,q+out*depth+dy*up,q+dy*up)
     if not bal:face('cream',p+out*.2,q+out*.2,q+.2*out+up*.13,p+.2*out+up*.13)
save('CascadeD')
json.dump(rows,open('checks/facadesD.json','w'),ensure_ascii=False,indent=1);print('matched',len(rows))
# Preserve GLO-30 over the visible ridge. Add far extent where old terrain ended.
v,f,m=pickle.load(open(geom/'Coast.pkl','rb'))
for t,k in zip(f,m):
 if k=='marina':continue
 q=v[list(t)];x,y,z=q.mean(0)
 if y>1800 or x>1760:continue
 if z>80 and (x>850 or y>1400):q=q.copy();q[:,2]=elev(q[:,:2])
 face('ridge' if z>75 else 'rock' if z>14 else k,*q)
face('marina',(-8500,-8500,0),(10800,-8500,0),(10800,10800,0),(-8500,10800,0))
save('SierraD')
xx,yy=np.meshgrid(np.arange(-2900,9300,27.),np.arange(-500,8600,27.))
q=np.column_stack([xx.ravel(),yy.ravel()]);z=elev(q);n=xx.shape[1]
a0=np.arange(len(q));j=a0[((q[:,0]>1700)|(q[:,1]>1740))&(a0%n<n-1)&(a0<len(q)-n)&(z>1)]
tri=np.vstack([np.column_stack([j,j+1,j+n]),np.column_stack([j+n,j+1,j+n+1])])
pickle.dump((np.c_[q,z].astype('f'),tri,['ridge']*len(tri)),open(geom/'DistantD.pkl','wb'))
print('extended',len(tri))
