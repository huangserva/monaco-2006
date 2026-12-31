# SPDX-License-Identifier: MIT
from commonG import *
s=open('dialE.py').read().replace("dial='SalleE","dial='SalleG")
s=s.replace("for x in np.arange(-22.6,22.7,.63):row('cream',x,.37,13.27,.21,.36,.26)","row('creamstone',0,.247,13.27,46.6,.33,.28)\n for x in np.arange(-22.6,22.7,.245):row('cream',x,.43,13.27,.114,.129,.175)")
s=s.replace("for u in range(9):","row('creamstone',sg*16.08,.25,14.08,12.72,.46,.37)\n  row('plaster',sg*16.08,.31,14.34,12.81,.49,.17)\n  for u in range(0):")
s=s[:s.index("  for j in range(16):")]+"""  ring(at,x,15.32,[(.703,1.23),(.704,1.41),(.76,1.44),(.79,1.37),(.87,1.42),(.97,1.415),(1.01,1.5),(1.071,1.49),(1.117,1.09)],tau)
"""+s[s.index("  for j in range(6):\n   row('plaster',x,1.14"):]
s=s[:s.index(" for j in range(19):")]+""" ring(at,0,15.13,[(1.59,1.19),(1.67,1.30),(1.73,1.29),(1.78,1.17),(1.92,1.15),(1.98,1.21),(2.22,1.21),(2.27,1.29),(2.34,1.28),(2.41,1.37),(2.52,1.37),(2.58,1.31),(2.59,.29)],pi)
 for s in [-1,1]:
  face('creamstone',at(s*2.14,.88,14.04),at(s*5.51,.88,14.04),at(s*2.14,.88,15.84))
  for z,y,w,h in [(15.83,.76,.64,.19),(15.69,.74,.45,.105),(15.515,.705,.5,.178),(15.358,.72,.55,.086)]:
   bar('plaster',at(s*2.37,y,z),at(s*5.52,y,z-1.45),w,h)
  for j in range(17):
   t=j/17;bar('cream',at(s*(2.46+t*3.18),.88,15.52-t*1.45),at(s*(2.46+t*3.18),1.039,15.52-t*1.45),.086,.113)
"""+s[s.index(" for j in range(10):row('cream',0,1.+j"):]
def ring(at,x,z,profile,arc):
 pts=np.array([[at(x+r*cos(t),y,z+r*sin(t)) for r,y in profile] for t in np.linspace(0,arc,145)])
 skin('Chalk',pts)
exec(compile(s,'dial','exec'),globals())
# corner return behind the mouldings, dressed side wall
v,f,m=loadmesh('Palace');V.extend(v);I.extend(f);M.extend(m)
at,row=frame((156.85,482.55,43.52),-.628)
for z in [.24,6.1,10.23,13.96,17.79,18.15]:
 for u,d,q in [(0,.22,.43),(.18,.085,.24),(.32,.12,.37)]:
  row('Suite',59.98,-12.18,z+u,.51+q,24.72+q,d)
  row('Suite',60.02,.0,z+u,.47+q,.49+q,d)
for i in range(5):row('Suite',59.77,-.174,2.21+3.54*i,.31,.74,3.55)
save('PalaceG')
v,f,m=loadmesh('PromF')
for i,(t,k) in enumerate(zip(f,m)):
 if i<310 or i>=45644:continue
 face(k,*v[list(t)])
save('PromG')
banners('PrintGC',[(1087,1188,-1,.69,.718)])
