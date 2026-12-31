# SPDX-License-Identifier: MIT
from commonG import *

# Far stands around the bend on the city side. Do not duplicate spectators inside the supporting lattice.
st=open('portFinal.py').read()
exec(st.split('origin=(-237.55')[0].replace('s<2750','s<2600'),globals(),globals())
for s0 in np.arange(2603,2666,12.):
 i=ix(s0+6);p0=road(i,-W[i]-1.65)[:2];ang=atan2(*T[i][::-1])+pi
 stand(p0,ang,11.55,13,False);seats(p0,ang,11.55,13)
 at,row=frame([*p0,2.05],ang)
 for x in np.arange(-5.7,5.77,1.88):row('iron',x,-.54,1.1,.044,.044,1.14)
 row('silver',0,-.54,1.69,11.55,.059,.061)
 row('AlloyF',0,-.53,.74,11.55,.06,1.03)
# Off-circuit tents.
angle=.29
s='for j in range(2):\n x=-230.6'+st.split('for j in range(2):\n x=-230.6')[1].split('at,row=frame(np.r_[origin,2.05]')[0]
exec(s.replace('x=-230.6+3.88*j;y=47.7+1.173*j','x=-239.3+3.88*j;y=85.+1.173*j'),globals(),globals())
exec(open('scrimG.py').read().split('# masthead fittings')[1].split('\n',1)[1].split("save('VirageGA')")[0],globals(),globals())
save('QuaiJ')
s=open('jettyH.py').read().split("st=open('portFinal")[0]
s=s.replace('i1=len(I)','i1=len(I)').replace("i0=len(I);bank(2653,2743,1,17,5,True);i1=len(I)","i0=len(I);bank(2653,2743,1,17,5,True)").replace('exec(src,globals(),globals())',"""exec(src.replace("bank(2603,2650,1,13,4,False)","bank(2603,2650,1,13,4,False);i1=len(I)"),globals(),globals())""")
s=s.replace("if k=='PineD':","if k=='concrete' and p[0,1]>220:k='RockH'\n if k=='PineD':")
s=s.replace("save('MarinaH')","")
exec(s,globals(),globals())
# Fill the previously occluded bank with terraces below the tree line, using terrain samples.
v,f,m=loadmesh('SierraD')
vs=np.unique(v[(v[:,0]>-378)&(v[:,0]<-185)&(v[:,1]>156)&(v[:,1]<374)],axis=0)
zz=LinearNDInterpolator(vs[:,:2],vs[:,2])
trees['P']=[o for o in trees['P'] if not (o[1]<-255 and o[2]<225)]
for y in (205,216,229,242,256,267,276):
 for j in range(15):
  x=-310+4.6*j;yy=y+rr.uniform(-2.4,2.4)
  z=float(zz(x,yy))
  if not np.isfinite(z):continue
  z=max(2,z)
  if y>252 and x>-269:continue
  if j%3 or y>225:trees['P'].append([rr.randint(1,4),x,yy,z-.43,rr.randrange(360),rr.uniform(.64,1.41)])
  if y in (216,229,242,256):
   p=np.array([x,yy-1.34,z-.02])
   box('StoneD',p-2*up,(5.21,3.12,5.4));box('Gravel',p+up*.73,(5.33,3.16,.14))
   if j%2==1:trees['P'].append([0,x,yy-1,z+.69,0,1.18])
# Quay service rail in front of far bleachers.
for j in range(18):
 x=-230.+.14*j;y=104.+2.22*j
 p=np.array([x,y,2.01]);q=p+np.r_[.14,2.22,0]
 for h in (1.,.53):bar('silver',p+h*up,q+h*up,.036)
 bar('iron',p,p+up,.06)
 if j%3==0:cyl('iron',p-.29*X,.134,.35,12)
json.dump(trees,open('trees.json','w'));save('MarinaJ')
