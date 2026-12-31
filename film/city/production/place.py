# SPDX-License-Identifier: MIT
from botanic import *
c=np.array([201.,499.,43.95]);r=18.74
# stone terraces and drop to road
for i in range(ix(1067),ix(1160)):
 for d in [1,-1]:
  def v(j,w,h):return road(j,d*(W[j]+w),h)
  for m,u,w,z,t in [('paving',.16,1.,-.05,.09),('paving',1.,6,.09,.04),('paving',6.,13,.04,-.15)]:
   face(m,v(i,u,z),v(i+1,u,z),v(i+1,w,t),v(i,w,t))
cyl('paving',c-.9*up,19.4,.74,120);cyl('grass',c-.3*up,r,.284,120)
for j in range(2):
 for k in range(86):
  angle=k*.073
  def pet(m,ra,rb,z):face(m,c+up*z+vec(angle)*ra,c+up*z+vec(angle)*rb,c+up*z+vec(angle+.074)*rb,c+up*z+vec(angle+.074)*ra)
  if j==0:
   pet('plaster',18.46,18.67,.009)
   pet('forest',17.14,17.89,.04)
   if k%20<17:pet('petal',17.34,17.77,.075)
  else:
   if k%21<17:pet('straw' if k//21%2 else 'cream',8.1,8.85,.03)
for j in range(59):
 t=1.84+j*.032;q=c+vec(t)*17.52
 garden(q,.388,.27,31)
# fountain
for m,z,ra,h,r2 in [('cream',0,4.67,.4,4.53),('pool',.41,4.33,.05,4.33),('plaster',.47,.78,1.65,.39),('paving',1.84,.49,.54,2.),('pool',2.38,1.81,.045,1.81),('plaster',2.41,.55,.66,.25)]:cyl(m,c+up*z,ra,h,56,r2)
for i in range(38):
 u=vec(tau*i/38)
 def jet(t):return c+u*(.46+2.91*t)+up*(2.67+3.7*t-5.86*t*t)
 for k in range(10):bar('pane' if k%2 else 'foam',jet(.1*k),jet(.1*k+.092),.013)
def lamps(p):
 for z,ra,h,r2 in [(0,.22,.21,.23),(.21,.158,.92,.134),(1.13,.21,.28,.096),(1.41,.094,2.89,.068),(4.29,.127,.4,.1)]:cyl('canopy',p+up*z,ra,h,12,r2)
 for j in range(5):
  t=j*pi/2;q=p+vec(t)*.7+up*4.13 if j<4 else p+4.68*up
  bar('canopy',p+3.61*up,q,.059)
  for z,ra,h,r2,m in [(0,.126,.11,.164,'canopy'),(.11,.17,.46,.234,'light'),(.57,.277,.185,.082,'canopy'),(.76,.066,.186,.02,'bronze')]:cyl(m,q+up*z,ra,h,6,r2)
  for l in range(6):bar('canopy',q+.11*up+.18*vec(l*tau/6),q+.57*up+.24*vec(l*tau/6),.021)
for t in [.4,1.52,2.75,4.75,5.73]:lamps(c+vec(t)*15.85)
for i in range(ix(1087),ix(1146),13):
 j=i+13;p=road(i,-W[i]+.17,.85);q=road(j,-W[j]+.17,.85)
 sign((p+q)/2,norm(p-q),['MONACO','MONACO','MONTE CARLO','MONACO','MONTE CARLO','MONACO','MONTE CARLO','MONACO','MONACO','MONTE CARLO'][((i-ix(1087))//13)%10],math.dist(p,q)+.01,.74,'canopy' if i%3 else 'red','cream')
for i in range(ix(1089),ix(1130),11):
 j=i+11;p=road(i,W[i]-.11,.93);q=road(j,W[j]-.11,.93)
 sign((p+q)/2,norm(q-p),['MONTE CARLO','MONACO','MONTE CARLO','MONACO','MONACO'][(i//11)%5],math.dist(p,q),.64,'red' if i%3 else 'canopy','cream')
for j in range(14):
 p=c+vec(3.08+.125*j)*8.8
 garden(p,.59,.38,114)
for t in [1.32,1.57,2.71,3.24,3.98,4.66]:
 p=c+vec(t)*13.23;garden(p,1.35,.74,281)
for j in range(130):
 i=ix(rand.uniform(1096,1146));x=rand.uniform(-4.4,3.43);w=rand.uniform(.009,.051)
 for k in range(i,i+rand.randrange(2,24)):
  if 1135.6<a[k]<1139 or abs(x)>W[k]-.95:continue
  x1=x+.018*sin(k*.055+j)
  face('grit' if j%3 else 'graphite',road(k,x1,.0012),road(k,x1+w,.0012),road(k+1,x1+w,.0012),road(k+1,x1,.0012))
save('PlaceK')
for i,(x,y,h,k) in enumerate([(193,487,5.16,.75),(214,508,7.53,1.02),(211,512,4.15,.64),(226,480,6.15,.72),(221,441,6,.83),(216,443,5.9,.83),(232,501,8,1.23)]):date((x,y,43.68),h,k,True)
for p in [(215,508),(193,487),(226,480),(231,502),(218,442)]:date((*p,43.68),2.63,.69)
save('PalmK')
