# SPDX-License-Identifier: MIT
from placenames import *
def figure(p,r):
 p=p+up*rand.uniform(-.06,.086)
 if np.linalg.norm(p[:2]-[183.82,528.88])<32:return
 k=rand.uniform(.87,1.09);shirt=rand.choice(['gun','foam','cream','kerb','GPRed','iron','foam','worn','dark','blue','canopy','wall','patina','shade'])
 for a in [1,-1]:
  q=p+a*.103*vec(r);bar('gun',q,q+up*k*.83,.157,.145)
 cyl(shirt,p+up*k*.73,.143,.54*k,7,.215)
 cyl(shirt,p+up*k*1.23,.216,.21*k,7,.12)
 cyl(rand.choice(['teak','paving','earth','warm']),p+up*k*1.45,.105,.202*k,10,.104)
 cyl(rand.choice(['kerb','foam','earth','gun','gun']),p+up*k*1.62,.115,.071*k,7,.078)
 for s in [-1,1]:
  tip=p+vec(r)*s*.21
  bar(shirt,tip+up*k*1.29,tip+up*k*rand.uniform(.85,1.16)+vec(r+pi/2)*.16,.103)
# spectators behind outer fence and on hotel terrace, never close
for i in range(ix(1089),ix(1129),5):
 j=i+5
 def q(k,z):return road(k,W[k]+.31,z)
 bar('iron',q(i,.1),q(i,3.02),.061)
 for h in [.87,2.95]:bar('iron',q(i,h),q(j,h),.045)
 for h in np.arange(.94,2.95,.12):bar('iron',q(i,h),q(j,h),.0048)
 for x in np.arange(.0,1,.043):
  p=q(i,.9)*(1-x)+q(j,.9)*x
  bar('iron',p,p+up*2.04,.0058)
 if i<ix(1107):
  for l in range(2):
   p=road(i,W[i]+1.11+l*.77,l*.355)
   bar('iron',p,road(j,W[j]+1.11+l*.77,l*.355),.84,.23)
   for k in range(4):figure(p+np.r_[T[i],0]*(k*.59+rand.random()*.11)+.12*up,atan2(*T[i][::-1]))
theta=-.628;at,row=frame((156.85,482.55,43.52),theta)
for j in range(7):
 x=1.96+3.729*j
 for k in range(12):
  xx=x-1.8+k*.3
  face('Suite' if k%2 else 'Chalk',at(xx,2.65,3.74),at(xx+.3,2.65,3.74),at(xx+.3,4.13,3.13),at(xx,4.13,3.13))
 row('Suite',x,4.13,3.09,3.6,.036,.145)
 for aa in [-1,1]:bar('iron',at(x+aa*1.7,2.58,2.72),at(x+aa*1.7,4.12,3.12),.045)
for i in range(32):
 x=rand.uniform(11.8,47)
 if 28.6<x<30.7:continue
 figure(at(x,rand.uniform(.79,1.46),6.7),theta)
at,row=frame((209,502,43.95),.398)
for x in [-2.9,2.9]:
 for y in [-.62,.62]:
  row('silver',x,y,1.43,.066,.065,2.86)
  for k in range(3):
   bar('iron',at(x,-.62,.94*k),at(x,.62,.94*(k+1)),.048)
   bar('iron',at(x,.62,.94*k),at(x,-.62,.94*(k+1)),.048)
for z in [.14,2.84]:row('iron',0,-.19,z,6.1,1.13,.091)
row('gun',0,.59,1.61,5.87,.12,2.39)
sign(at(0,.67,1.83),-vec(.398),'MONACO',5.61,1.2,'GPRed','cream')
sign(at(0,.67,.89),-vec(.398),'MONACO',5.61,.66,'cream','GPRed')
for k in range(11):
 for j in range(2):row('cream' if (j+k)%2 else 'gun',-2.55+k*.51,.698,2.47+j*.144,.51,.017,.144)
save('Enceinte')
