# SPDX-License-Identifier: MIT
from pbr import *
from camD import *
from scipy.interpolate import PchipInterpolator
import pickle,sys,shutil

for tag in sys.argv[1:]:
 rng=np.random.default_rng(1600+ord(tag))
 src='RoadE'+tag;name='RoadEF2'+tag;mat='TarmacEF2'+tag;old='TarmacE'+tag
 v,f,m=pickle.load(open(g/(src+'.pkl'),'rb'))
 assert old in m
 pickle.dump((v,f,[mat if k==old else k for k in m]),open(g/(name+'.pkl'),'wb'))
 shutil.copyfile(g/(src+'.npy'),g/(name+'.npy'))
 for suff in ['Base.png','Mask.png','Norm.png']:shutil.copyfile(g/(old+suff),g/(mat+suff))
 # Strengthen the photographed chip contrast at grazing angles before mip filtering.
 b=np.asarray(Image.open(g/(old+'Base.png')),dtype='f')
 chip=b.mean(2);lo=np.asarray(Image.fromarray(chip.astype('uint8')).filter(ImageFilter.GaussianBlur(4)),dtype='f')
 b+=((chip-lo)*1.74)[:,:,None];img(b).save(g/(mat+'Base.png'))
 z=np.asarray(Image.open(g/(old+'Norm.png')),dtype='f').copy();z[:,:,:2]=128+2.35*(z[:,:,:2]-128);img(z).save(g/(mat+'Norm.png'))
 pbr=json.load(open(g/'pbr.json'));pbr[mat]=pbr[old];json.dump(pbr,open(g/'pbr.json','w'))
 W,H=2048,8192
 x=np.linspace(-8,8,W,dtype='f')[None,:];s=np.linspace(-32,32,H,dtype='f')[:,None]
 k={'C':[-1.3,-1.86,-2.34,-2.64,-1.62,-.08,1.22,1.14,.42],'H':[-1.8,-1.86,-1.57,-.52,.96,2.48,2.72,1.83,-.97],'T':[-.45,-.1,-.35,-.75,.15,.86,1.19,.4,-.55],'P':[-1.8,-1.99,-.12,.89,-.18,-1.19,-1.63,-1.11,.22]}[tag]
 c=PchipInterpolator(np.arange(-32,33,8),k)(s).astype('f')
 apex={'C':-.8,'H':14,'T':8,'P':-2}[tag]
 gain=.76+.26*np.exp(-((s-apex)/10)**2)+.14*np.exp(-((s-apex+17)/6)**2)
 a=x-c;wear=1-gain*.25*np.exp(-(a/2.22)**2)
 for sign in [-1,1]:
  d=a-sign*(.771+.023*np.sin(s*.83+sign))
  wear-=gain*(.299*np.exp(-(d/(.66+.02*np.cos(s*1.1)))**2)+ .211*np.exp(-(d/.31)**2))
  for n in range(34):
   y0=rng.integers(H);i=slice(max(0,y0-1370),min(H,y0+1370))
   amt,dx,spread,reach=rng.uniform(-.035,.065),rng.normal(0,.32),rng.uniform(.022,.14),rng.uniform(2,6)
   z=int((c[y0,0]+sign*.77+dx+8)*128);sl=slice(max(0,z-360),min(W,z+360))
   wear[i,sl]-=amt*np.exp(-((d[i,sl]-dx-.041*np.sin(s[i]*.6+n))/spread)**2-((s[i]-s[y0])/reach)**2)
 outside={'C':1,'T':1,'H':-1,'P':1}[tag]
 wear-=.12*np.exp(-((a-outside*2.9)/.93)**2)
 mask=img(255*np.clip(wear,.185,1));dr=ImageDraw.Draw(mask)
 for j in range(2300):
  y=int(rng.integers(2,H-3));u=float(c[y,0])+outside*rng.normal(2.8,.52)
  if abs(u)>5.2 or abs(u-c[y,0])<1.74:continue
  x0=int((8+u)*128);col=int(rng.integers(99,203))
  if rng.random()<.14:
   dx,dy=rng.integers(-2,3,size=2);dr.line([(x0,y),(x0+dx,y+dy),(x0+dx+1,y+dy)],fill=col)
  else:dr.point((x0,y),fill=col)
 mask.filter(ImageFilter.GaussianBlur(.54)).convert('RGB').save(g/(mat+'LineMask.png'))
