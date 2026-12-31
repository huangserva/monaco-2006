# SPDX-License-Identifier: MIT
from botanic import *
from pbr import scan
exec(open('place.py').read().split("for j in range(2):")[0].replace("cyl('grass'","cyl('Lawn'"))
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
