# SPDX-License-Identifier: MIT
from PIL import Image, ImageDraw,ImageFilter
import os,json,numpy as np
from pathlib import Path
from scipy.interpolate import PchipInterpolator
import shutil,sys
project=Path(__file__).resolve().parent
g=project.parent/'build/materials';g.mkdir(parents=True,exist_ok=True)
src=project/'maps'
geom=g
def img(a):return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def scan(name,srcid,col,strength,normal,rough,metal=0,dim=2048):
 def load(k):
  path=src/(srcid+'_'+k+'.jpg')
  if srcid=='leafy_grass':path=src/('leafy_grass_'+dict(Diffuse='diff',Rough='rough',nor_gl='nor_gl')[k]+'_2k.jpg')
  return np.asarray(Image.open(path).convert('RGB').resize((dim,dim)),dtype=np.float32)
 a=load('Diffuse')
 a=a-a.mean((0,1),dtype=float)
 b=np.array(col)+a*strength
 if name=='Tarmac':
  b=np.array(col)+a.mean(axis=2)[:,:,None]*strength
 if name=='Roof':
  b=np.array(col)+a.mean(axis=2)[:,:,None]*strength
 if name=='Inox':
  b=np.array(col)+a.mean(axis=2)[:,:,None]*strength
 img(b).save(g/(name+'Base.png'))
 n=load('nor_gl');n[:,:,1]=255-n[:,:,1];n[:,:,:2]=(n[:,:,:2]-128)*normal+128
 n[:,:,2]=128+np.sqrt(np.maximum(0,127**2-((n[:,:,:2]-128)**2).sum(2)))
 img(n).save(g/(name+'Norm.png'))
 a=load('Rough')[:,:,0]
 img(rough*255+(a-a.mean())*.51).convert('RGB').save(g/(name+'Mask.png'))
 reg(name,metal)
def reg(name,metal=0):
 p=g/'pbr.json';j=json.load(open(p)) if p.exists() else {};j[name]=metal;p.write_text(json.dumps(j))

scan('Honey','yellow_plaster',[194,164,136],.57,.54,.77)
scan('Chalk','white_plaster_02',[210,189,166],.58,.38,.79,dim=1024)
scan('Suite','white_plaster_02',[209,197,182],.79,.47,.78,dim=1024)
for n in ['Honey','Chalk','Suite']:
 a=np.array(Image.open(g/(n+'Base.png')),dtype=np.float32)
 tex=np.array(Image.open(src/'yellow_plaster_Diffuse.jpg').convert('L').resize((len(a),len(a))))
 from scipy.ndimage import gaussian_filter
 streak=gaussian_filter(tex.astype('float32'),[len(a)*.061,2.5],mode='wrap')
 a+=np.clip((streak-streak.mean())[:,:,None]*1.2,-11,10)
 img(a).save(g/(n+'Base.png'))
scan('Riviera','white_plaster_02',[211,194,165],.54,.34,.73,dim=1024)
scan('Inox','metal_plate_02',[160,158,150],.44,.58,.36,.73)
scan('CimentD','white_plaster_02',[142,138,130],1.38,.54,.75,dim=1024)
scan('Lawn','leafy_grass',[77,105,40],.65,.77,.86)
opts=json.load(open(geom/'pbr.json'))
for suf,k in [('Base','diff'),('Norm','nor_gl'),('Mask','rough')]:
 im=np.asarray(Image.open(src/('farm_soil_'+k+'_2k.jpg')).convert('RGB')).copy()
 if suf=='Norm':im[:,:,1]=255-im[:,:,1]
 Image.fromarray(im).save(geom/('SoilH'+suf+'.png'))
opts['SoilH']=0
from math import tau
rng=np.random.default_rng(602)
uv=[]
for j,col in enumerate([(91,122,91),(124,146,111),(115,135,87),(102,131,122),(127,137,92)]):
 name='EcheH'+str(j);y,x=np.mgrid[0:512,0:512]/511.
 vein=np.cos(tau*x);leafNoise=gaussian_filter(rng.normal(0,1,x.shape),3)*.15
 noise=.59+.51*y**.6+.067*np.cos(tau*(x*17+.4*y))**7+.14*vein**22+.12*y**8+leafNoise+rng.normal(0,.023,x.shape)
 c=noise[:,:,None]*np.array(col);c[:,:,0]+=37*y**12+19*vein**24
 Image.fromarray(c.clip(0,255).astype('uint8')).save(geom/('Skin_'+name+'.png'))

