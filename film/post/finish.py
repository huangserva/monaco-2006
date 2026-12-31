# SPDX-License-Identifier: MIT
import sys,os,hashlib,json,subprocess,shutil,csv
from pathlib import Path

import cv2 as c
import numpy as np
c.setNumThreads(2)
ROOT=Path(__file__).resolve().parents[1]
D=ROOT/'build';dest=D/'movies'
for path in [dest,D/'work']:path.mkdir(exist_ok=True,parents=True)
def safe():
 if shutil.disk_usage(D).free<1024**3:raise RuntimeError('Output disk low')
counts=[0,72,72,36,84,72,48,48,84,60,72,48,60,108]
keys='- GPCD01LQ GPCD02PQ GPCD03ZQ GPCD04RQ GPHD05PQ GPHD06PQ GPHD07RQ GPTD08WQ GPTD09WQ GPTD10WQ GPPD11JFQ GPPD12UQ GPPD13VQ'.split()
def read(i,j):
 n=keys[i];f=D/'frames'/n/(n+'.%04d.png'%(1008+j));a=c.imread(str(f),1);assert a.shape==(2160,3840,3);return a
def look(a,i):
 b,g,r=map(lambda t:t.astype(np.float32),c.split(a));Y=.2126*r+.7152*g+.0722*b
 if i==4:
  w=np.clip((153-Y)/33,0,1)*np.clip((Y-25)/28,0,1)*np.clip((b-r-4)/17,0,1)*np.clip((72-b+r)/20,0,1)*np.clip((18-abs(2*g-r-b))/12,0,1)
  r+=(Y+1.-r)*w*.84;g+=(Y+1.-g)*w*.62;b+=(Y+2.-b)*w*.85
 elif i==6:
  w=np.clip((Y-8)/20,0,1)*np.clip((96-Y)/37,0,1)*np.clip((g-b+8)/10,0,1)*np.clip((g-r+8)/9,0,1)
  r+=3.6*w;g+=4.2*w;b+=3.35*w
  excess=np.clip((g-np.maximum(r,b)-13)/28,0,1)*np.clip((g-34)/56,0,1)
  g-=(g-Y)*.75*excess+g*.1*excess;r+=(Y-r)*.34*excess;b+=(Y-b)*.34*excess
 elif i in (8,9,10):
  chroma=np.maximum(np.abs(g-r),np.maximum(np.abs(b-g),np.abs(b-r)))
  w=np.clip((79-chroma)/30,0,1)*np.clip((r-b+2)/8,0,1)
  if i==8:
   w*=np.clip((Y-60)/70,0,1)*np.clip((252-Y)/38,0,1)
   d=Y*.081*w;r-=d;g-=d;b-=d
   lift=np.clip((Y-4)/24,0,1)*np.clip((123-Y)/78,0,1);r+=lift*(7.8+.071*r);g+=lift*(7.3+.058*g);b+=lift*(6.8+.044*b)
  if i==9:
   w*=np.clip((Y-60)/65,0,1)
   r+=(Y-r)*.32*w;g+=(Y-g)*.32*w;b+=(Y-b)*.32*w
  if i==10:
   w*=np.clip((Y-25)/38,0,1)*np.clip((173-Y)/46,0,1)
   r+=w*7.;g+=w*7.;b+=w*8.
 return np.clip(c.merge([b,g,r])+.5,0,255).astype('uint8')
def lut(i):
 out=D/'work'/(('conformG%02d.npy' if i==6 else 'conformV2%02d.npy')%i)
 if not out.exists():
  base=np.arange(256**3,dtype=np.uint32).reshape(4096,4096).view('uint8').reshape(4096,4096,4)
  li=np.vstack([look(x[:,:,:3],i) for x in np.split(base,16)])
  np.save(out,li.reshape(-1,3))
 return np.load(out,mmap_mode='r')
def grade(a,l):
 if l is None:return a
 r=a[:,:,2].astype(np.int32);r*=256;r+=a[:,:,1];r*=256;r+=a[:,:,0];return l[r]
