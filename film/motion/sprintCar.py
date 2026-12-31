# SPDX-License-Identifier: MIT
from shared import *
from scipy.spatial.transform import Rotation as R
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d as smooth
from scipy.interpolate import CubicSpline as CS
import sys,pickle
from math import sin,cos,atan2,hypot,pi,degrees
# start/end of rear axle along the surveyed street, speeds in kph, chase gap on road, frame count
# Per-shot endpoints in arclength on the front car's fitted path. v0 and v1 specify the shape only.
script={10: (2685, 2732, 91, 84, 6.38, 6.08, 48), 11: (2768, 2827, 85, 93, 6.08, 6.0, 60), 12: (2828, 2916, 87, 68, 5.72, 5.11, 108)}
tags='CCCCHHHTTTPPP'
def unit(x):return x/np.linalg.norm(x)
def angles(M):return R.from_matrix(M).as_euler('ZYX',degrees=True)[::-1]*[-1,-1,1]
def mat(v):return R.from_euler('ZYX',np.array(v)[::-1]*[1,-1,-1],degrees=True).as_matrix()
def mk(z):return np.array([[cos(z),-sin(z),0],[sin(z),cos(z),0],[0,0,1]])
def road(tag):
 g=np.load(root/'odbl'/('RoadEG'+tag+'LOD.npz'));t=g['v'][g['a']]
 n=np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]);ok=(abs(n[:,2])>(590 if tag=='H' else 13000))&(abs(n[:,2])>.968*np.linalg.norm(n,axis=1))
 t=t[ok];n=n[ok];z=-n[:,:2]/n[:,2:];inv=np.linalg.inv(t[:,1:,:2]-t[:,:1,:2]);mid=(t.min(1)+t.max(1))/2;r=np.ptp(t,axis=1)/2
 def contact(xy,pts):
  ii=np.flatnonzero((abs(mid[:,0]-xy[0])<r[:,0]+29)&(abs(mid[:,1]-xy[1])<r[:,1]+29))
  best=-1e6
  for i in ii:
   q=pts[:,:2]+(xy-t[i,0,:2]);uv=q@inv[i];h=(uv.min(1)>-2e-5)&(uv.sum(1)<1.00002)
   if h.any():best=max(best,t[i,0,2]+(q[h]@z[i]-pts[h,2]).max())
  assert best>-1e5,xy
  return best
 return contact
def route(tag,j,shot=0):
 st,en={'C':(1030,1330),'H':(1400,1550),'P':(2650,2940),'T':(1750,2180)}[tag];a=np.arange(st,en,.5);idx=(a*2).astype(int)
 if tag=='H':d=np.interp(a,[1445,1454,1467,1496,1506,1515],[-1.,-.55,2.47,2.73,1.18,-.55]);sigma=4.2
 if tag=='C':d=(-2.64 if j else -1.47)+.6*np.tanh((a-1193)/12);sigma=5
 if tag=='T':d=1.45 if not j else -.71+1.69*np.tanh((a-2097)/17);sigma=7
 if tag=='P':d=np.interp(a,[2760,2774,2781,2793,2800,2813,2826],[0,1.86,1.29,-2.79,-1.4,1.45,-.62])+(.83 if j else -.22)*np.clip((2812-a)/15,0,1);sigma=11.
 if tag=='P' and j:
  d+=1.55*np.exp(-((a-2840)/13.0)**2)
  d+=.75*np.exp(-((a-2790)/13)**2)
 if tag=='T' and j:d=-.34+1.3*np.tanh((a-2097)/17)
 if shot==12:
  d=np.interp(a,[2744,2768,2780,2793,2801,2813,2826],[0,1.3,1.06,-.44,-.64,.61,-.38])+(0.37 if j else 0)*np.exp(-((a-2788)/7)**2);sigma=7
 if shot==13:
  # Centreline gates in metres, separate rear axles around the attack.
  def step(x):return .5+.5*np.tanh(x)
  line=np.interp(a,[2780,2793,2802,2814,2827,2863,2884,2902],[.81,-2.48,-.94,.61,-.38,-.43,.28,.03])
  if j:d=line+2.15*(step((a-2846)/4.8)-step((a-2888)/5.3))
  else:d=line+.81*(step((a-2880)/4)-step((a-2894)/6))
  sigma=7.3
 q=P[idx].copy();q[:,:2]+=L[idx]*np.broadcast_to(d,(len(a),))[:,None]
 q=smooth(q,sigma,axis=0);dist=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]
 return CS(a,dist),CS(dist,q*loc)
