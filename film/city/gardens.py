# SPDX-License-Identifier: MIT
from plants import *

c=np.array([201.,499.,43.95]);r=18.74
# stone terraces and drop to road
for i in range(ix(1067),ix(1160)):
 for d in [1,-1]:
  def v(j,w,h):return road(j,d*(W[j]+w),h)
  for m,u,w,z,t in [('paving',.16,1.,-.05,.09),('paving',1.,6,.09,.04),('paving',6.,13,.04,-.15)]:
   face(m,v(i,u,z),v(i+1,u,z),v(i+1,w,t),v(i,w,t))
cyl('paving',c-.9*up,19.4,.74,120);cyl('Lawn',c-.3*up,r,.284,120)
# Tapered tufts in a circular bed, with more detail on the camera side.
ncols=['Meadow','Blade','Tip','Hay']
extras=dict(Meadow='506d23',Blade='648429',Tip='799938',Hay='948345',Rose='cc2944',Bud='ecbd67',Grove='27451e',Shoot='487426',Lavender='ad86ad',Bloom='f2ece3')
rng=np.random.default_rng(832)
for j in range(68500):
 ang=rand.uniform(1.42,2.84) if j>26000 else rand.uniform(0,tau);u=vec(ang);rd=(rand.uniform(5,18.65) if j<35000 else rand.uniform(12.7,18.63))
 p=c+rd*u
 if p[1]<499 or p[0]>209:continue
 for i in range(4):
  a1=ang+2.39996*i+rand.uniform(-.54,.54)
  d1=vec(a1);t1=vec(a1+1.57)*rand.uniform(.0031,.0069)
  base=p-.019*up+.009*d1
  h=rand.uniform(.038,.063)
  v=base+up*h+d1*rand.uniform(.018,.069)
  mid=base*.49+v*.51+up*.009
  mat=rand.choices(ncols,[4,6,3,.54])[0]
  face(mat,base-t1,base+t1,mid+.72*t1,mid-.72*t1)
  face(mat,mid-.72*t1,mid+.72*t1,v)
save('Turf')
def flowerbed(p,r,h,count):
 cyl('Grove',p-up*.036,.84*r,.31*h,18,.65*r)
 for j in range(int(r*142)):
  t1=j*2.399
  b=p+vec(t1)*r*rand.uniform(.54,1.01)-up*.025
  v=vec(t1)*rand.uniform(.03,.115)+up*rand.uniform(.08,.64*h+.078)
  l=vec(t1+1.57)*.048
  face(rand.choice(['Shoot','Grove','Grove','Blade']),b,b+.51*v+l,b+v,b+.54*v-l)
 for i in range(count):
  a=rand.random()*tau;t=rand.random()**.5
  q=p+vec(a)*t*r
  top=q+up*h*(1-.5*t**3)*rand.uniform(.65,1.05)
  s=vec(a+.8)*.007
  face('Grove',q-s-up*.02,q+s-up*.02,top+s,top-s)
  for j in range(6):
   d=vec(a+2.399*j);e=vec(a+2.399*j+1.57)*.026
   b=top-up*(.025+.022*j);v=b+.107*d+up*.065
   m=rand.choice(['Grove','Shoot','Blade','Grove'])
   face(m,b,b+.045*d+e+.047*up,v,b+.041*d-e+.039*up)
  if i%2==1:
   for j in range(6):
    d=vec(a+j*1.047);e=vec(a+j*1.047+1.57)*.013
    b=top+up*.043
    face(['Rose','Rose','Bloom','Bud','Rose','Lavender','Rose'][i%7],b,b+.017*d+e+.022*up,b+.036*d+.02*up,b+.018*d-e+.025*up)
for j in range(98):
 t=1.43+j*.034;flowerbed(c+vec(t)*17.51,.38,.21,70)
for j in range(60):
 t=1.41+j*.044;flowerbed(c+vec(t)*(9.15+.59*sin(t*5)),.297,.176,41)
for t in [1.32,1.57,2.71,3.24,3.98,4.66]:
 flowerbed(c+vec(t)*13.23,.88,.43,231)
save('RoseC')

for i,(x,y,h,k) in enumerate([(193,487,5.16,.75),(214,508,7.53,1.02),(211,512,4.15,.64),(226,480,6.15,.72),(221,441,6,.83),(216,443,5.9,.83),(232,501,8,1.23)]):date((x,y,43.68),h,k,True)
for p in [(215,508),(193,487),(226,480),(231,502),(218,442)]:date((*p,43.68),2.63,.69)
save('Canari')