def ease(t):
 x=min(1.,max(0.,t));return x*x*(3.-2.*x)
def loadtitle():
 t=c.imread(str(ROOT/'post/title.png'),-1);z=np.zeros_like(t);z[651:,1011:]=t[:-651,:-1011]
 assert z[:,:,3].sum()==t[:,:,3].sum()
 return z
def finish(a,t,j):
 if j>84:a=c.convertScaleAbs(a,alpha=1.-ease((j-84)/19.))
 if j>69 and j<105:
  p=t[1620:1830,2150:3640];r=a[1620:1830,2150:3640];w=p[:,:,3:4].astype('f')*(ease((j-69)/10.)*(1-ease((j-98)/7.))/255.)
  r[:]=np.clip(r*(1-w)+p[:,:,:3]*w+.5,0,255).astype(np.uint8)
 return a

def daylight(a):
 b=a[1610:]
 w=np.clip(np.arange(len(b),dtype='f')[:,None,None]/177.,0.,1.)
 target=grade(b,lut(4))
 b[:]=np.clip(b*(1-w)+target*w+.5,0,255).astype('uint8')
 return a

def hotel(a,j):
 assert a.shape[:2]==(2160,3840)
 y,x=np.ogrid[:1120,:3840];b=a[:1120]
 lm=c.cvtColor(b,c.COLOR_BGR2GRAY).astype('f')
 edge=np.interp(j,[0,34,71],[107,204,406])*6
 w=np.clip((x.astype('f')-edge+155)/178,0,1)*np.clip((1110-y.astype('f'))/179,0,1)
 w*=np.clip((lm-9)/46,0,1)*np.clip((174-lm)/52,0,1)
 w*=np.clip((49.-(b.max(axis=2).astype('f')-b.min(axis=2)))/25.,0,1)
 b[:]=np.clip(b+w[...,None]*np.array([6.,7.,8.],dtype='f')+.5,0,255).astype('uint8')
 return a

def canopy(a):
 h=a[175:1010,1690:];b,g,r=c.split(h.astype('f'))
 s=np.clip((g-r-23)/30,0,1)*np.clip((g-b-6)/17,0,1)*np.clip((g-63)/63,0,1)
 s=c.GaussianBlur(s,(9,9),1.6)
 h[:]=np.clip(h*(1.-s[:,:,None]*np.array([.154,.214,.102],dtype='f'))+.5,0,255).astype('uint8')
 return a

clip=lambda t:np.clip(t,0.,1.)
def polish(a,j):
 # Soft windows in normalised image space, timed before title and fade.
 h,w=a.shape[:2]
 if j<74:
  roi=a[:int(h*.485),:int(w*.51)]
  Y=c.cvtColor(roi,c.COLOR_BGR2GRAY).astype('f')
  y,x=np.ogrid[:len(roi),:roi.shape[1]]
  q=clip((.51-x.astype('f')/w)/.16)*clip((.485-y.astype('f')/h)/.16)
  q*=clip((74-j)/19.)*clip((118-Y)/62.)*clip((Y+6)/23)
  roi[:]=np.clip(roi+q[:,:,None]*np.array([6.4,7.7,8.2],dtype='f')+.5,0,255).astype('uint8')
 roi=a[:int(h*.201),int(w*.42):]
 y,x=np.ogrid[:len(roi),:roi.shape[1]];Y=c.cvtColor(roi,c.COLOR_BGR2GRAY).astype('f')
 q=clip((.201-y.astype('f')/h)/.098)*clip(x.astype('f')/w/.158)*clip((126-Y)/55.)*clip((Y-22)/24.)
 roi[:]=np.clip(roi+q[:,:,None]*3.85+.5,0,255).astype('uint8')
 if j>65:
  roi=a[int(h*.43):int(h*.835),:int(w*.38)]
  b,g,r=map(lambda x:x.astype('f'),c.split(roi));Y=.2126*r+.7152*g+.0722*b
  y,x=np.ogrid[:len(roi),:roi.shape[1]]
  q=clip(y.astype("f")/h/.064)*clip((.38-x.astype("f")/w)/.105)*clip((.405-y.astype("f")/h)/.05)*clip((j-65)/19.)
  q*=clip((b-r-5)/18)*clip((93-b+r)/26)*clip((Y-96)/42.)*clip((44-abs(b+r-2*g))/26.)
  roi[:]=np.clip(roi*(1.-.83*q[:,:,None])+(Y[:,:,None]+np.array([4.,2.,2.],dtype='f'))*(.83*q[:,:,None])+.5,0,255).astype('uint8')
 return a

