# SPDX-License-Identifier: MIT
import numpy as np,shutil
from pathlib import Path
assert shutil.disk_usage('.').free>128*1024**2
W,H=4096,2048
yaw=(np.arange(W,dtype=np.float32)/W*2-1)*np.pi-np.pi/2
el=(.5-np.arange(H,dtype=np.float32)[:,None]/H)*np.pi
def rand(a,b,seed):
 v=np.uint32(a)*np.uint32(1597334677)^np.uint32(b)*np.uint32(3812015801)^np.uint32(seed*487739)
 v=(v^(v>>16))*np.uint32(2246822519);v=(v^(v>>13))*np.uint32(3266489917);v^=v>>16
 return v.astype(np.float32)*(1./2147483648.)-1.
def noise(x,y,s):
 a=np.floor(x).astype(np.int32);b=np.floor(y).astype(np.int32)
 f=x-a.astype(np.float32);g=y-b.astype(np.float32)
 f=f*f*(3.-2.*f);g=g*g*(3.-2.*g)
 return ((1-f)*rand(a,b,s)+f*rand(a+1,b,s))*(1-g)+((1-f)*rand(a,b+1,s)+f*rand(a+1,b+1,s))*g
def cloud(x,y,seed):
 r=0
 for k in range(8):
  r+=noise(x,y,seed+k)*.60**k
  x,y=1.79*x-.98*y,.98*x+1.79*y
 return r
def render(e):
 t=np.sin(e);v=np.cos(e)
 u=v/(np.sqrt(t*t+.013)+.018)
 x=u*np.cos(yaw-.62);y=u*np.sin(yaw-.62)
 a=cloud(x*.70+15,y*.82,205)
 b=cloud(x*1.54+.38*a,y*.9+.3*a,73)
 d=.53*a+.47*b
 sun=np.maximum(0,v*np.cos(yaw-3.026)*np.cos(.6703)+t*np.sin(.6703))
 q=np.clip((t+.02)*7.,0,1)
 haze=np.exp(-np.maximum(0,t)*5.2)
 layer=np.clip((d-.24)*1.67,0,1)*q
 layer=layer*layer*(3.-2.*layer)
 value=.86+.12*t+.31*haze+(.32+.33*np.clip(d,-.3,1.))*layer+(.20*sun**9+2.4*sun**110)*q
 blue=(1.-.88*layer)*(1.-.76*haze)
 low=np.clip((t+.14)/.14,0,1)
 value=low*value+(1-low)*.4
 return np.stack((value*(1-.703*blue),value*(1-.332*blue),value*(1+.38*blue)),axis=2)
def encode(rgb):
 exp=np.frexp(rgb.max(axis=2))[1]
 v=np.empty((*exp.shape,4),np.uint8)
 v[:,:,:3]=rgb*np.exp2(8.-exp[:,:,None]);v[:,:,3]=exp+128
 return v
with open('T_Rivage.hdr','wb') as f:
 f.write(('#?RADIANCE\nFORMAT=32-bit_rle_rgbe\n\n-Y %d +X %d\n'%(H,W)).encode())
 for i in range(0,H,64):
  rgb=render(el[i:i+64]) if i<=H*.56 else np.full((64,W,3),.39,dtype=np.float32)
  for line in encode(rgb):
   f.write(bytes([2,2,W>>8,0]))
   for c in line.T:
    for k in range(0,W,128):f.write(b'\x80'+c[k:k+128].tobytes())
