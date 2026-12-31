# SPDX-License-Identifier: MIT
from geo import *
v,fac,mat=pickle.load(open(geom/'FairF.pkl','rb'))
for t,k in zip(fac,mat):
 p=v[list(t)];x,y,z=p[0]
 if k in ['tire','graphite','wallB']:continue
 if k in ('leaf','grass','palm','forest','pine','petal','cream') and z<25 and np.linalg.norm(p[0,:2]-[372,588])>5 and len(t)==4 and .06<np.linalg.norm(p[2]-p[0])<.16:continue
 if k.startswith(('Banner','panel')) and 578<y<592:continue
 face(k,*p)
# Retain continuous closed service core. Recesses, horizontal reveals and lounge glazing on return.
b=Polygon(next(p for k,p,z,h in json.load(open(D/'buildings.json'))[0] if k==2093796)).buffer(-3.95)
b=shapely.orient_polygons(b)
for a1,b1 in zip(b.exterior.coords,list(b.exterior.coords)[1:]):
 v=np.subtract(b1,a1);l=np.linalg.norm(v);at,row=frame(np.r_[a1,0],atan2(v[1],v[0]))
 row('Riviera',l*.5,.125,19.675,l,.25,37.35)
 if l<1.5:continue
 for z in [20.35,24.71,28.05,31.39,34.73]:
  row('Suite',l*.5,-.16,z,l,.32,.21)
  n=math.ceil(l/3.46)
  for j in range(n):
   row('Smoke',(j+.5)*l/n,-.05,z+1.55,l/n*.81,.1,2.3)
   row('silver',(j+.5)*l/n,-.15,z+1.55,.046,.12,2.3)
   for h in [.45,1.09]:row('gun',(j+.5)*l/n,-.33,z+h,l/n,.054,.048)
# Moulded walls. arc-length parameter along outside face
path=np.array([road(i,-W[i]-.48,-.08) for i in range(ix(1452),ix(1506))]);length=np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
prof=[(.173,0),(.257,0),(.293,.012),(.309,.034),(.317,.055),(.317,.083),(.308,.087),(.308,.095),(.317,.099),(.317,.136),(.308,.14),(.308,.148),(.317,.152),(.317,.177),(.31,.195),(.293,.215),(.248,.224),(.184,.22),(.173,.207),(.173,0)]
angles=np.linspace(0,2*pi,29)
lut=np.stack([np.c_[r*np.cos(angles),r*np.sin(angles),np.full(len(angles),z)] for r,z in prof])
for j,d in enumerate(np.arange(.29,length[-1],.642)):
 p=np.array([np.interp(d,length,q) for q in path.T])
 for i in range(5):
  ring=p+up*(.224*i)+lut;k=rand.choice(['graphite','tire','graphite'])
  for l in range(len(prof)-1):
   for a1 in range(28):face(k if l not in (6,10,18) else 'dark',ring[l,a1],ring[l,a1+1],ring[l+1,a1+1],ring[l+1,a1])
 if j%10>1:continue
 o=p+vec(atan2(*(p-[372,588,20])[1::-1]))*.72+up*.61
 cyl('earth',o,.32,.28,12)
 for l in range(32):
  a1=vec(l*2.4);b1=vec(l*2.4+pi/2);k=rand.choice(['Evergreen','pine','Fern','Moss'])
  h=rand.uniform(.28,.68);w=rand.uniform(.18,.42)
  def leaf(t):return o+a1*w*t*t+up*(.26+h*t*(1.67-.79*t))
  for u in range(7):
   def edge(u,i):
    t=u/7;r=sin(.01+3.12*t)**.65
    return leaf(t)+b1*(.044*cos(i*pi/2)*r)+up*.012*sin(i*pi/2)*r
   for i in range(4):face(k,edge(u,i),edge(u+1,i),edge(u+1,i+1),edge(u,i+1))
save('Epingle')
v,f,m=pickle.load(open(geom/'Corniche.pkl','rb'))
for t,k in zip(f,m):
 p=v[list(t)];x,y,z=p[0]
 if k in ['PineD','StoneD','HazeD'] or (x>1190 and y>850 and k!='merD'):continue
 if k=='concrete' and np.linalg.norm(p[0,:2]-[380,590])>145:continue
 face(k,*p)
# Continuous raster, no rejection along the low shoreline, one surface colour at distance
xx,yy=np.meshgrid(np.arange(850,22401,38),np.arange(-1700,16401,38))
q=np.c_[xx.ravel(),yy.ravel()];z=elev(q).reshape(xx.shape)
grid=np.dstack((xx,yy,np.maximum(-2,z-1.6)))
for i,j in zip(*np.where((z[:-1,:-1]>0)|(z[1:,1:]>0))):
 face('PineD',grid[i,j],grid[i,j+1],grid[i+1,j+1],grid[i+1,j])
save('CapMartin')