def navy(a):
 b=a[710:];w=np.clip(np.arange(len(b),dtype='f')[:,None,None]/290.,0,1)
 target=grade(b,lut(4));b[:]=np.clip(b*(1-w)+target*w+.5,0,255).astype('uint8')
 h=a[:840,2100:];c0,c1,c2=c.split(h.astype('f'))
 s=np.clip((c0-c1-12)/11,0,1)*np.clip((c1-c2+2)/6,0,1)*np.clip((15-c1+c2)/6,0,1)*np.clip((139-c0)/36,0,1)*np.clip((c0-45)/30,0,1)
 s=c.GaussianBlur(s,(7,7),1.25)
 h[:]=np.clip(h*(1.-s[:,:,None]*np.array([.19,.143,.404],dtype='f'))+.5,0,255).astype('uint8')
 return a

def lift(i,j,a):
 # 11 is angled into shade. Offset the tree and crowd midtones, not the sky or white hulls.
 if i not in (11,12):return a
 h,w=a.shape[:2]
 t=np.arange(256,dtype="f")
 l=np.interp(t,[0,5,15,35,57,82,102,136,164,202,238,255],[0,0,4,14,20,22,20,13,8,4,0,0]).astype("uint8")
 gain=(1.06-.12*ease(j/47.)) if i==11 else .82-.72*ease((j-5)/53.)
 # protect saturated race livery, metals and whites
 y=c.cvtColor(a,c.COLOR_BGR2GRAY)
 b,g,r=c.split(a)
 chroma=c.subtract(c.max(c.max(b,g),r),c.min(c.min(b,g),r))
 col=c.LUT(chroma,np.interp(t,[0,24,64,88,165,255],[255,255,173,112,30,2]).astype('uint8'))
 wt=c.multiply(col,c.LUT(y,l),scale=1/255.)
 Y=np.linspace(0,1,h);k=gain*np.interp(Y,[0,.32,.55,.8,1],[1.31,1.29,.92,.76,.59])
 wt=c.multiply(wt,c.repeat(k.astype('f')[:,None],1,w),dtype=c.CV_8U)
 a=c.add(a,c.merge([wt,wt,wt]))
 if i==12:
  z=a[int(.51*h):,:int(.69*w)]
  b,g,r=c.split(z.astype('f'));y=.0722*b+.7152*g+.2126*r
  Y,X=np.ogrid[:len(z),:z.shape[1]]
  q=np.clip((b-r-6)/23.,0,1)*np.clip((91-b+r)/34.,0,1)*np.clip((y-96)/39.,0,1)*np.clip((42.-abs(b+r-2*g))/24.,0.,1.)
  q*=np.clip(Y.astype('f')/(.079*h),0.,1.)*np.clip((.69-X.astype('f')/w)/.1,0.,1.)*.82
  z[:]=np.clip(z*(1.-q[:,:,None])+(y[:,:,None]+np.array([4.,2.,2.],dtype='f'))*q[:,:,None]+.5,0.,255.).astype('uint8')
 return a

