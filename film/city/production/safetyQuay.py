# SPDX-License-Identifier: MIT
from commonG import *
from link import mat
from placenames import sign
from pathlib import Path
import csv
st=open('portFinal.py').read()
exec(st[st.index('def figure'):st.index('def seats(')].replace('tau/10','tau/6').replace('range(10)','range(6)'))
exec(st[st.index('def stand'):st.index('origin=(-237.55')])
# Clear complete nearest two seating bays at the end of the pool and preserve distant tribunes.
v,f,m=loadmesh('QuayB2')
c=v[[ix0[0] for ix0 in f]]
skip=(c[:,1]<-77.5)&(c[:,1]>-101)&(c[:,0]>-227)&(c[:,0]<-207)&(c[:,2]>2.10)&np.isin(m,['blue','iron','gun','plaster','Riviera'])
for t,k,b in zip(f,m,skip):
 if not b:face(k,*v[list(t)])
save('DockSafe')
# Blank out every unsurveyed crowd layer entirely. Repopulate only the distant bleachers.
aud=[]
for sta,le,num,roof in [(2676,16,9,True),(2693,16,10,False),(2710,16,12,False),(2727,16,12,False),(2741,11,11,True),(2752,9,9,False),(2765,11,8,False)]:
 j=ix(sta);origin=road(j,-W[j]-2.44)[:2];theta=atan2(*T[j][::-1])+pi
 stand(origin,theta,le,num,roof)
 aud.append((origin,theta,le,num))
 at,row=frame(np.r_[origin,2.05],theta)
 for h in [1.17,1.63]:row('iron',0,-.52,h,le,.077,.04)
 for x in np.arange(-le/2,le/2,1.4):row('iron',x,-.54,.84,.054,.058,1.69)
 row('GunBlue',0,-.48,.58,le,.065,1.14)
save('SeatsSafe')
for sta,side,r,p,l,num,c in json.load(open('../stands.json')):
 if sta==None or sta<2650:aud.append((p,r,l,num))
poses=[]
for key in ['GPPD12W','GPPD13W']:
 z=json.load(open(Path('inputs')/(key+'.json')))
 for pilot,opt in zip(z['Pilot'][2:-2],z['Optics'][2:-2]):
  poses.append((np.asarray(pilot[:3])/[100,-100,100],mat(pilot[3:6]).T*[1,-1,1],opt[1]*720/20.25))
orig,rots,fx=map(np.array,zip(*poses))
evidence=[];removed=[0,0]
for origin,theta,le,num in aud:
 at,row=frame(np.r_[origin,2.05],theta)
 for i in range(num):
  for j in np.arange(-le/2+.34,le/2,.672):
   if abs(j%9.2)<1.38:continue
   p=at(j,i*.83,.15+i*.421)
   d,k=tree.query(p[:2])
   if d-W[k]<1.07:removed[0]+=1;continue
   z,y,h=np.einsum('nij,nj->ni',rots,p+up-orig).T
   z1=np.maximum(.1,z-.81);mask=(z>.1)&((abs(y)-1.)*fx<z1*665)&((abs(h)-1.1)*fx<z1*390)
   px=np.max(np.where(mask,1.55*fx/z1,0))
   if px>39.65:removed[1]+=1;continue
   start=len(V);figure(p,theta)
   if start!=len(V):evidence.append([start,len(V),*p,px])
vs=np.array(V);dist,idx=tree.query(vs[:,:2])
margin=dist-W[idx];report=[]
for b,e,x,y,z,px in evidence:
 m=margin[b:e].min()
 assert m>.11
 report.append([x,y,z,round(m,3),round(px,2),e-b])
print('Audited',len(report),'culled',removed,'max_px',max(x[4] for x in report),'min margin',margin.min(),'violations',sum(margin<=0),flush=True)
with (D/'work'/'quaySafe.csv').open('w',encoding='utf-8-sig') as fh:
 w=csv.writer(fh);w.writerow(['东m','北m','座位高度m','人物顶点至赛道外沿最小余量m','两镜720p投影高度估计上界px','检查顶点数']);w.writerows(report)
save('PeopleSafe')
trees=[]
for a0,a1 in [(2776,2824),(2880,2913)]:
 for i in range(ix(a0),ix(a1)):
  def edge(i,z):return road(i,-W[i]-.45,z)
  if i%6==0:bar('iron',edge(i,.62),edge(i,2.78),.072)
  for z in [1.91,2.19,2.46,2.75]:bar('iron',edge(i,z),edge(i+1,z),.022)
  for j in range(4):
   s=j/4
   bar('iron',edge(i,1.7)*(1-s)+edge(i+1,1.7)*s,edge(i,2.75)*(1-s)+edge(i+1,2.75)*s,.008)
  face('GunBlue',edge(i,.48),edge(i+1,.48),edge(i+1,1.84),edge(i,1.84))
  if i%2==0:
   x,y,z=road(i,-W[i]-2.4,-.1);trees.append([0,x,y,z,rand.randrange(360),1.13])
  if i%13==0:
   x,y,z=road(i,-W[i]-4.45,-.14);trees.append([rand.randint(1,4),x,y,z,rand.randrange(360),rand.uniform(.7,1.07)])
 for s in range(a0+3,a1-2,6):
  j=ix(s)
  sign(road(j,-W[j]-.13,1.29),-np.r_[T[j],0],'MONTE CARLO' if s%4==1 else 'MONTE CARLO',5.74,.78,'GPRed' if s%4==1 else 'GunBlue','foam')
save('BankSafe')
json.dump(trees,open('safeGarden.json','w'))
