# SPDX-License-Identifier: MIT
from commonG import *
s=open('facelift.py').read()
exec(s[s.index('from placenames'):s.index('wing([252.')])
wing([383.18,615.53],[368.85,614.61],14.5,9,3.32)
wing([369.07,614.71],[368.04,632.45],14.5,9,3.32)
wing([344.5,567.15],[367.85,560.6],17.6,5,3.43)
wing([329.5,581.65],[344.5,567.15],17.4,6)
wing([365.4,641.8],[339.,634.3],14.,7)
save('CornicheLink')
s=open('planted.py').read()
exec(s[s.index("s=open('bedJ"):s.index('# Connect')])
exec(s[s.index("uv=[]"):s.index("for i in range(524")].replace(",15)",",8)").replace("18,14,20","11,12,14"))
for i in range(6,906,5):
 for d in [3.055,3.37,3.65]:
  if (d>3.6 and i%4!=2) or (i%2==0 and d>3.3):continue
  plant(spot(i+.0 if False else i,d+rand.uniform(-.055,.07))-.022*up,rand.uniform(.196,.304),rand.randrange(3))
for i in range(1,20):
 for j in range(i):
  u,v=rand.random(),rand.random()
  p=center*(1-i/20)+(r[0,-1]*(1-(j+u)/i)+r[-1,-1]*(j+u)/i)*i/20
  plant(p-.018*up,rand.uniform(.218,.297),rand.randrange(3))
for i in range(750,912,5):
 for d in [.13,.45,.88,1.25]:
  plant(spot(i,d)-.011*up,rand.uniform(.152,.233),rand.randrange(3))
np.save(geom/'RosetteMid.npy',np.asarray(uv,dtype='f')[np.asarray(I)].reshape(-1,2))
save('RosetteMid')