def paint():
 rng=np.random.default_rng(55);N=1024
 a=np.asarray(Image.open(geom/'SuiteBase.png').resize((N,N)),dtype='f')
 grain=a.mean(2);grain=(grain-grain.mean())*.66+rng.normal(0,5,(N,N))
 y,x=np.ogrid[:N,:N];mask=np.zeros((N,N),'f')
 for _ in range(175):
  u=rng.integers(N);v=rng.integers(N);r=rng.uniform(-.56,.56);b=rng.uniform(1.2,9)
  l=rng.uniform(26,171);x0=(x-u+N//2)%N-N//2;y0=(y-v+N//2)%N-N//2
  d=y0-r*x0+.00055*x0**2
  mask+=rng.uniform(.13,.54)*np.exp(-(d/b)**2-(x0/l)**4)*(.84+.16*np.sin(d*2.55))
 p=geom/'pbr.json';opts=json.load(open(p))
 for name,base in [('OxideG',[175,36,32]),('ChalkG',[202,199,184])]:
  texture=np.array(base)*(1-np.minimum(.58,mask[:,:,None]))+grain[:,:,None]
  Image.fromarray(np.clip(texture,3,252).astype('uint8')).save(geom/(name+'Base.png'))
  for s in ['Norm','Mask']:shutil.copyfile(geom/('Suite'+s+'.png'),geom/(name+s+'.png'))
  opts[name]=0
 json.dump(opts,open(p,'w'))

paint()
def asphalt(tag):
 mat='TarmacEG'+tag
 rng=np.random.default_rng(1600+ord(tag))
 scan(mat,'asphalt_track',[100,96,88],1.12,.57,.84)
 # Strengthen the photographed chip contrast at grazing angles before mip filtering.
 b=np.asarray(Image.open(g/(mat+'Base.png')),dtype='f')
 chip=b.mean(2);lo=np.asarray(Image.fromarray(chip.astype('uint8')).filter(ImageFilter.GaussianBlur(4)),dtype='f')
 b+=((chip-lo)*1.74)[:,:,None];img(b).save(g/(mat+'Base.png'))
 z=np.asarray(Image.open(g/(mat+'Norm.png')),dtype='f').copy();z[:,:,:2]=128+2.35*(z[:,:,:2]-128);img(z).save(g/(mat+'Norm.png'))
 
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
 mask=np.array(Image.open(g/(mat+'LineMask.png')).convert('L'),dtype='f')
 W1,H1=2048,8192
 x=np.linspace(-8,8,W1,dtype='f')[None,:];s=np.linspace(-32,32,H1,dtype='f')[:,None]
 c=PchipInterpolator(np.arange(-32,33,8),k)(s).astype('f')
 rng=np.random.default_rng(ord(tag))
 for o,reach,ss in [(.54,16,-3),(-.41,12,5),(.21,5,-5),(.98,7,6),(-1.16,6,-9)]:
  for side in (-1,1):
   d=x-c-(o+side*.76+.18*np.sin(s*.16+o)+s*o*.026)
   v=np.exp(-((s-ss)/reach)**4)
   w=rng.uniform(.08,.136)
   fac=.32*np.exp(-np.square(np.square(np.square(d/w))))
   for k in [-.78,-.51,-.25,.23,.51,.76]:
    fac+=rng.uniform(.107,.33)*np.exp(-((d-w*k)/.009)**2)
   mask*=1-fac*v
 Image.fromarray(np.clip(mask,9,255).astype('uint8')).convert('RGB').save(g/(mat+'LineMask.png'))
 
for tag in sys.argv[1:] or 'CHTP':
 assert tag in ('C','H','T','P')
 asphalt(tag)
 print('Wrote',tag,g,flush=True)
