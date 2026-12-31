# SPDX-License-Identifier: MIT
# masthead fittings at the near moorings, radar aerials and navigation lights
for j,(x,y,l,angle,typ) in enumerate(json.load(open('../berths.json'))[:35]):
 if x>-200:continue
 at,row=frame([x,y,0],angle);s=l/24
 if typ==5:
  for z in [7.64,15.4]:row('silver',s,0,z*s,.061,s*6,.066)
  continue
 if typ not in (0,2,4):continue
 for v in (-1,1):
  p=at(-2.06*s,v*1.48*s,3.39*s);q=at(-3.06*s,v*1.37*s,5.15*s)
  bar('foam',p,q,.098)
  rod=at(-3.18*s,v*1.12*s,5.55*s)
  bar('silver',q,rod,.06)
  cyl('foam',rod,.164,.163,24,.123);cyl('foam',rod+up*.16,.123,.084,24,.044)
 row('cream',-3.18*s,0,5.49*s,.295,2.92*s,.082)
 row('AlloyF',-3.18*s,0,6.36*s,.024,.031,1.88*s)
 row('foam',-3.18*s,0,6.99*s,.137,1.81*s,.087)
save('VirageGA')
