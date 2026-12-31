# SPDX-License-Identifier: MIT
from commonG import *
from pathlib import Path
from scipy.spatial import cKDTree
import csv
st=open('portFinal.py').read()
exec(st[st.index('def stand'):st.index('origin=(-237.55')],globals())
spans=[(p,r,l,num) for sta,side,r,p,l,num,c in json.load(open('../stands.json')) if not (sta!=None and (2653<=sta<=2743 or sta>2885))]
for q in (0,1,2,3,4,5,7,8):
 o,r,le,num=spans[q];at,row=frame(np.r_[o,2.05],r)
 stand(o,r,le,num,False)
 for i in range(num):
  y=.83*i;h=.59+i*.421
  row('gun',0,y-.452,h-.18,le,.054,.413)
  row('silver',0,y-.42,h+.075,le,.068,.049)
  for sg in [-1,1]:
   x=sg*(le*.5+.038)
   row('iron',x,y,h/2,.1,.13,h+.08)
   if i%2==0:row('gun',x,y,h+.48,.066,.064,1.11)
   row('GunBlue',x,y,h-.312,.12,.83,.56)
   if i+1<num:bar('silver',at(x,y,h+1.01),at(x,y+.83,h+1.431),.072)
   if i%3==0 and i+3<num:
    bar('iron',at(x,y,.12),at(x,y+2.49,h+1.06),.108)
    bar('iron',at(x,y,h-.19),at(x,y+2.49,.12),.108)
    row('gun',x,y+1.245,.18,.12,2.49,.087)
  if i%2==0:row('iron',0,y,.12,le,.134,.142)
 for x in np.arange(-le*.5,le*.5,.78):
  row('iron',x,(num-1)*.83+.43,.96+num*.421,.053,.067,.91)
 row('metal',0,(num-1)*.83+.43,1.321+num*.421,le,.071,.062)
 row('GunBlue',0,-.525,.407,le,.089,.83)
 row('silver',0,-.525,.84,le,.078,.045)
 row('GunBlue',0,(num-1)*.83+.37,num*.421-.18,le,.15,1.16)
p=np.asarray(V);d,idx=tree.query(p[:,:2]);print('Stand clearance',min(d-W[idx]),len(p),flush=True)
save('RakeFinal')
# Keep original UV layout and remove coarse buildings north of detailed facades.
if (geom/'CornicheH.pkl').exists():
 v,f,m=loadmesh('CornicheH')
 
 keep=[(t,k) for t,k in zip(f,m) if v[list(t),1].max()<761]
 pickle.dump((v,*zip(*keep)),open(geom/'CornichePins.pkl','wb'),protocol=5)