def drive(i,tag,j,contact):
 start,end,v0,v1,g0,g1,N=script[i-1];v0/=3.6;v1/=3.6
 s0,q0=route(tag,0,i);s,q=route(tag,j,i)
 if i!=3:
  mean=(s0(end)-s0(start))*24/(N-1)
  if tag=='H':end=float(CS(s0(np.arange(1402,1548,.5)),np.arange(1402,1548,.5))(s0(start)+(v0+v1)/2*(N-1)/24))
  else:v0,v1=2*mean*v0/(v0+v1),2*mean*v1/(v0+v1)
 T=(s0(end)-s0(start))*2/(v0+v1);dt=T/(N-1);ts=np.arange(-10,N+10)*dt
 dist=s(start)-g0*j+(v0*ts+.5*(v1-v0)*ts**2/T)*(s(end)-s(start)+(g0-g1)*j)/(s0(end)-s0(start))
 if i==13:
  brake=np.maximum(0.,ts-3.48)
  dist-=.5*6.7*brake**2
 if i==13 and j:
  phase=ts/T
  gate=np.arange(2750.,2930.,.1)
  ref=CS(s0(gate),gate)(s0(start)+v0*ts+.5*(v1-v0)*ts**2/T-.5*6.7*brake**2)
  from scipy.interpolate import PchipInterpolator
  gaps=PchipInterpolator([-.16,0,.12,.20,.31,.397,.481,.522,.607,.66,.81,1.,1.18],[6.21,5.72,5.43,5.28,4.81,4.24,4.08,4.24,5.13,5.47,5.38,5.18,5.06])
  dist=s(ref-gaps(phase))
  def filter13(a,width):
   k=22
   ext=np.r_[a[0]+(a[1]-a[0])*np.arange(-k,0),a,a[-1]+(a[-1]-a[-2])*np.arange(1,k+1)]
   return smooth(ext,width)[k:-k]
  k0=filter13(dist[8:-8],3.6)
  dist=np.r_[k0[0]+(k0[1]-k0[0])*np.arange(-8,0),k0,k0[-1]+(k0[-1]-k0[-2])*np.arange(1,9)-.0067*np.arange(1,9)**2]
  actual=np.gradient(dist,dt)
 if i==13 and not j:actual=np.gradient(dist,dt)
 parts=poses[tag]['parts'][33*j:33*j+33];car=parts[0][0][:-5];bt=parts[0][0]
 wheels=parts[1::8];rods=json.load(open(root/'cars/rig'/(car[0]+'.json')))['rods']
 rad=33;rear=[165.,167.5][j];wb=[305,310][j];widths=[[73.5,70.25],[72.5,70]][j]
 xy=np.array([[wb if l<2 else 0, widths[l//2]*(1 if l%2 else -1)] for l in range(4)])
 vv=[]
 for w in wheels:
  p=np.load(root/'cars/rig'/(w[0]+'.npz'))['v'];a=np.arctan2(p[:,0],-p[:,2]);ix=np.argsort(a);vv.append((a[ix],p[ix]))
 rows={p[-1]:[] for p in parts};rows['Grip'+str(j)]=[];info=[];spins=np.zeros(4);prev=None
 for d in dist[:9]:
  h=q(d,1);M=mk(atan2(h[1],h[0]))@R.from_rotvec([0,-atan2(h[2],hypot(*h[:2])),0]).as_matrix()
  hubs=np.c_[xy,[0]*4]@M.T+q(d)
  if prev is not None:spins-=np.linalg.norm(hubs-prev,axis=1)/rad
  prev=hubs.copy()
 prev=None
 def add(n,x,o,k=1):rows[n].append([*x,*o,k,1,1])
 for m,(f,d) in enumerate(zip(ts,dist)):
  pt=q(d);h=q(d,1);a=q(d,2);yaw=atan2(h[1],h[0]);slope=atan2(h[2],hypot(*h[:2]));k=(h[0]*a[1]-h[1]*a[0])/hypot(*h[:2])**3
  v=(v0+(v1-v0)*f/T)*(s(end)-s(start)+(g0-g1)*j)/(s0(end)-s0(start))
  if i==13:v=actual[m]
  M=mk(yaw)@R.from_rotvec([0,-slope,0]).as_matrix()
  hubs=np.c_[xy,[0]*4]@M.T+pt
  steer=np.arctan2(k*xy[:,0],1-xy[:,1]*k)
  if prev is not None:spins+=np.linalg.norm(hubs-prev,axis=1)/rad
  prev=hubs.copy();att=[]
  for l in range(4):
   pitch=slope-spins[l];ang=np.degrees([0.,pitch,yaw+steer[l]]);att.append(ang)
   A=mat(ang);theta=(-pitch+pi)%(2*pi)-pi;theta=-theta
   # pole of the spinning tread nearest the ground
   theta=atan2(-A[2,0],A[2,2])
   av,bv=vv[l];ids=np.searchsorted(av,[theta-.26,theta+.26]);p=bv[ids[0]:ids[1]]
   if theta>pi-.26:p=np.vstack((p,bv[:np.searchsorted(av,theta+.26-2*pi)]))
   if theta< -pi+.26:p=np.vstack((p,bv[np.searchsorted(av,theta-.26+2*pi):]))
   cloud=p@A.T;cloud=cloud[cloud[:,2]<-32.27]
   hubs[l,2]=contact(hubs[l,:2],cloud)
  Fh=hubs[:2].mean(0);Rh=hubs[2:].mean(0);grad=atan2(Fh[2]-Rh[2],hypot(*(Fh-Rh)[:2]))
  roll=((hubs[1,2]-hubs[0,2])/(widths[0]*2)+(hubs[3,2]-hubs[2,2])/(widths[1]*2))*.5
  acc=np.gradient(actual,dt)[m] if i==13 else (v1-v0)/T;alat=k*100*v*v;rough=.12*sin(1.65*d)+.063*sin(3.81*d+.4)
  M=mk(yaw)@R.from_euler('YX',[-grad-.00029*acc-.00059*sin(d*2.1),roll+.00029*alat+.00042*sin(d*1.78)]).as_matrix()
  base=Rh+(Fh-Rh)*(rear/wb)-M[:,2]*(33.+.000092*v*v+rough)
  add(bt,base,angles(M))
  lock=-np.mean(steer[:2])*8
  add('Grip'+str(j),base+M@[22.6,0,55.3],angles(M@R.from_rotvec(unit(np.array([1.,0,-.372]))*lock).as_matrix()))
  for l,hp in enumerate(hubs):
   w,b,*arms=parts[1+l*8:9+l*8];add(w[-1],hp,att[l])
   ori=np.degrees([0.,slope,yaw+steer[l]]);add(b[-1],hp,ori);B=mat(ori)
   for arm,(a1,a2) in zip(arms,rods[w[0][-2:]]):
    x=base+M@(loc*a1);z=hp+B@(loc*a2)-x;add(arm[-1],x,[0.,degrees(atan2(z[2],hypot(*z[:2]))),degrees(atan2(z[1],z[0]))],np.linalg.norm(z)/100)
  info.append([f,v*3.6,*np.degrees(steer[:2]),degrees(lock),alat/9.81,*((hubs-base)@M[:,2]-33)])
 for n,r in rows.items():
  t=np.asarray(r);inds=[3,5] if 'Wheel_' in n else [3,4,5];t[:,inds]=np.unwrap(t[:,inds],period=360,axis=0);rows[n]=t.tolist()
 return rows,np.array(info)
def main(i):
 tag=tags[i-1];contact=road(tag);b,ta=drive(i,tag,0,contact);r,tb=drive(i,tag,1,contact)
 json.dump({**b,**r},open(D/'work'/('extra%02d.json'%i),'w'));np.save(D/'work'/('extra%02d.npy'%i),np.array([ta,tb]))
 print(i,np.round(ta[[2,-3],1],1),'slow',round(1/(24*(ta[1,0]-ta[0,0])),2),'lock',np.round(np.max(abs(ta[:,2:4]),0),1),'lateral',round(max(abs(ta[:,5])),2),'travel',round(np.max(abs(ta[:,6:])),2),flush=True)
