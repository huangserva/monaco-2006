# SPDX-License-Identifier: MIT
from commonG import *

for suf in ['Base','Norm','Mask']:
 shutil.copy(geom/('TarmacEGH'+suf+'.png'),geom/('CinderH'+suf+'.png'))
opts=json.load(open(geom/'pbr.json'));opts['CinderH']=0;json.dump(opts,open(geom/'pbr.json','w'))
s=open('planterH.py').read()
s=s[s.index('for start,end,count'):s.index("tex=Path")]+s[s.index("pt,tt=pathG"):s.index('uv=[]')]+'uv=[]\n'+s[s.index("def plant("):]
s=s.replace('2.678+.022','2.659+.015').replace('.005*sin(2*a','.003*sin(2*a').replace("RoomGVoileH","RoomGVoileJ").replace("RoomGDoveH","RoomGDoveJ").replace("RoomGLinenH","RoomGLinenJ")
colormats(RoomGVoileJ='a9a393',RoomGDoveJ='908f88',RoomGLinenJ='9f9686',MyrtleJ='3e542c',LeavesJ='526633',HerbJ='73854f',SproutJ='969850')
s=s.replace('AsphaltG','CinderH').replace('pt(o,h)','pt(o+.12 if o>1 else o,h)').replace(".006)",".003)").replace('.008)', '.004)').replace('if i%10==0','if i%14==0')
s=s.replace('rot=.18+1.16*h+.12*typ','rot=.04+1.14*h+.031*typ').replace('alpha=rot+.53*t-.21*sin(h*pi)','alpha=rot+(.10 if typ!=1 else .18)*t-.25*sin(h*pi)+.07*np.sin(pi*t)').replace('(.055+np.sin(pi*t**1.37)**.51)','(.046+np.sin(pi*t**1.19)**.65)').replace('1.21 if d>.8 else 1','1.15 if d>.8 else 1').replace('rand.randrange(3),d+rand.uniform(-.094,.088)','rand.randrange(4),d+rand.uniform(-.122,.113)').replace('.52:continue','.47:continue').replace('.065,.159','.062,.151')
s=s.replace("np.save(geom","""# Mixed low-growing myrtle shoots near the back of the planter.
for i,d,w in [(613,1.02,.207),(643,.64,.141),(646,.84,.163),(683,1.16,.198),(701,.33,.104),(726,.76,.149),(740,.84,.108),(765,.43,.115),(589,.5,.122)]:
 p=spot(i,d)-.018*up
 for t in range(25):
  vec0=vec(2.399*t);z=rand.uniform(.45,1.07);a0=p+vec0*w*rand.uniform(.02,.33);b0=a0+vec0*w*(1.1-z)*1.57+up*z*w
  bar('MyrtleJ',a0,b0,.0039)
  for a in range(10):
   d0=vec(t*1.59+a*2.4);n0=np.cross(up,d0);sz=rand.uniform(.021,.046);o=a0+(b0-a0)*(.21+.078*a)
   direction=norm(d0+up*rand.uniform(.15,1.21));h0=np.cross(direction,n0)
   u=np.linspace(.004,.996,7)[:,None,None];al=np.linspace(0,tau,7)[None,:,None]
   leaf=o+sz*(u*direction+.29*np.sin(pi*u)**.7*(n0*np.cos(al)+.21*h0*np.sin(al))+.13*h0*np.sin(pi*u))
   skin(rand.choice(['MyrtleJ','LeavesJ','HerbJ'] if a<8 else ['SproutJ','HerbJ']),leaf)
save('LowMyrtleJ')
np.save(geom""")
s=s.replace("np.save(geom/","np.save(geom/").replace("save('LowMyrtleJ')","save('LowMyrtleJ')").replace("# Mixed","np.save(geom/'RosetteJ.npy',np.asarray(uv,dtype='f')[np.asarray(I)].reshape(-1,2))\nsave('RosetteJ')\n# Mixed")
s=s[:s.index("np.save(geom/'RosetteH")]+s[s.index("scene('H'"):]
for k in ['Parterre','Rosette','Drapery','GravelBed']:s=s.replace(k+'H',k+'J')
s=s.replace("'RosetteJ')\ncams","'RosetteJ','LowMyrtleJ')\ncams").replace("GPH9","GPHL")
s=s.split("scene('H'")[0]
open('generated_bed.py','w').write(open('refineH.py').readline()+s)
exec(s,globals(),globals())
