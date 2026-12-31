# SPDX-License-Identifier: MIT
from geo import *
rng=rand.Random(629)
def loadmesh(s):return pickle.load(open(geom/(s+'.pkl'),'rb'))
# Use the same indexed, moored hulls without re-seeding or rounding their positions.
def bridge(cx,cy,length,yaw,t):
 d=vec(yaw);n=vec(yaw+pi/2);o=np.r_[cx,cy,0];k=length/24
 def at(x,y,z):return o+(x*d+y*n+z*up)*k
 def rod(m,a,b,r=.043):bar(m,at(*a),at(*b),r*k)
 def band(z0,length0,w,h,start,light=False):
  prev=None;N=64
  levels=[(0,0,1,1,'foam'),(.21,-.024,.998,1,'foam'),(.28,-.16,.973,.989,'Inox'),(.77,-1.59,.91,.94,'BridgeF' if not light else 'WheelhouseF'),(.803,-1.62,.915,.94,'Smoke'),(.835,-1.62,.96,.974,'cream'),(.91,-1.53,1.013,1.046,'foam'),(1,-1.52,.91,.95,'foam')]
  for b,shift,longi,beam,m in levels:
   ring=[]
   for i in range(N):
    t0=i*tau/N
    x=math.copysign(abs(cos(t0))**.69,cos(t0));y=math.copysign(abs(sin(t0))**.69,sin(t0))
    ring.append(at(start+shift+length0*longi*x,w*beam*y*(1-.075*x),z0+h*b+.13*x))
   if prev:
    for i in range(N):
     face(m,prev[i-1],prev[i],ring[i],ring[i-1])
     if b==.77 and i in [0,4,8,14,18,23,31,40,46,50,56,60]:bar('Inox',prev[i],ring[i],.048*k)
   prev=ring
  face('foam',*prev)
 z0=1.98 if t==3 else 1.83
 band(z0,7.77,2.21,1.73,-.3)
 if t==3:
  band(z0+1.68,5.29,1.961,1.49,-.99,True);top=z0+3.17;rad=-2.95
 else:
  band(z0+1.71,4.17,1.82,1.12,-.87);top=z0+2.83;rad=-3.68
 # Swept radar arch. Two raked legs carry a curved crossbeam; rounded radomes and whip aerials.
 for sg in [-1,1]:
  for j in range(6):
   point=lambda u:at(rad-.99*u,sg*(1.54-.34*u),top-.14+1.33*u)
   a,b=j/6,(j+1)/6
   face('foam',point(a),point(a)+d*k*(.97-.64*a),point(b)+d*k*(.97-.64*b),point(b))
   bar('foam',point(a),point(b),k*.168)
  rod('silver',(rad-.93,sg*1.2,top+1.19),(rad-1.08,sg*1.2,top+2.92),.037)
  if sg==1 or t==3:
   for i,(zz,r,rr) in enumerate([(0,.17,.29),(.11,.29,.32),(.24,.32,.27),(.35,.27,.13),(.41,.13,.01)]):
    cyl('foam',at(rad-.79,.764*sg,top+1.33+zz),r*k,k*[.11,.13,.11,.06,.024][i],18,rr*k)
 for j in range(14):
  v=lambda i:(rad-.83,-1.27+2.54*i/14,top+1.19+.117*sin(pi*i/14))
  rod('foam',v(j),v(j+1),.177)
 rod('silver',(rad-.8,0,top+1.21),(rad-1.67,0,top+(3.95 if t==3 else 2.76)),.074)
 rod('foam',(rad-1.26,-1,top+2.14),(rad-1.26,1,top+2.14),.112)
 if t==1:
  for sg in [-1,1]:
   rod('silver',(-.9,sg*1.1,top),(-1.76,sg*1.1,top+1.09),.083)
  for i in range(24):
   a=i*tau/24;b=(i+1)*tau/24
   y=lambda t:at(-2.25+2.97*cos(t),1.689*sin(t),top+.96+.193*cos(t))
   face('cream',y(a),y(b),at(-2.25,0,top+1.253))
def fleet():
 code=open('portD.py').read().split('def yacht')[1].split('occupied=')[0]
 exec('def yacht'+code,globals())
 exec('def hull'+code.split(' for j in range([1,2,1,2,2,1][typ]):')[0],globals())
 cuts=[];offset=0
 for j,(x,y,l,a,t) in enumerate(json.load(open('../berths.json'))[:9]):
  yacht(x,y,a,l,t);full=len(I);V.clear();I.clear();M.clear()
  if j in (7,8):
   hull(x,y,a,l,t);start=offset+len(I);V.clear();I.clear();M.clear()
   cuts.append((start,offset+full,(x,y,l,a,t)))
  offset+=full
 v,f,m=loadmesh('MouillageD')
 for i,(t,k) in enumerate(zip(f,m)):
  if any(a<=i<b for a,b,_ in cuts):continue
  face(k,*v[list(t)])
 for a,b,arg in cuts:
  print('bridge',a,b,arg,v[f[a][0]])
  assert np.linalg.norm(v[f[a][0],:2]-arg[:2])<17
  bridge(*arg)
 save('FleetF')
