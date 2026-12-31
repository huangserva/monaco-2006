# SPDX-License-Identifier: MIT
from pbr import *
from camD import *
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
import pickle,sys,shutil
rng=np.random.default_rng(129)

for tag in sys.argv[1:]:
 base={'C':1173,'H':1479,'T':2090,'P':2766}[tag]
 name='RoadE'+tag;mat='TarmacE'+tag
 src={'C':'TrackSteel','H':'TrackHB','T':'TubeRoad','P':'CTrackEnd'}[tag]
 v,f,m=pickle.load(open(g/(src+'.pkl'),'rb'))
 f,m=zip(*[(q,mat if k in ['grit','Tarmac','PaveD'] else k) for q,k in zip(f,m) if k!='asphalt' and not (tag=='H' and k=='tire')])
 pickle.dump((v,f,m),open(g/(name+'.pkl'),'wb'))
 pts=v[np.fromiter((j for row in f for j in row),dtype=int)]
 near=cKDTree(P[:,:2]).query(pts[:,:2])[1]
 delta=pts[:,:2]-P[near,:2];left=L[near]
 x=(delta*left).sum(1);s=near*.5+delta[:,0]*left[:,1]-delta[:,1]*left[:,0]
 np.save(g/(name+'.npy'),np.c_[.5+x/16,.5-(s-base)/64].astype('f'))
 scan(mat,'asphalt_track',[100,96,88],1.12,.57,.84)
 # Station-specific race arc. Broad deposit with darker overlapping wheel paths.
 W,H=2048,8192
 x=np.linspace(-8,8,W,dtype='f')[None,:];s=np.linspace(-32,32,H,dtype='f')[:,None]
 k=np.array({'C':[-1.3,-1.8,-2.44,-2.04,-1.25,.18,1.6,1.14,.42],'H':[-2.1,-1.86,-.57,1.12,1.86,2.05,1.15,-.92,-1.84],'T':[-.45,-.1,-.35,-.75,.35,1.32,1.19,.4,-.55],'P':[-1.8,-1.99,-1.17,.28,1.28,1.06,-.43,-1.75,-2.25]}[tag])
 c=PchipInterpolator(np.arange(-32,33,8),k)(s).astype('f')
 wear=np.ones((H,W),'f')
 for off,sd,w in [(0,2.54,.26),(-.78,.55,.245),(.78,.56,.24),(-.74,.12,.048),(.8,.12,.051)]:
  wear-=np.exp(-((x-c-off-.038*np.sin(s*.81+off))/sd)**2)*w
 for n in range(60):
  y0=rng.integers(H);i=slice(max(0,y0-930),min(H,y0+930))
  wear[i]-=rng.uniform(.012,.105)*np.exp(-((x-c[i]-rng.uniform(-1.72,1.62)-.09*np.sin(s[i]*.61+n))/rng.uniform(.018,.12))**2-((s[i]-s[y0])/rng.uniform(1.6,4.5))**2)
 mask=img(255*np.clip(wear,.32,1));dr=ImageDraw.Draw(mask)
 for j in range(42000):
  y=int(rng.integers(H));u=float(c[y,0])+rng.choice([-1.,1.])*rng.normal(2.36,.63)
  if abs(u)>5.06:continue
  x0=(8+u)*128;l=rng.uniform(.45,1.7);dr.ellipse((x0-l,y-l,x0+l,y+l*rng.uniform(1,3)),fill=int(rng.integers(29,108)))
 for xx,ss,w,h in [(1.12,1.13,.95,.42),(-3.11,-3.51,1.2,.57),(2.19,-6.4,1.22,1.16),(-.44,3.48,.94,.51),(2.2,4.49,1.64,.81),(-2.21,11.24,.44,.66),(-1.94,-.93,.51,.27)]:
  x0,y0=(xx+8)*128,(ss+32)*128
  val=int(mask.getpixel((int(x0),int(y0))))
  dr.rounded_rectangle((x0,y0,x0+w*128,y0+h*128),4,fill=int(val*.83),outline=int(val*.47),width=3)
 for a0,b0,z in [(-4.98,4.8,2.84),(-3.82,1.37,-6.27)]:
  dr.line([((8+u)*128,(32+z+.17*u+.008*np.sin(13*u))*128) for u in np.arange(a0,b0,.046)],fill=62,width=2)
 mask.filter(ImageFilter.GaussianBlur(.49)).convert('RGB').save(g/(mat+'LineMask.png'))
