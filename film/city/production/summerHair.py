# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
from collections import Counter
import csv
rand.seed(73155)
evidence=[]
for shot,names in [(11,['SafeRed','Summer11']),(13,['FullP13','Summer13'])]:
 seats=np.loadtxt('inputs/counts%d.csv'%shot,delimiter=',')
 k=0;hist=Counter()
 for name in names:
  v,f,m=loadmesh(name);s=0
  while s<len(v):
   n=int(seats[k,5]);assert n in [480,560]
   if n==480:
    t=v[s+144:s+264].astype(float);bot=t[:24].mean(0);peak=t[-24:].mean(0)
    sc=(peak[2]-bot[2])/((1.638+1.66-1.35-1.423)*.5)
    assert .82<sc<1.06
    o=bot.copy();o[2]-=sc*1.3865
    axis=t[1]-o;axis[2]=0;axis/=np.linalg.norm(axis)
    back=np.cross(up,axis)
    assert np.linalg.norm(o[:2]-seats[k,:2])<.43
    shade=rand.choices(['dark','gun','teak','earth','iron','wood','wall'],[28,15,24,8,12,7,6])[0]
    hist[shade]+=1
    thick=rand.uniform(.96,1.17)
    layers=[]
    for j,(z,w,h) in enumerate([(1.482,.091,.109),(1.548,.101,.129),(1.614,.101,.119),(1.666,.081,.091),(1.69,.046,.052),(1.696,.001,.001)]):
     row=[]
     for a in np.arange(11)*tau/10:
      t0=max(0,-sin(a));lift=[.122,.068,.016,.0,.0,.0][j]*(t0**1.5)
      row.append(o+up*sc*(z+lift+(thick-1)*.132)+axis*w*cos(a)*thick+back*(h*sin(a)*thick+.009))
     layers.append(row)
    skin(shade,np.array(layers))
    evidence.append([shot,name,k,shade,*o.round(4)])
   else:hist['cap']+=1
   s+=n;k+=1
  assert s==len(v)
 assert k==len(seats)
 dd,jj=tree.query(np.array(V)[:,:2]);margin=min(dd-W[jj]);assert margin>.15
 print(shot,dict(hist),k,round(margin,4),flush=True)
 save('Coiffure%d'%shot)
