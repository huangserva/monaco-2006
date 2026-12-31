# SPDX-License-Identifier: MIT
from commonG import *
st=open('portFinal.py').read()
exec(st[st.index('def stand'):st.index('origin=(-237.55')])
def tent(p,r,s):
 at,row=frame(np.r_[p,2.025],r)
 for a in (-1,1):
  for b in (-1,1):row('silver',a*s,b*s,1.27,.059,.059,2.56)
 for j in range(4):
  a,b=[np.array([cos(k*pi/2+pi/4),sin(k*pi/2+pi/4)])*1.414*s for k in [j,j+1]]
  p,q=at(*a,2.55),at(*b,2.55)
  bar('GunBlue',p,q,.11,.28)
  face('foam',p,q,at(0,0,3.75))
 row('iron',0,0,.6,s*1.32,.86,1.21)
 row('silver',0,0,1.25,s*1.36,.89,.085)
def truck(p,r,j):
 at,row=frame(np.r_[p,2.01],r)
 c=['GunBlue','foam','iron','cream','GPRed'][j%5]
 row(c,.85,0,1.85,6.44,2.3,2.53)
 for a in (-1,1):
  row('silver',.85,1.155*a,1.,6.41,.028,.14);row('GunBlue',.85,1.156*a,2.42,6.4,.029,.22)
  for x in [-3,2.5,3.36]:bar('tire',at(x,.76*a,.48),at(x,1.21*a,.48),.77,.87);bar('silver',at(x,1.2*a,.48),at(x,1.235*a,.48),.34,.4)
 row('cream',-3.41,0,1.15,1.89,2.26,1.32);row('Smoke',-3.33,0,2.,1.74,2.24,.76);row('foam',-3.22,0,2.49,1.83,2.31,.24)
for x,y,r,n in [(-239,65,1.54,6),(-240,105,1.54,7),(-236,137,1.54,5),(-219,25,-.45,3),(-205,-21,-1.39,9),(-199,-63,-1.39,5),(-208,19,-1.46,5)]:
 for j in range(n):tent([x+cos(r)*4.44*j,y+sin(r)*4.44*j],r,2.06)
for j in range(0):truck([-247.4,58.9+j*4.07],.044,j)
for j in range(10):truck([-239.5+.14*j,-23.5-4.76*j],.1,j)
for a,b in [((-203,-16),(-207,31)),((-207,31),(-227,42)),((-227,42),(-233,121)),((-233,121),(-218,166)),((-190,-94),(-203,-16))]:
 a=np.r_[a,2.024];b=np.r_[b,2.024]
 bar('iron',a,b,.32,.19);bar('Suite',a-up*.38,b-up*.38,.31,.49)
 for x in np.linspace(.01,.99,int(np.linalg.norm(b-a)/3)):
  p=a+x*(b-a);cyl('iron',p,.109,.44,9,.15)
  bar('tire',p+X*.207-.23*up,p+X*.207-1.55*up,.24)
save('ServiceLink')
