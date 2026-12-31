# SPDX-License-Identifier: MIT
from geo import *
v,f,m=pickle.load(open(geom/'FairD.pkl','rb'))
ctr=np.array([371.8,588.25,22.12])
sub=v-ctr;d=np.linalg.norm(sub[:,:2],axis=1)
sel=d<4.
# Continuous sloping bed, stone lip at ~0.65m above inside return.
v[sel,2]-=.46+.135*sub[sel,0]+.147*sub[sel,1]
for t,mat in zip(f,m):
 if mat=='auburn':continue
 if mat=='paving' and len(t)==4 and d[t[0]]>5 and min(d[list(t)])<6.4 and max(d[list(t)])>12:continue
 face(mat,*v[list(t)])
def pair(j):
 p=road(j,W[j]+.029,.113);u=norm((p-ctr)*[1,1,0]);s=ctr+3.667*u
 s[2]=21.58-.135*u[0]*3.667-.147*u[1]*3.667
 return p,s
for j in range(ix(1451),ix(1512)):
 a1,b=pair(j);c,d=pair(j+1)
 face('cement',a1,c,d,b)
 face('Riviera',b,d,d-up*2,b-up*2)
 face('paving',a1,c,c-up*1.4,a1-up*1.4)
for a1,b in [pair(ix(1451)),pair(ix(1512))]:face('cement',a1,b,b-up*2,a1-up*2)
save('FairE')
