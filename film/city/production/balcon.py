# SPDX-License-Identifier: MIT
from botanic import *
# The porte-cochere terminates against a broad sea-facing terrace.
at,row=frame((391,554,20.35),atan2(44,37))
row('Suite',53,3.2,-.224,13.38,8.5,.448)
row('Riviera',59.63,3.2,-9.7,.19,8.45,19.4)
row('Riviera',53,7.41,-9.7,13.25,.24,19.4)
row('Riviera',59.4,3.4,.26,.28,7.7,.51)
for j in range(12):
 row('iron',59.4,j*.61,.82,.046,.052,.75)
row('gun',59.4,3.46,1.16,.063,7.6,.07)
for i in range(14):
 p=at(58.9,i*.52,.31)
 garden(p,.43,.52,100)
 cyl('Evergreen',p,.29,.25,9)
# Metal sea rail returned behind flags
for j in range(29):
 p=np.array([390.5+j*.718,599.5,20.24])
 bar('silver',p,p+up*.95,.038)
 for z in [.32,.6,.95]:bar('iron',p+z*up,p+z*up+.72*X,.03)
for i in range(4):
 p=np.array([406.2+i*2.,596.84-i*1.4,20.18])
 cyl('Riviera',p,.58,.44,24,.66)
 date(p+.42*up,rand.uniform(1.15,2.1),.52)
for j in range(24):
 p=np.array([395.,596.01,20.68])+X*.4*j
 garden(p,.43,.42,67)
# Westerly wind, small swells outside the harbour
def s(x,y):
 z=.067+.016*sin(2.63*y+.32*x)+.028*sin(1.1*x+.5*y)+.009*sin(4.31*x-.71*y)
 return (x,y,z)
for i in range(178):
 x=452+i*2.8+.018*i*i;w=2.8+.018*(2*i+1)
 for j in range(156):
  y=570+j*2+.025*j*j;dy=2+.025*(2*j+1)
  face('merD',s(x,y),s(x+w,y),s(x+w,y+dy),s(x,y+dy))
v,f,m=pickle.load(open(geom/'Roquebrune.pkl','rb'))
for t,mat in zip(f,m):
 p=v[list(t)];x,y,z=p[0]
 if x>450 and y>680 and mat in ('straw','rock','forest','earth','pine','palm','concrete'):
  mat='PineD' if z>45 else 'HazeD'
 face(mat,*p)
save('Corniche')
