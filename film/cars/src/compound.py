# SPDX-License-Identifier: MIT
# Surface changes for the approved 2006 geometry. Raw materials, no screen-space overlays.
from pathlib import Path
from PIL import Image,ImageDraw,ImageFilter
import numpy as np, json, random, math
V=Path(__file__).resolve().parents[1]
D=V/'tex'

rng=np.random.default_rng(2482665)
random.seed(2482665)
stats={}
def clip(a):return np.clip(a+.5,0,255).astype('uint8')
def save(name,a):
 if "Wet" in name or name.startswith(("Rain", "Sipe")):return
 im=Image.fromarray(clip(a))
 if im.mode=='L':im=im.convert('RGB')
 im.save(D/(name+'.png'),compress_level=3)
 stats[name]=[round(float(x),3) for x in np.asarray(im).mean(axis=(0,1))]
 print(name,stats[name],flush=True)
def normal(name,h,s):
 x=(np.roll(h,1,1)-np.roll(h,-1,1))*(s*.5)
 y=(np.roll(h,-1,0)-np.roll(h,1,0))*(s*.5)
 r=1./np.sqrt(1+x*x+y*y)
 save(name+'_N',127.5+127.5*np.stack([x*r,y*r,r],axis=-1))
N=2048
def field(w,h=None):
 h=h or w
 g=Image.fromarray(clip(123+rng.standard_normal((h,w),dtype='f')*31))
 return (np.asarray(g.resize((N,N),Image.Resampling.BICUBIC),dtype='f')-123)/31
fine=rng.standard_normal((N,N),dtype='f')
grain=field(951)*.51+field(420)*.43+fine*.53
cure=field(95)*.74+field(34)*.41+field(13)*.25
# U runs across the wheel, V follows the rolling direction. Each tile is 512 mm.
scratch=field(1440,45)*.83+field(620,15)*.58+field(191,6)*.39
wear=field(94,7)*.88+field(36,10)*.40+field(18,3)*.26
# Broken longitudinal polish streaks with occasional fine torn rubber pickups.
buff=rng.standard_normal((1,N),dtype='f')*.54+scratch*.80+wear*.5
pits=np.clip((grain+field(500)*.23-1.61)*1.88,0,.96)
film=field(47,29)*.39+field(19,8)*.62+field(7,11)*.37
normal('Rubber',grain+.18*cure-.39*pits,.086)
normal('Tread',grain+.63*buff-.81*pits,.123)
normal('Channel',grain*.56+film*1.8+scratch*.21,.028)
normal('Sipe',grain+.24*buff,.068)
# RGB referenced against the dry CG-2006 front-axle stills. Wet ash darkening is selective.
for name,tone,base,dry,wet in [
 ('Rubber',(56,55,54),grain*5.8+cure*2.52+scratch*.67-pits*6.6,156,101),
 ('Tread',(74,71,68),grain*5.95+cure*2.90+buff*5.37+wear*3.6-pits*10.,146,86),
 ('Flank',(48,47,46),grain*4.23+cure*1.92+scratch*1.61-pits*4.,145,93),
 ('Channel',(24,25,26),grain*1.71+film*1.91+scratch*.39,139,34),
 ('Sipe',(36,35,35),grain*4.6+film*3.25+scratch*.83,135,61)]:
 top=name=='Tread';floor=name=='Channel'
 lum=np.stack([base+v for v in tone],axis=-1)
 save(name+'_C',lum)
 save(name+'Wet_C',lum*(.91 if top else .87 if floor else .94)+(film*(2.46 if top else 1.76))[:,:,None])
 rough=grain*6.+cure*4.41+buff*(6.13 if top else .54)+pits*11.
 save(name+'_R',dry+rough)
 save(name+'Wet_R',wet+rough*(.28 if floor else .84)+film*(4.45 if floor else 11.56))

for n in ['Rubber','Flank']:
 v=np.asarray(Image.open(D/(n+'_C.png')).convert('RGB'),float)
 Image.fromarray(np.clip(v*[.9,.94,.975],0,255).astype('uint8')).save(D/('Cool'+n+'.png'))
