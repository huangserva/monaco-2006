# SPDX-License-Identifier: MIT
from pbr import *
import shutil
for n in ['TarmacD','PaveD']:
 for k in ['Base','Norm','Mask']:shutil.copyfile(g/('Tarmac'+k+'.png'),g/(n+k+'.png'))
 reg(n)
x=np.linspace(-8,8,1024)[None,:];s=np.linspace(1060,1160,4096)[:,None]
c=2.34-5.19*np.exp(-((s-1129)/14)**2)-4.9*np.exp(-((s-1078)/9)**2)+.24*np.sin(s*.24)
a=np.ones_like(x+s)
for offset,width,strength in [(-.8,.63,.21),(.8,.58,.226),(0,2.6,.16),(-.87,.195,.079),(.87,.18,.083)]:
 a-=np.exp(-((x-c-offset-.045*np.sin(s*.93+offset))/width)**2)*strength*(.85+.12*np.cos(s*.17))
rng=np.random.default_rng(811)
for i in range(47):
 u=rng.uniform(-1.7,1.7);v=rng.uniform(1082,1158)
 a-=np.exp(-((x-c-u-.11*np.sin(s*.44+i))/rng.uniform(.022,.12))**2-((s-v)/rng.uniform(1.15,10))**2)*rng.uniform(.015,.09)
base=img(255*np.clip(a,.36,1));dr=ImageDraw.Draw(base)
for x,y,w,h in [(354,3342,51,23),(290,3141,90,37),(702,2914,44,22),(773,3309,69,47),(618,3302,27,25),(545,2975,40,31)]:
 dr.rounded_rectangle((x,y,x+w,y+h),4,fill=round(base.getpixel((x,y))*.927),outline=round(base.getpixel((x,y))*.75),width=2)
base.filter(ImageFilter.GaussianBlur(.58)).convert('RGB').save(g/'LineDMask.png')
