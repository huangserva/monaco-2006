# SPDX-License-Identifier: GPL-3.0-or-later
import bmesh
exec(open('plane.py').read().split('class Mesh:')[1].split('def limb')[0].join(['class Mesh:','']))
groups=[load(i) for i in (1,2,3,4)]
asphalt=surface("Wet asphalt",('15181d','45474a'),184,.285)
yellow=surface('Amber traffic paint',('976115','dfb447'),113,.45)
white=surface('Lane paint',('868683','e4e4dd'),190,.4)
steel=mat('Lacquered steel','3e464b',.39)
rail=mat('Rails','535959',.37)
stone=surface("Concrete coping",('555354','a19d92'),97,.49)
bed=surface("Damp earth",('192015','463626'),31,.9)
box((-31,-16,-.22),(206,24,.17),asphalt)
box((-31,-4.19,-.134),(206,.114,.004),yellow)
for j in range(3):
 for i in range(-2,18):box((-i*6.0,-7.56-j*3.52,-.133),(2.96,.14,.006),white,.002)
box((-31,-2.46,-.13),(206,3.12,.226),paver)
box((-31,5,-.19),(206,9.16,.334),paver)
box((-31,0,-.13),(206,1.75,.147),bed)
for i in range(-18,95):
 box((-i*1.02,-3.906,-.079),(1.015,.21,.175),stone,.009)
 box((-i*1.02,-.833,.013),(1.014,.115,.123),stone,.009)
for i in range(-18,75):
 for j in range(5):
  box(((-i+.5*(j%2))*.715,-3.515+j*.58,-.031),(.711,.575,.053),paver,.003)
xs=[0,-7.23,-15.28,-22.48,-30.41,-44.75,-52.14,-59.12,-66.77,-74.94,-82.13]
for i,x in enumerate(xs):
 k=[0,2,1,3,0,3,1,2,0,3,2][i]
 sc=[1,.936,1.06,.93,.947,1,.946,1,.98,1,.91][i]
 instance(groups[k],(x,0,0),[0,-.07,.092,-.061,.094,0,-.02,.04,0,.08,-.1][i],sc)
 pit(x)
 if k==2:
  for angle in (0,2.13,4.31):
   d=rad(angle);m=Mesh()
   tube(m,[V((x,0,0))+d*.64,V((x+.04,0,1.68))+d*.098],[.034,.03],8)
   m.flush("Tree stake",stake)
  m=Mesh();tube(m,[V((x+.04,0,1.605)),V((x+.04,0,1.72))],[.129,.129],20);m.flush("Tie",black)
for i in range(4):
 x=-11.1-i*22.5
 for z,w,d,h in [(4.87,.174,.174,9.9),(.18,.32,.32,.36),(9.84,.34,2.09,.127),(9.75,.205,1.94,.095)]:
  box((x,-3.53,z),(w,d,h),steel,.022)
 for s in [-1,1]:box((x,-3.53+s*.6,9.77),(.26,.76,.035),white,.009)
for i in range(-8,39):
 box((-i*2.4,5.7,.41),(.102,.101,1.19),steel,.012)
 for j in range(12):box((-i*2.4-.2*j,5.7,.44),(.028,.029,.89),rail)
for z in [.065,.885,1.05]:box((-28,5.7,z),(112,.065,.061),rail,.012)
box((-25,6.45,.155),(119,.98,.51),stone)
exec(open('hedge.py').read())
box((-35,29,-.28),(200,45,.24),bed)
def haze(name,c):
 m=mat(name,c);feed(bs,'Emission Color',c);feed(bs,'Emission Strength',.79);return m
towers=[haze('Mist',c) for c in ['a4a6a9','a2acb0','b0b7b9','969fa2']]
glass=haze('Glass','969fa4')
for j in range(19):
 x=U(-345,-255);y=-116+j*15;h=U(18,54);w=U(10,23)
 m=choice(towers);box((x,y,h*.5),(w,w,h),m)
 box((x,y,h),(w*.69,w*.8,5),m)
 for floor in range(1,int(h/3.5)):
  box((x+w/2,y,floor*3.5),(.08,w*.94,U(.76,1.55)),glass)
 for col in range(1,int(w/2)):
  box((x+w/2+.05,y-w/2+col*2,h*.5),(.08,.22,h),m)
o=cam((6.75,-8.67,1.135),(-9.26,-.18,3.47),21,3.8)
interior=mat('Dash','111617',.79)
def local(q,scale,angle):
 obj=box((0,0,0),scale,interior,.021);obj.parent=o;obj.location=q;obj.rotation_euler.z=angle
local((.0,-.492,-.91),(2.3,.176,.13),-.015)
local((.833,-.04,-.85),(.075,1.35,.13),.223)

box((-204,0,2.2),(22,340,5.5),towers[1])
for i in range(8):instance(groups[i%4],(-62-6.35*i,U(-29,-27),-.48),U(0,tau),U(.85,1.21))
exec(open('stats.py').read())
