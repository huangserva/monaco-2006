# SPDX-License-Identifier: MIT
from botanic import *
from pbr import scan
exec(open('printF.py').read().split('def form(')[0])
printed=sign
from placenames import sign
scan('Riviera','white_plaster_02',[211,194,165],.54,.34,.73,dim=1024)
extra.update(Agave='839878',Succulent='5f826c',Moss='62733a',OchreD='c3a275',Gravel='b0a48c',WallH='cdb79b',Evergreen='374c24',Fern='7c9632')
def succulent(p,a,l):
 for j in range(15):
  t=a+j*2.399;u=vec(t);s=vec(t+pi/2)
  y=j/15;h=l*(.25+.66*y);b=l*(1-y*.88)
  leaf=rand.choice(['Agave','Succulent','Moss','pine','Agave'])
  for k in range(3):
   def blade(t,side):return p+u*(b*t**1.46)+up*(h*t*(1.4-.4*t)-.011*abs(side))+s*(side*l*.127*sin(pi*t)**.62)
   for side in [-1,1]:face(leaf,blade(k/3,0),blade(k/3,side),blade((k+1)/3,side),blade((k+1)/3,0))
def vine(p,scale):
 a=rand.random()*tau
 for j in range(17):
  q=p+scale*(vec(a)*(.03*sin(j)) -up*(j*.039))
  u=vec(j*2.396+a);v=vec(j*2.396+a+pi/2)*.042*scale
  b=q+(u*.074-up*.066)*scale
  face(rand.choice(['Evergreen','Moss','Fern','forest','pine']),q,q+v+u*.038,b,q-v+u*.03)
src=open('hairpinC.py').read()
src=src.replace("'plaster'","'Riviera'").replace("['mirror','pitch','glass','mirror']","['GlassC','ShadeC','mirror','Smoke']").replace("['paving','shade','wallB']","['Drape','Sash','Veil']")
src=src.replace('   for h in [.27,1.14]',"""   if rand.random()<.28:
    row('wood',x-1.36,y-.09,z+.44,.88,.41,.36)
    for i0 in range(24):vine(at(x-1.7+i0*.033,y+.16,z+.706+rand.random()*.06),rand.uniform(.53,1.51))
   for h in [.27,1.14]""")
exec(src.split("for i in range(15):garden")[0].replace("   sign(road(i,-W[i]-.24,.97),-np.r_[T[i],0],'MONACO',3.8,.5,'gun','foam')","   pass"))
cyl('Gravel',c+.661*up,3.53,.024,80)
for i in range(142):
 d=rand.uniform(.08,3.21);ang=rand.uniform(0,tau)
 succulent(c+d*vec(ang)+up*.68,ang,rand.uniform(.145,.373))
for x,y,h,r in [(-1.17,1.19,1.25,.44),(.76,-.42,.83,.34),(1.09,1.33,.41,.265)]:
 date(c+x*X+y*Y+.65*up,h,r,False)
for j in range(28):
 p=c+vec(j*2.4)*rand.uniform(.28,3.1)+up*.68;garden(p,.19,.09,18)
for i in range(29):
 u=vec(i*2.38);p=c+u*rand.uniform(.31,3.13)+up*.683
 cyl(rand.choice(['stone' if False else 'earth','Gravel','WallH']),p,.12,.117,6,.071)
exec('for x,y in [(385,564)'+src.split('for x,y in [(385,564)')[1].split('for i in range(ix(1469)')[0])
for j in range(138):
 p=np.array([389.75+j*.126,557+j*.15,24.72]);vine(p,rand.uniform(.56,1.48))
for j,i in enumerate(range(ix(1452),ix(1505),9)):
 k=i+9
 p=road(i,-W[i]+.135,.648);q=road(k,-W[k]+.135,.648)
 printed((p+q)*.5,norm(p-q),['MONACO','MONTE CARLO','MONTE CARLO','MONACO'][j%4],math.dist(p,q)-.018,.719,'red' if j%3 else 'canopy','cream')
for i in range(ix(1450),ix(1513)):
 if i%5 in [0,1]:face('worn',road(i,-.048,.004),road(i,.048,.004),road(i+1,.048,.004),road(i+1,-.048,.004))
for k in range(3):
 d=3.81
 for j in range(9):
  a1=k*2.094+j*.065;a2=a1+.065
  face('GPRed',c+d*vec(a1),c+d*vec(a2),c+d*vec(a2)+up*.42,c+d*vec(a1)+up*.42)
(geom/'extra.json').write_text(json.dumps(extra))
save('FairD')
