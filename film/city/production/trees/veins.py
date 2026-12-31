# SPDX-License-Identifier: MIT
from PIL import Image,ImageDraw,ImageFilter
import numpy as np, random,math
random.seed(832); rng=np.random.default_rng(130)
N=1024
im=Image.new("L",(N,N))
draw=ImageDraw.Draw(im)
def xy(p):
 return (int((.5+p[0]/1.5)*N),int((1.08-p[1])/1.24*N))
def vein(a,b,w,t,depth):
 q=np.array(b)-a
 u=np.array([q[1],-q[0]])
 prev=a
 for i in range(1,19):
  f=i/18;p=a+q*f+u*(math.sin(f*5)*.009+random.uniform(-.005,.005))
  draw.line((xy(prev),xy(p)),t,max(1,round(w*(1-.92*f))))
  if depth and i%2 and i<17:
   for s in [-1,1]:
    r=random.uniform(.16,.29)*(1-f*.7)
    vein(p,p+r*(u*s+q*random.uniform(.6,1.6)),w*.34,int(t*.64),depth-1)
  prev=p
for p in [(0,1),(.61,.63),(-.61,.63),(.52,.139),(-.52,.139)]:vein(np.array([0.,.0]),np.array(p),9 if p[0]==0 else 7,246,2)
def noise(n):
 return (np.asarray(Image.fromarray(rng.random((n,n)).astype('f')).resize((N,N),Image.Resampling.BICUBIC))-.5)
a=np.array(im.filter(ImageFilter.GaussianBlur(.72)))/255.
b=np.array(im.filter(ImageFilter.GaussianBlur(5)))/255.
t=.27*noise(8)+.16*noise(30)+.12*noise(160)+.10*noise(750)+.40*b+.68*a
t+=np.maximum(0,noise(110)+noise(410)-.73)*1.7
Image.fromarray(np.uint8(np.clip(136+t*132,1,255))).save('lamina.png')
