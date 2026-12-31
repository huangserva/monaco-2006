# SPDX-License-Identifier: MIT
from commonG import *
s=open('harborF.py').read()
s=s.replace("[:9]","[:39]").replace("if j in (7,8):","if j in (7,8) or (j>=14 and x< -195):").replace("save('FleetF')","save('FleetG')")
s=s.replace(" z0=1.98 if t==3 else 1.83",""" z0=1.98 if t==3 else 1.83
 if length<22:
  z0=[1.65,1.73,1.39,1.88,1.77,1.2][t]+.07
  if t==5:
   band(z0,5.45,1.94,.83,1.16,True)
   rod('silver',(1,0,z0+.57),(1,0,28),.18)
   rod('silver',(1,0,3.3),(-9,0,3.5),.17)
   for a in [-11,11]:rod('gun',(a,0,z0+.29),(1,0,27.9),.038)
   return
  if t in (0,2,4):
   band(z0,7.33,2.145,2.051,-.29,True)
   for side in [-1,1]:rod('silver',(-4,1.53*side,z0+2),(-5,side,z0+3.15),.16)
   rod('foam',(-5,-1,z0+3.15),(-5,1,z0+3.15),.229)
   rod('iron',(-5,0,z0+3.15),(-5,0,z0+4.95),.08)
   cyl('foam',at(-5,0,z0+3.23),.59*k,.36*k,18,.46*k)
   return""")
exec(s.split('\nfleet()\n')[0],globals(),globals())
fleet()
src=open('rivesE.py').read().split("json.dump(rows,open('checks/facadesE.json','w'),ensure_ascii=False)")[1].split("save('Hercule')")[0].replace('MouillageD','FleetG')
exec(src,globals(),globals())
hill()
span=json.load(open('../stands.json'))[4];at,row=frame(np.r_[span[3],2.05],span[2])
# Trim projecting slivers on the last stand to below the fascia.
q=np.asarray(V);loc=(q-np.r_[span[3],2.05])@np.column_stack((vec(span[2]),vec(span[2]+pi/2),up))
keep=(loc[:,0]>9.05)&(loc[:,0]<11)&(loc[:,1]>11.75)&(loc[:,1]<18.6)&(loc[:,2]>6)
q[keep]-=(loc[keep,0]-9.05)[:,None]*vec(span[2])
V[:]=list(q)
# Locate two exposed inclines by ray hits from the lens.
from scipy.interpolate import LinearNDInterpolator
v,f,m=loadmesh('SierraD');vs=np.unique(v[(v[:,0]>-394)&(v[:,0]<-142)&(v[:,1]>231)&(v[:,1]<402)&(v[:,2]>4)],axis=0)
zz=LinearNDInterpolator(vs[:,:2],vs[:,2]);trees=json.load(open('trees.json'))
for cx,cy in [(-315,323),(-221,322)]:
 for layer in range(3):
  line=[]
  for j in range(15):
   x=cx+2.8*(j-7);y=cy+10*(layer-1)+.21*(x-cx)
   z=float(zz(x,y))
   if not np.isfinite(z):continue
   p=np.r_[x,y,z-.65]
   if line:
    u=line[-1]
    face('StoneD',u,p,p+up*2.51,u+up*2.51)
    bar('Suite',u+up*2.51,p+up*2.51,.21)
   line.append(p)
   if j%3:trees['P'].append([rng.randint(1,4),x,y+1.31,z-.24,rng.randint(0,357),rng.uniform(.86,1.39)])
   bush(p+up*1.26,rng.uniform(1.77,2.81),rng.uniform(1.6,2.89))
json.dump(trees,open('trees.json','w'));save('HerculeG')
