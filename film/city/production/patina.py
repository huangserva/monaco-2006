# SPDX-License-Identifier: MIT
import numpy as np,os,json
from pathlib import Path
from scipy.ndimage import gaussian_filter as gauss
from PIL import Image
d=Path(os.environ['D'])/'geo'
r=np.random.default_rng(82)
def noise(s):
 a=gauss(r.standard_normal((1024,1024)),s,mode='wrap');return a/a.std()
def save(name,data):Image.fromarray(np.clip(data,0,255).astype('uint8')).save(d/(name+'.png'))
n=noise(.34);n2=noise(1.4);n3=noise(7);n4=noise(26);n5=noise((3,23));n6=noise((16,1.1))
j=n*.45+.28*n2+n3*.04
pal=json.load(open('inputs/palette.json'))
for name in ['plaster','creamstone','cement','zinc','red','worn','grit','paving','glaze','patina','grass','teak','forest','silver','straw']:
 col=np.array(list(bytes.fromhex(pal[name])),float);s=5*n+4*n2+3*n3+3*n4+1.6*n6
 if name=='grit':s=9*n+3*n2+2*n3+1.5*n4-7+2*n5
 if name=='cement':s+=3*n5+4*n3+1.8*n6
 if name in ['grass','forest','straw']:s+=16*n2+7*n3+6*n6
 if name=='glaze':s*=.4
 if name in ('worn','red'):s+=np.where(.55*n+.6*n2+.38*n5>1.77,-68.,-3)
 if name in ('zinc','silver'):s+=4*n5+2*n3
 save('Skin_'+name,col+s[:,:,None])
