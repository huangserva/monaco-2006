# SPDX-License-Identifier: MIT
from PIL import Image, ImageDraw,ImageFilter
import os,json,numpy as np
from pathlib import Path
d=Path(os.environ['D']);g=d/'geo';src=Path(os.environ['FILM'])/'city/maps'
def img(a):return Image.fromarray(np.clip(a,0,255).astype('uint8'))
def scan(name,srcid,col,strength,normal,rough,metal=0,dim=2048):
 def load(k):
  path=src/(srcid+'_'+k+'.jpg')
  if srcid=='leafy_grass':path=Path(os.environ['FILM'])/'city/maps'/('leafy_grass_'+dict(Diffuse='diff',Rough='rough',nor_gl='nor_gl')[k]+'_2k.jpg')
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
if __name__=='__main__':
 scan('Tarmac','asphalt_track',[99,97,92],.76,.45,.79)
 # stationary race line as longitudinal inverse wear mask, across entire apex
 x=np.linspace(-8,8,1024)[None,:];s=np.linspace(1060,1160,4096)[:,None]
 c=1.6-4.57*np.exp(-((s-1122)/12)**2)+.22*np.sin(s*.22)
 a=np.ones_like(x+s)
 for offset,width,strength in [(-.81,1.04,.136),(.81,1.04,.142),(0,2.5,.06),(-.87,.25,.049),(.87,.28,.043)]:
  a-=np.exp(-((x-c-offset)/width)**2)*strength*(.8+.18*np.cos(s*.17))
 base=img(255*a);dr=ImageDraw.Draw(base)
 for p in [[(106,2750),(145,2752),(160,2895),(219,3017),(194,3063),(197,3180),(215,3250)],[(741,2300),(762,2480),(755,2510),(784,2634),(780,2845),(798,3070),(790,3200),(747,3260),(765,3450)],[(411,3445),(445,3332),(469,3318),(450,3250),(454,3151)]]:
  dr.line(p,fill=169,width=2)
 base.filter(ImageFilter.GaussianBlur(.59)).convert('RGB').save(g/'LineMask.png')