def hill():
 # Locate the original terrain triangles. Sample the piecewise planar surface under the trees and rock outcrops.
 from scipy.interpolate import LinearNDInterpolator
 v,f,m=loadmesh('SierraD');vs=np.unique(v[(v[:,0]>-374)&(v[:,0]<-270)&(v[:,1]>227)&(v[:,1]<380)&(v[:,2]>5)],axis=0)
 zz=LinearNDInterpolator(vs[:,:2],vs[:,2]);trees=json.load(open('initial-treesF.json'))
 for r in range(3):
  y=268+15.7*r
  def pos(i,offset=0):
   x=-320+i*1.72-r*4;u=y-.22*(x+312)+offset
   return np.r_[x,u,float(zz(x,u))]
  for i in range(13):
   p=pos(i);q=pos(i+1);wall='StoneD' if (i+r)%3 else 'Gravel'
   face(wall,p-up,q-up,q+up*1.86,p+up*1.86)
   bar('Suite',p+up*1.86,q+up*1.86,.235)
   bar('Smoke',p,p+up*1.86,.058)
   if i%3==0 or i in (0,12):continue
   a=pos(i,2.78+rng.uniform(-.36,.59))
   if np.isfinite(a).all():trees['P'].append([rng.randint(1,4),float(a[0]),float(a[1]),float(a[2]-.35),rng.randint(0,357),rng.uniform(.85,1.49)])
  for j in range(105):
   p=pos(rng.uniform(-1,13),rng.uniform(-8,-.2));radius=rng.uniform(.21,1.53)
   if not np.isfinite(p).all():continue
   ring=[p+vec(tau*a/8)*rng.uniform(.63,1.13)*radius-.51*up for a in range(8)]
   top=[p+.56*(a-p)+up*radius*rng.uniform(.57,1.32) for a in ring]
   m0=rng.choice(['rock','StoneD','Gravel','StoneD','Smoke','InoxRock'])
   for i in range(8):face(m0,ring[i-1],ring[i],top[i],top[i-1])
   face(m0,*top)
   if j%3==0:bush(p+.44*up,rng.uniform(.88,1.68),rng.uniform(.8,1.81))
 json.dump(trees,open('trees.json','w'))
def steel():
 s,side,angle,o,length,rows,_=json.load(open('../stands.json'))[4]
 at,row=frame(np.r_[o,2.05],angle);h=rows*.421+.5
 for i in np.arange(-8.9,9,1.48):
  row('silver',i,15.46,h-.146,.075,4.16,.135)
  bar('iron',at(i,13.76,h-.71),at(i,17.4,h-.15),.095)
  bar('iron',at(i,17.4,h-.15),at(i+1.43,13.76,h-.15),.065)
 for j in range(5):
  y=13.42+j*.9
  row('iron',0,y,h-.15,18.06,.082,.125)
  row('metal',9.035,y,h-.09,.147,.077,.31)
  bar('silver',at(9.08,y,h-.24),at(9.08,y+.84,h-.72),.058)
 for j in range(9):
  x=9.08;y=j*1.48
  bar('iron',at(x,y,.32+j*.69),at(x,y+1.48,.32+(j+1)*.69),.102)
  bar('silver',at(x,y,.29+j*.69),at(x,y,.05),.06)
def facades():
 v,f,m=loadmesh('Bordure')
 for t,k in zip(f,m):
  q=v[list(t)]
  if k not in ('mirror','pane','glass','dark','gun','shade') or len(t)!=4 or q[0,1]>420:
   face(k,*q);continue
  p,e,_,b=q;w=e-p;h=b-p;ln=np.linalg.norm(w)
  if abs(h[2])<.36 or ln<.77 or abs(w[2])>.05:face(k,*q);continue
  u=w/ln;front=np.cross(u,up)
  if front@(np.r_[-226,7,3]-p)<0:front=-front
  at=lambda x,y,z:p+w*x+front*y+h*z
  if ln>5.2:
   n=max(2,round(ln/2.3))
   for j in range(n):
    a=j/n;c=(j+1)/n
    face(rng.choice(['RailF','RailF','ScreenF','AlloyF','Smoke']),at(a,0,0),at(c,0,0),at(c,0,1),at(a,0,1))
    bar('iron',at(a,.036,0),at(a,.036,1),.044)
    if rng.random()<.29:
     face(rng.choice(['SageF','EcruF','WallH','cream']),at(a+.17/n,.04,.29),at(c-.29/n,.04,.29),at(c-.29/n,.04,1.04),at(a+.17/n,.04,1.04))
   continue
  face(rng.choice(['Smoke','WheelhouseF','ScreenF','GlassC','RailF','ShadeF','AlloyF']),*q)
  if h[2]<1:continue
  bar('shade',at(.5,.03,.0),at(.5,.03,1),.052)
  if rng.random()<.79:
   i=rng.uniform(.07,.91);rgba=rng.choice(['Suite','shade','Gravel','Smoke','SageF','EcruF','DoveF'])
   face(rgba,at(0,.065,i),at(1,.065,i),at(1,.065,1),at(0,.065,1))
   for z in np.arange(i+.058,1,.078):bar('DoveF',at(0,.076,z),at(1,.076,z),.023)
  if rng.random()<.47:
   w0=rng.uniform(.08,.39)
   for l,r in [(0,w0),(.917,1)]:
    face(rng.choice(['cream','shade','WallH','Riviera','DoveF']),at(l,.04,0),at(r,.04,0),at(r,.04,1),at(l,.04,1))
 save('BordureF')
fleet()
src=open('rivesE.py').read().split("json.dump(rows,open('checks/facadesE.json','w'),ensure_ascii=False)")[1].split("save('Hercule')")[0].replace('MouillageD','FleetF')
exec(src)
hill();steel();assert np.isfinite(np.asarray(V)).all()
save('HerculeF')
facades()
extra=json.load(open(geom/'extra.json'));extra.update(BridgeF='24383e',WheelhouseF='303b40',RailF='5d6361',ScreenF='444740',AlloyF='727673',ShadeF='50514a',InoxRock='807c6d',DoveF='958f81')
json.dump(extra,open(geom/'extra.json','w'))
