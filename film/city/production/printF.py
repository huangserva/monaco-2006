# SPDX-License-Identifier: MIT
from botanic import *
from PIL import Image,ImageFont,ImageDraw
extra=json.load(open(geom/'extra.json'))
from placenames import panel as sign
def form(m,p,t,rr,r):
 v=vec(r);w=vec(r+pi/2)
 rings=[]
 for z,a,b in rr:rings.append([p+up*z*t+v*a*cos(i*tau/10)+w*b*sin(i*tau/10) for i in range(10)])
 for a,b in zip(rings,rings[1:]):
  for i in range(10):face(m,a[i-1],a[i],b[i],b[i-1])
def figure(p,r):
 if np.linalg.norm(p[:2]-[181,526])<34 or rand.random()<.19:return
 t=rand.uniform(.844,1.075);r+=rand.uniform(-.46,.46)
 shirt=rand.choice(['gun','shade','foam','GPRed','cream','blue','canopy','slate','kerb','cream'])
 skin=rand.choice(['teak','paving','earth','warm'])
 form(shirt,p,t,[(.76,.156,.117),(.97,.145,.102),(1.26,.194,.141),(1.355,.224,.127),(1.396,.167,.105),(1.44,.07,.06)],r)
 form(skin,p,t,[(1.398,.061,.059),(1.493,.066,.065),(1.552,.087,.117),(1.648,.088,.103),(1.688,.048,.052)],r)
 form(rand.choice(['gun','earth','dark','GPRed','cream']),p,t,[(1.598,.093,.116),(1.671,.094,.102),(1.71,.068,.078),(1.727,.002,.002)],r)
 for k in [-1,1]:
  lower=p+k*vec(r)*.091
  form('gun',lower,t,[(0,.053,.057),(.4,.062,.074),(.82,.086,.099)],r)
  elbow=p+k*.243*vec(r)+up*1.09*t
  bar(shirt,p+k*vec(r)*.18+up*1.336*t,elbow,.099)
  bar(skin,elbow,elbow+vec(r+1.57)*.181+up*rand.uniform(-.13,.185),.068)
exec("for i in range(ix(1087)"+open("place.py").read().split("for i in range(ix(1087)")[1].split("for j in range(14)")[0])
exec("for i in range(ix(1089)"+open("finalmeet.py").read().split("for i in range(ix(1089)")[1].split("save('Enceinte')")[0])
(geom/'extra.json').write_text(json.dumps(extra))
c=np.array([201.,499.,43.95])
exec("def flowerbed("+open('finalbed.py').read().split('def flowerbed(')[1].split('for j in range(98)')[0])
flowerbed(c,1.37,.34,560)
for i in range(26):flowerbed(c+vec(i*tau/26)*2.42,.32,.157,64)
exec("def lamps(p):"+open("place.py").read().split("def lamps(p):")[1].split("for i in range(ix(1087)")[0])
for i in range(ix(1145.5),ix(1183),12):
 j=i+12;p=road(i,-W[i]+.155,.604);q=road(j,-W[j]+.155,.604)
 k=(i-ix(1145.5))//12
 label=['MONTE CARLO','MONTE CARLO','MONACO','MONACO','MONTE CARLO','MONTE CARLO','MONACO'][k]
 sign((p+q)/2,norm(p-q),label,math.dist(p,q)-.014,.535,'canopy' if k%3 else 'red','cream')
save('PromF')
