# SPDX-License-Identifier: MIT
from geo import *
from scipy.interpolate import CubicSpline
def loadmesh(n):
 return pickle.load(open(geom/(n+'.pkl'),'rb'))
def pathG(start,end,side,res=16):
 x=np.arange(int(2*start)-2,int(2*end)+3)
 t=np.linspace(start,end,int((end-start)*res)+1)
 def point(dist,z):
  y=CubicSpline(x/2,np.array([road(i,side*(W[i]+dist),z) for i in x]))(t)
  return y
 return point,t
def skin(m,pts):
 n,d=pts.shape[:2];offset=len(V)
 V.extend(pts.reshape(-1,3))
 for j in range(n-1):
  for i in range(d-1):
   k=offset+d*j+i;I.append((k,k+d,k+d+1,k+1));M.append(m[j][i] if not isinstance(m,str) else m)
def kerb(start,end,side,w=.81,h=.107):
 pt,t=pathG(start,end,side,24)
 p=np.stack([pt(x,z) for x,z in [(-w,-.021),(-w,.0025),(-w+.019,.007),(-w*.55,.41*h),(-.078,h-.006),(-.037,h),(-.009,h-.009),(0,h-.031),(0,-.048)]],axis=1)
 s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(p[:,4],axis=0),axis=1))]
 skin([['OxideG' if int(q/.925)%2 else 'ChalkG']*8 for q in s],p)
 for r in (p[0],p[-1]):face('ChalkG',*r)
