# SPDX-License-Identifier: MIT
from commonG import *
import sys
shot=sys.argv[1]
from sprint import mat
from placenames import sign
from pathlib import Path
import csv
st=open('portFinal.py').read()
exec(st[st.index('def figure'):st.index('def seats(')].replace('tau/10','tau/6').replace('range(10)','range(6)').replace('random()<.12','random()<.058'),globals())
exec(st[st.index('def stand'):st.index('origin=(-237.55')],globals())
# Existing coastal stands. Far blue seats are filled, any near bays get a close fitting fabric over the seating rake.
def blank(at,row,le,num,key):
 y0=-.56;y1=(num-1)*.83+.55
 def edge(x,y,a=.0):return at(x,y,1.54+.421*y/.83+a)
 for side in [-1,1]:
  x=side*(le/2+.02)
  face('GunBlue',at(x,y0,0),at(x,y1,0),edge(x,y1),edge(x,y0))
 for k in range(num):
  a=y0+(y1-y0)*k/num; b=y0+(y1-y0)*(k+1)/num
  face('GPRed' if k in [0,num-2] else 'Chalk' if k==num-1 else 'GunBlue',edge(-le/2,a),edge(le/2,a),edge(le/2,b),edge(-le/2,b))
 for j in range(3):
  x=-le/2+j*.82+.04
  face('Chalk' if j==0 else 'GPRed',edge(x,y0,.033),edge(x+.58,y0,.033),edge(x+3.93,y1,.033),edge(x+3.35,y1,.033))
 for x in np.arange(-le/2,le/2,2.41):bar('iron',edge(x,y0,.02),edge(x,y1,.02),.034)
 row('GunBlue',0,y0,.62,le,.064,1.31)
 for k in (-1,1):
  d=at(1)-at(0);sign(at(k*le*.25,y0-.06,.79),d,'MONACO' if k<0 else 'MONTE CARLO',le*.475,.81,'GPRed' if k<0 else 'GunBlue','foam')
# Backdrop across city side of the race course. Do not retain old embedded seats or bodies from Tribune2.
aud=[];zones=[]
for sta,side,r,p,l,num,c in json.load(open('../stands.json')):
 if sta!=None and (2653<=sta<=2743 or sta>2885):continue
 zones.append((p,r,l,num,False))
for s0 in list(np.arange(2603,2666,12.)):
 i=ix(s0+6);p=road(i,-W[i]-5.1)[:2];r=atan2(*T[i][::-1])+pi
 zones.append((p,r,11.55,13,True))
for s0 in [2679.,2696.,2713.,2730.,2747.,2764.]:
 i=ix(s0);p=road(i,-W[i]-9.6)[:2];r=atan2(*T[i][::-1])+pi
 zones.append((p,r,16.25,11,True))
for s0 in [2661.,2679.,2697.,2715.,2733.]:
 i=ix(s0);p=road(i,W[i]+6.14)[:2];r=atan2(*T[i][::-1])
 zones.append((p,r,17.5,11,True))
poses=[]
for key in ['GPPD'+shot+'0']:
 z=json.load(open(Path('inputs')/(key+'.json')))
 for pilot,opt in zip(z['Pilot'][2:-2],z['Optics'][2:-2]):
  poses.append((np.asarray(pilot[:3])/[100,-100,100],mat(pilot[3:6]).T*[1,-1,1],opt[1]*720/20.25))
orig,rots,fx=map(np.array,zip(*poses))
def projected(p):
 z,y,h=np.einsum('nij,nj->ni',rots,p+up-orig).T
 z1=np.maximum(.1,z-.75);mask=(z>.1)&((abs(y)-1.03)*fx<z1*662)&((abs(h)-1.15)*fx<z1*380)
 return np.max(np.where(mask,1.87*fx/z1,0))
cull=0
for q,(origin,theta,le,num,new) in enumerate(zones):
 at,row=frame(np.r_[origin,2.05],theta)
 seats=[at(j,i*.83,.15+i*.421) for i in range(num) for j in np.arange(-le/2+.34,le/2,.672) if abs(j%9.2)>=1.38]
 pix=np.array([projected(p) for p in seats])
 if new and (pix.max()<=0 or (shot=="11" and q>=24) or (shot!="11" and q>=24)):continue
 if new:stand(origin,theta,le,num,False)
 if False:
  blank(at,row,le,num,q);cull+=1;continue
 for p,px in zip(seats,pix):
  d,k=tree.query(p[:2])
  if px<=87.5 and d-W[k]>1.03 and px>0:aud.append((p,theta,px,q))
print('Covered',cull,'of',len(zones),'seats',len(aud),flush=True)
save('FullT'+shot)
# Remove only covered blue seats outside all camera views. Keep the hull geometry intact.
evidence=[]
for p,theta,px,q in aud:
 start=len(V);figure(p,theta)
 if len(V)>start:evidence.append((start,len(V),*p,px,q))
vs=np.array(V);dist,idx=tree.query(vs[:,:2]);margin=dist-W[idx]
with (D/'work'/('circuitSeats'+shot+'.csv')).open('w',encoding='utf-8-sig') as fh:
 w=csv.writer(fh);w.writerow(['东m','北m','座位高度m','至路界余量m','720p保守估计高度px','顶点','分区'])
 for b,e,x,y,z,px,q in evidence:w.writerow([x,y,z,round(margin[b:e].min(),4),round(px,2),e-b,q])
print('Verified',len(evidence),'max_px',max(q[5] for q in evidence),'min clearance',margin.min(),'violations',sum(margin<=0),flush=True)
assert margin.min()>.11
save("FullP"+shot)