def finalFrame(i,j):
 a=read(i,j)
 if i in (4,5,6,8,9,10):a=grade(a,lut(4 if i==5 else i))
 if i==1:a=daylight(a)
 if i==2:a=hotel(a,j)
 if i==4:a=canopy(a)
 if i==11:a=navy(a)
 if i in (11,12):a=lift(i,j,a)
 if i==13:a=finish(polish(a,j),loadtitle(),j)
 return a
mix=Path(os.environ.get('MIX',ROOT/'audio/effects.wav'))
def encode(width):
 assert width in (1920,3840)
 label='定稿1080p' if width==1920 else '原生4K'
 tmp=dest/(label+'.working.mov')
 command=['ffmpeg','-v','error','-nostdin','-y','-f','rawvideo','-pix_fmt','bgr24','-s:v',str(width)+'x'+str(width*9//16),'-framerate','24','-i','-','-i',str(mix),'-map','0:v:0','-map','1:a:0','-vf','scale=out_color_matrix=bt709:out_range=tv:flags=lanczos+accurate_rnd+full_chroma_int,format=yuv420p','-c:v','libx264','-crf','13','-preset','medium','-threads','7','-profile:v','high','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-c:a','copy','-movflags','+faststart',str(tmp)]
 return subprocess.Popen(command,stdin=subprocess.PIPE),tmp,dest/('摩纳哥2006_36秒_'+label+'_mix.mov')
def verify(p,w):
 ss=json.loads(subprocess.check_output(['ffprobe','-v','error','-count_frames','-show_streams','-of','json',str(p)]))['streams'];v,s=ss
 assert [v[x] for x in ['width','height','r_frame_rate','nb_read_frames']]==[w,w*9//16,'24/1','864']
 assert float(v['duration'])==36.0==float(s['duration']) and s['sample_rate']=='48000' and s['channels']==2 and float(v['start_time'])==float(s['start_time'])==0.
 subprocess.run(['ffmpeg','-v','error','-xerror','-threads','4','-i',str(p),'-f','null','-'],check=True)
 def pcm(path):return hashlib.sha256(subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:a','-c:a','copy','-f','s24le','-'])).hexdigest()
 assert s['codec_name']=='pcm_s24le' and pcm(mix)==pcm(p)
 print('audio',w,pcm(p),flush=True)
 return {x:[a.get(x) for a in ss] for x in ('width','height','codec_name','duration','r_frame_rate','nb_read_frames','start_time','sample_rate','channels','color_space')}
if __name__=='__main__':
 streams={w:encode(w) for w in (1920,3840)}
 for i in range(1,14):
  for j in range(counts[i]):
   safe();a=finalFrame(i,j)
   streams[1920][0].stdin.write(c.resize(a,(1920,1080),interpolation=c.INTER_AREA).tobytes())
   streams[3840][0].stdin.write(memoryview(np.ascontiguousarray(a)).cast('B'))
  print('encoded',i,flush=True)
 for e,_,_ in streams.values():e.stdin.close()
 for w,(e,tmp,final) in streams.items():
  assert e.wait()==0 and not final.exists()
  proof=verify(tmp,w);tmp.rename(final)
  (D/'work'/('verifiedFinal%d.json'%w)).write_text(json.dumps(proof,indent=2))
  print(final,proof,flush=True)

 src=final
 mute=dest/'摩纳哥2006_36秒_原生4K_无声画面母版.mov'
 subprocess.run(['ffmpeg','-v','error','-n','-i',str(src),'-map','0:v:0','-an','-c:v','copy','-movflags','+faststart',str(mute)],check=True)
 def vhash(path):return subprocess.check_output(['ffmpeg','-v','error','-i',str(path),'-map','0:v:0','-c:v','copy','-f','hash','-']).decode().strip()
 assert vhash(src)==vhash(mute)
 ss=json.loads(subprocess.check_output(['ffprobe','-v','error','-show_streams','-of','json',str(mute)]))['streams']
 assert len(ss)==1 and ss[0]['nb_frames']=='864' and ss[0]['width']==3840
 print('silent identical video',vhash(mute),flush=True)
