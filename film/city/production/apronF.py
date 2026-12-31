# SPDX-License-Identifier: MIT
from camD import *
from pbr import *
import pickle,shutil
from scipy.ndimage import gaussian_filter
v,f,m=pickle.load(open(g/'HotelBlock.pkl','rb'))
m=list(m);count=0
for i,k in enumerate(m):
 if k=='cement':
  p=v[list(f[i])]
  if np.linalg.norm(p.mean(0)[:2]-[371.8,588.25])<13 and p[:,2].min()>17.2:
   m[i]='ApronF';count+=1
  else:m[i]='Suite'
assert count
print('apron',count)
pickle.dump((v,f,m),open(g/'HotelBlockF.pkl','wb'))
# Tiled in the ground plane, 6 m field with joints, trowel grain, swept rubber.
rng=np.random.default_rng(461);N=2048
tex=np.array(Image.open(g/'SuiteBase.png').convert('RGB').resize((N,N)),dtype='f')
print('mean',tex.mean((0,1)))
xs=np.arange(N,dtype='f')/N*6
x=xs[None,:];y=xs[:,None]
a=x*.8+y*.6;b=x*.6-y*.8
fx=(a+.4)%1.2;fy=(b+.16)%.6;dc=np.minimum(np.minimum(fx,1.2-fx),np.minimum(fy,.6-fy))
gain=.91-.33*np.exp(-(dc/.005)**2)-.121*np.exp(-(dc/.031)**2)+.032*np.sin(np.floor((a+.4)/1.2)*14.1+np.floor((b+.16)/.6)*2.84)
for _ in range(16):
 x0,y0=rng.uniform(0,6,2);u=(x-x0+3)%6-3;v0=(y-y0+3)%6-3
 q=rng.uniform(-.95,-.48);s=math.cos(q)*u+math.sin(q)*v0;t=-math.sin(q)*u+math.cos(q)*v0+.07*s*s
 gain-=rng.uniform(.09,.33)*np.exp(-(s/rng.uniform(.33,1.25))**2-(t/rng.uniform(.032,.124))**2)*(.73+.17*np.sin(t*295)+.1*np.cos(t*526))
tex=tex-tex.mean((0,1));tex=(tex*1.45+np.array([167,159,146]))*gain[:,:,None]+rng.normal(0,4,(N,N,1))
img(tex).save(g/'ApronFBase.png')
for k in ['Norm','Mask']:shutil.copyfile(g/('Suite'+k+'.png'),g/('ApronF'+k+'.png'))
q=json.load(open(g/'pbr.json'));q['ApronF']=0;json.dump(q,open(g/'pbr.json','w'))
