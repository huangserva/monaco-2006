# SPDX-License-Identifier: MIT
from PIL import Image,ImageDraw,ImageFilter
import numpy as np, random, math,glob
for name in glob.glob('scans/*.jpg'):
 a=np.asarray(Image.open(name).resize((450,450)))
 print(name,np.percentile(a,[2,25,50,75,98]))
N=1024;random.seed(773);rng=np.random.default_rng(73)
def noise(n):return np.array(Image.fromarray(rng.normal(0,1,(n,n)).astype('f')).resize((N,N),Image.Resampling.BICUBIC))
y,x=np.mgrid[-1:1:complex(0,N),-1:1:complex(0,N)]
ang=np.arctan2(y,x)
r=np.hypot(x+.079,y-.045)+.016*noise(6)+.005*noise(24)+.003*noise(132)+.02*np.sin(ang*7)*np.hypot(x,y)
t=r*14+.19*np.sin(r*39)
l=133+noise(9)*6+noise(111)*5+noise(623)*9-38*np.maximum(0,np.cos(t*6.28))**5-15*(r>.87)-24*(r>.94)
arr=np.stack([l*1.03,l*.922,l*.793],-1)
im=Image.fromarray(np.uint8(np.clip(arr,0,255)))
dr=ImageDraw.Draw(im)
for j in range(17):
 a=random.random()*6.28;size=random.uniform(.22,.93);u=1
 def pos(r,a):return (int(N*(.5+.5*r*math.cos(a))),int(N*(.5+.5*r*math.sin(a))))
 pt=pos(u,a)
 for i in range(40):
  u-=size/40;a+=random.uniform(-.012,.012)
  q=pos(u,a);dr.line([pt,q],(34,32,24),max(1,round((1-i/40)*random.uniform(6,14))));pt=q
im.filter(ImageFilter.GaussianBlur(.63)).save('FBX/GrowthB.png')
