# SPDX-License-Identifier: MIT
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
import numpy as np, random, math,json
D=Path(__file__).resolve().parents[1]/"tex";rng=np.random.default_rng(2606);random.seed(2006248)
np.seterr(all='raise',under='ignore')
def clip(a):return np.clip(a+.5,0,255).astype('uint8')
def save(name,a):
 if "Wet" in name or name.startswith(("Rain", "Sipe")):return
 im=Image.fromarray(clip(a))
 if im.mode=='L':im=im.convert('RGB')
 im.save(D/(name+'.png'),compress_level=3)
 print(name,im.size,round(float(a.mean()),3),flush=True)
def normal(name,h,s):
 x=(np.roll(h,1,1)-np.roll(h,-1,1))*(s*.5)
 y=(np.roll(h,-1,0)-np.roll(h,1,0))*(s*.5)
 r=1./np.sqrt(1+x*x+y*y)
 save(name+'_N',127.5+127.5*np.stack([x*r,y*r,r],axis=-1))
def cloud(N,k):
 a=Image.fromarray(clip(127+rng.standard_normal((k,k),dtype=np.float32)*34))
 return (np.asarray(a.resize((N,N),Image.Resampling.BICUBIC),dtype=np.float32)-127.)/34.
N=4096
speck=rng.standard_normal((N,N),dtype=np.float32)
orange=cloud(N,720)*.74+cloud(N,150)*.26+speck*.20
normal('Clear',orange,.013)
save('Clear_R',50+1.5*orange+1.12*speck+1.5*cloud(N,50))
# Water caps and sparse swept tails, nominal UV repeat = 512mm.
im=Image.new('L',(N,N));d=ImageDraw.Draw(im)
for i in range(27800):
 x=random.randrange(N);y=random.randrange(N);w=min(16,max(1,round(random.expovariate(.58)+.85)))
 elongated=random.random()<.044
 r=1+(random.uniform(.7,2.8) if elongated else random.uniform(-.09,.28))
 if elongated and w>3:
  d.line((x,y,x+w*random.uniform(3,10),y+w*random.uniform(-.7,.7)),fill=min(48,w*6),width=2)
 for t in range(w,0,-1):
  d.ellipse((x-round(t*r),y-t,x+round(t*r),y+t),fill=round(min(250,24*w)*math.sqrt(1.-(t/(w+.5))**2)))
wet=np.asarray(im.filter(ImageFilter.GaussianBlur(.71)),dtype=np.float32)/255.
normal('Rain',wet+orange*.0025,4.7)
save('Rain_R',32.+2.2*cloud(N,29)-20*np.minimum(1,wet*6)+1.35*speck)
del wet,im,orange,speck
# Two over, two under, on a diagonal. Each crossing covers 2.83 mm in the world.
ys,xs=np.ogrid[:N,:N];u=((xs+ys)/32).astype('f');v=((ys-xs)/32).astype('f')
a=u%1;b=v%1;q=(np.floor(u)-np.floor(v))%4
roll=np.where(q<2,np.sin(np.pi*b),np.sin(np.pi*a))
over=np.where(q<2,np.sin((q+a)*np.pi*.5),np.sin((q-1-b)*np.pi*.5))
thread=np.where(q<2,np.sin(12*np.pi*b),np.sin(12*np.pi*a))
noise=rng.standard_normal((N,N),dtype=np.float32)
hh=.26*roll+.49*over+.016*thread+.008*noise
normal('Twill',hh,1.38)
lum=18+np.where(q<2,13.,3.).astype('f')+roll*9+over*5+thread*1.8+noise*1.45
save('Twill_C',np.stack((lum*.905,lum*.964,lum*1.034),axis=2))
save('Twill_R',92-roll*10-over*9+thread*1.8+noise*1.2)
save('TwillWet_R',54-roll*5-over*7+thread+noise*.8+5.7*cloud(N,54))
del u,v,a,b,q,roll,over,thread,noise,hh,lum
N=2048
rub=rng.standard_normal((N,N),dtype=np.float32);bs=cloud(N,97);buff=cloud(N,22)
grain=cloud(N,760)*.67+rub*.39+cloud(N,250)*.34
rows=rng.standard_normal((N,1),dtype=np.float32)
normal('Rubber',grain,.074)
normal('Brushed',.5*rows+.21*grain,.10)
for tyre in ['Rubber','Tread','Flank']:
 wheel=tyre!='Flank'
 lum=({ 'Rubber':32,'Tread':39,'Flank':26}[tyre]+grain*3.8+bs*1.88+buff*1.57+rows*.65)
 if not wheel:lum=lum+np.maximum(0,cloud(N,91))*5
 save(tyre+'_C',np.stack((lum*.957,lum*.987,lum*1.043),axis=2))
 save(tyre+'_R',({'Rubber':128,'Tread':141,'Flank':118}[tyre])+grain*7.45+bs*3.6+buff*4.7)
 save(tyre+'Wet_R',({'Rubber':66,'Tread':54,'Flank':74}[tyre])+grain*5.0+bs*5.45+buff*7.5)
soot=np.clip(.47+.17*buff+.11*bs+.028*grain,0,1)
save('Skid_C',np.stack([22+20*soot,24+19*soot,26+16*soot],axis=-1))
save('Skid_R',74.+44*soot+9*grain)
save('SkidWet_R',44.+42*soot+6*grain)
save('Metal_R',70.+10*grain+5*rows+3*buff)
save('MetalWet_R',46.+8*grain+4*rows+3*buff)

