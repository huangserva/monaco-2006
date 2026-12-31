# SPDX-License-Identifier: MIT
from osmbase import *
from scipy.interpolate import PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from pathlib import Path
import shapely, math
D=Path(os.environ['D'])
parts=[]
for i in [*range(33,40),40,*range(11,29),*range(10,0,-1),*range(29,33)]:
 p=ways[rel[i]][1]
 if parts:
  last=parts[-1][-1]
  if np.linalg.norm(p[-1]-last)<np.linalg.norm(p[0]-last): p=p[::-1]
  gap=np.linalg.norm(p[0]-last)
  if gap>.01:print('gap',i,gap)
  if i==40:p=p[1:]
 parts.append(p)
path=LineString(np.vstack(parts+[parts[0][:1]]))
print('raw',path.length)
a=np.arange(3337*2)/2
pts=shapely.get_coordinates(shapely.line_interpolate_point(path,a/3337,normalized=True))
pts=gaussian_filter1d(pts,3,axis=0,mode='wrap')
# Trim the two OSM slip road ends and use tangent-matched Hermite. 
from scipy.interpolate import CubicHermiteSpline
from scipy.ndimage import gaussian_filter1d
lo=round(831*2);hi=round(880*2)
tangent=norm(diffvec) if False else np.array([(pts[lo]-pts[lo-10])/5,(pts[hi+10]-pts[hi])/5])
pts[lo:hi]=CubicHermiteSpline(a[[lo,hi]],pts[[lo,hi]],tangent)(a[lo:hi])
arc=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
for station,width,sd in [(1047,25,9.1),(2306,26,8.7),(2328,23,8.2)]:
 weight=np.clip((width-abs(a-station))/11,0,1)
 weight=weight**2*(3-2*weight)
 pts+=(gaussian_filter1d(pts,sd,axis=0,mode='wrap')-pts)*weight[:,None]
path=LineString(np.vstack([pts,pts[0]]))
print('smooth',path.length)
def at(x,y):return np.linalg.norm(pts-[x,y],axis=1).argmin()/2
def interp(table):
 return PchipInterpolator([r[0] for r in table],[r[1] for r in table])(a)
from scipy.optimize import brentq
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter, map_coordinates
def norm(x):return x/np.linalg.norm(x,axis=-1,keepdims=True)
def left(x):return np.stack([-x[...,1],x[...,0]],-1)
def diff(x,k=1):return np.roll(x,-k,axis=0)-np.roll(x,k,axis=0)
T=norm(diff(pts));L=left(T)
shift=-L*gaussian_filter1d(np.tanh(22*(diff(T)*L).sum(1)),9,mode='wrap')[:,None]
def size(s):return np.linalg.norm((pts+s*shift)-np.roll(pts+s*shift,1,axis=0),axis=1).sum()
factor=brentq(lambda x:size(x)-3337,0,6)
pts=pts+factor*shift
print('offset max',np.linalg.norm(factor*shift,axis=1).max(),'length',size(0))
a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
length=size(0)
# Re-sample to constant arclength including the closing edge.
ref=LineString(np.vstack([pts,pts[:1]]))
pts=shapely.get_coordinates(shapely.line_interpolate_point(ref,np.arange(6674)/6674,normalized=True))
T=norm(diff(pts));L=left(T)
adjust=brentq(lambda x:size(x)-3337,-.2,.2);pts+=adjust*shift
a=np.r_[0,np.cumsum(np.linalg.norm(np.diff(pts,axis=0),axis=1))]
T=norm(diff(pts));L=left(T)
Z=interp([(0,4),(220,5),(400,6),(465,8),(660,27),(890,41),(1010,43.8),(1060,44),(1165,43),(1330,35),(1420,26),(1480,21),(1550,15),(1660,9),(1760,8),(1970,8),(2100,7),(2250,4),(2370,2.6),(2540,2.4),(2670,2.2),(2860,2.2),(3100,2.5),(3200,3),(3337,4)])
W=interp([(0,11),(330,11),(430,9.2),(690,10.5),(975,10),(1100,11.3),(1220,10),(1345,8.7),(1450,9),(1480,9.6),(1540,8.4),(1648,9),(1760,10),(2100,10.4),(2250,12),(2330,9),(2390,10),(2600,9.2),(2750,10),(2840,10),(2940,9),(3130,8.2),(3220,9.4),(3337,11)])/2
shots=[(1137,1129),(1481,1474),(2091,2083),(2766,2758)]
def ix(s):return int(np.argmin(abs(a-s)))
# Planar contact patches extended across the pavement, blended back into the spline.
def planes():
 for s,t in shots:
  i=ix((s+t)/2)
  grade=(Z[i+16]-Z[i-16])/(a[i+16]-a[i-16])
  g=T[i]*grade
  blend=np.clip((27-abs(a-a[i]))/18,0,1)
  blend=blend*blend*(3-2*blend)
  if s==1481:blend[:]=0
  Z[:]+=blend*(Z[i]+(pts-pts[i])@g-Z)
  yield g
gs=list(planes())
edgeG=np.gradient(Z,a)[:,None]*T
for (s,t),g in zip(shots,gs):
 if s==1481:continue
 blend=np.clip((27-abs(a-a[ix((s+t)/2)]))/18,0,1)
 blend=blend*blend*(3-2*blend);edgeG+=(g-edgeG)*blend[:,None]
def road(i,y=0,h=0):return np.r_[pts[i]+L[i]*y,Z[i]+y*(edgeG[i]@L[i])+h]
P=np.column_stack([pts,Z]);tree=cKDTree(pts)
def elev(p):
 lon,lat=xy.transform(*np.asarray(p).T,direction='INVERSE')
 return map_coordinates(raster,[(44-lat)*3600,(lon-7)*3600],order=1)
raster=gaussian_filter(dem.read(1),.85)
if __name__=='__main__':
 for s in [1115,1129,1137,1150,1460,1474,1481,1495,2083,2091,2100,2758,2766,2780]:print(s,P[ix(s)].round(2),T[ix(s)].round(2))
 np.savez(D/'track.npz',a=a,P=P,W=W,L=L)

