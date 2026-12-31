# SPDX-License-Identifier: MIT
from geo import *
from scipy.interpolate import PchipInterpolator
from PIL import Image
import shutil,sys
tag=sys.argv[1];old='TarmacEF2'+tag;new='TarmacEG'+tag;g=geom
for s in ['Base','Norm','Mask']:shutil.copyfile(g/(old+s+'.png'),g/(new+s+'.png'))
pbr=json.load(open(g/'pbr.json'));pbr[new]=pbr[old];json.dump(pbr,open(g/'pbr.json','w'))
mask=np.array(Image.open(g/(old+'LineMask.png')).convert('L'),dtype='f')
W1,H1=2048,8192
x=np.linspace(-8,8,W1,dtype='f')[None,:];s=np.linspace(-32,32,H1,dtype='f')[:,None]
exec(next(t.strip() for t in open('rubberF.py') if t.startswith(' k={')))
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
Image.fromarray(np.clip(mask,9,255).astype('uint8')).convert('RGB').save(g/(new+'LineMask.png'))
