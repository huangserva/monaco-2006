# SPDX-License-Identifier: GPL-3.0-or-later
import bpy as b, math,sys,time,os,random,json
from mathutils import Vector as V
from math import sin,cos,pi,tau
from random import uniform as U,choice,randint
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
b.ops.wm.read_factory_settings(use_empty=True)
scene=b.context.scene
Z=V((0,0,1))
def rad(a):return V((cos(a),sin(a),0))
def rgb(s):return tuple(((int(s[i:i+2],16)/255+.055)/1.055)**2.4 for i in (0,2,4))+(1,)
def node(kind,**kwargs):
 n=nt.nodes.new("ShaderNode"+kind)
 for k,v in kwargs.items():setattr(n,k,v)
 return n
def feed(n,idx,v):
 if isinstance(v,b.types.NodeSocket):nt.links.new(v,n.inputs[idx])
 else:n.inputs[idx].default_value=rgb(v) if type(v)==str else v
def mat(name,color,rough=.6):
 global nt,out,bs,coord
 m=b.data.materials.new(name);m.use_nodes=True;nt=m.node_tree;nt.nodes.clear()
 out=node('OutputMaterial');bs=node('BsdfPrincipled')
 feed(bs,0,color);feed(bs,'Roughness',rough);feed(out,0,bs.outputs[0])
 coord=node("TexCoord").outputs["Object"]
 return m
def noise(scale,detail=3,r=.60,dist=0,c=None):
 n=node("TexNoise")
 for k,v in [('Vector',coord if c is None else c),('Scale',scale),('Detail',detail),('Roughness',r),('Distortion',dist)]:feed(n,k,v)
 return n.outputs[0]
def ramp(x,items):
 n=node("ValToRGB");feed(n,0,x);r=n.color_ramp;r.elements.remove(r.elements[1])
 for i,(f,col) in enumerate(items):
  e=r.elements.new(f) if i else r.elements[0];e.position=f;e.color=rgb(col) if type(col)==str else (col,col,col,1)
 return n.outputs[0]
def mix(a,c,f=.5,mode='MIX'):
 n=node('MixRGB',blend_type=mode);feed(n,0,f);feed(n,1,a);feed(n,2,c);return n.outputs[0]
def bump(h,d,s,normal=None):
 n=node("Bump");feed(n,'Height',h);feed(n,'Distance',d);feed(n,'Strength',s)
 if normal is not None:feed(n,'Normal',normal)
 feed(bs,'Normal',n.outputs[0]);return n.outputs[0]
def stretch(vec,fac):
 n=node('VectorMath',operation='MULTIPLY');feed(n,0,vec);feed(n,1,fac);return n.outputs[0]
def barkmat():
 m=mat("Plane | flaking periderm",'685848')
 pos=stretch(coord,(1,1,.66))
 patches=mix(noise(4.9,6,.595,.16,pos),noise(11.4,5,.58,.24,pos),ramp(noise(1.7),[(.34,.12),(.66,.54)]))
 plate=ramp(patches,[(.28,'423d36'),(.405,'4a4436'),(.413,'766e5f'),(.51,'787463'),(.518,'918f79'),(.562,'9f977b'),(.569,'cdba80'),(.625,'c8ba87'),(.631,'b9a376'),(.7,'b29155')])
 grit=noise(76,5,.71,.2,stretch(coord,(1,1,.42)))
 crack=ramp(grit,[(.29,'292522'),(.375,'676256'),(.47,'bdb9ad'),(.58,'e9e7dd'),(.74,'ffffff')])
 large=noise(1.57,4,.63,.2,pos)
 z=node('SeparateXYZ');feed(z,0,coord)
 div=node('Math',operation='MULTIPLY');feed(div,0,z.outputs[2]);feed(div,1,.2)
 rise=ramp(div.outputs[0],[(.22,.045),(.68,.122),(.96,.52)])
 heart=ramp(large,[(.24,'463e35'),(.46,'736d5e'),(.62,'8c887a'),(.78,'93896e')])
 plate=mix(plate,heart,.16)
 weather=mix(plate,crack,.66,'MULTIPLY')
 pale=ramp(large,[(.20,'777668'),(.41,'949081'),(.52,'9b957e'),(.76,'c4b999')])
 feed(bs,0,mix(weather,pale,rise))
 feed(bs,'Roughness',ramp(large,[(.32,.44),(.65,.77)]))
 h=ramp(patches,[(.4,.94),(.413,.72),(.51,.72),(.518,.41),(.562,.41),(.57,.16),(.625,.16),(.63,.08)])
 n=bump(h,.006,.69);n=bump(grit,.0036,.52,n);bump(noise(410,2),.001,.46,n)
 return m
wood=barkmat()
twig=mat('Fine branches','473829')
feed(bs,0,ramp(noise(17),[(.27,'28221f'),(.48,'4e4032'),(.75,'897355')]))
stem=mat('Petioles','827638')
scar=mat('Exposed wood','54392c')
feed(bs,0,ramp(noise(74,5),[(.32,'211d1a'),(.48,'442e21'),(.69,'856542')]))
bump(noise(180),.003,.64)
blade=mat("Plane | living lamina",'475321',.47)
tex=node('TexImage',image=b.data.images.load(os.path.abspath('lamina.png')))
tex.image.colorspace_settings.name='Non-Color';tex.image.pack()
value=tex.outputs[0]
base=node('VertexColor',layer_name="Pigment").outputs[0]
facing=node('NewGeometry').outputs["Backfacing"]
green=mix(base,'adba89',mix('000000','bcbcbc',facing))
veins=ramp(value,[(.24,'5f553a'),(.46,'b2b396'),(.56,'f1f4da'),(.75,'fffde4')])
col=mix(green,veins,.86,'MULTIPLY')
col=mix(col,'cad180',ramp(value,[(.58,0),(.76,.34),(1,.80)]))
feed(bs,0,col);feed(bs,'Specular IOR Level',.37)
feed(bs,'Roughness',mix('818181','c3c3c3',facing))
bump(value,.0012,.48);feed(bs,'Coat Weight',.14);feed(bs,'Coat Roughness',.22)
trans=node('BsdfTranslucent');feed(trans,0,mix(col,'97ac4f',.39))
sh=node('MixShader');feed(sh,0,.36);feed(sh,1,bs.outputs[0]);feed(sh,2,trans.outputs[0]);feed(out,0,sh.outputs[0])
class Mesh:
 def __init__(self):self.v=[];self.f=[]
 def flush(self,name,m,smooth=True):
  me=b.data.meshes.new(name);me.from_pydata(self.v,[],self.f);me.materials.append(m);me.update()
  if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
  ob=b.data.objects.new(name,me);collection.objects.link(ob);self.v=[];self.f=[]
  return ob
def tube(mesh,pts,radii,n,rag=.0):
 v=mesh.v;f=mesh.f;start=len(v);x=None
 for i,(p,r) in enumerate(zip(pts,radii)):
  t=(pts[min(len(pts)-1,i+1)]-pts[max(0,i-1)]).normalized()
  if x is None:x=t.orthogonal().normalized()
  y=t.cross(x).normalized();x=y.cross(t)
  idx=len(v)
  for j in range(n):
   a=tau*j/n;d=1+rag*(.53*sin(5*a+i*.32)+.34*sin(9*a+i*.43)+.42*sin(3*a-i*.19)+U(-.15,.15))
   v.append(p+(x*cos(a)+y*sin(a))*r*d)
   if i:
    k=idx+j;l=idx+(j+1)%n;f.append((k-n,l-n,l,k))
 if n>=6:f.extend([tuple(range(start+n-1,start-1,-1)),tuple(range(idx,idx+n))])
def limb(mesh,p,q,r,s,bow,n,steps,rough=.08):
 vec=q-p;pts=[];rr=[]
 for i in range(steps+1):
  t=i/steps;a=sin(pi*t);pts.append(p+t*vec+a*(bow+V([U(-1,1) for _ in range(3)])*(.022*vec.length)))
  rr.append((r+(s-r)*t)*(1+rough*U(-.7,.7)))
 tube(mesh,pts,rr,n,rough)
 return pts
def wound(p,d,r):
 d=d.normalized()
 tube(core,[p,p+d*r*.73,p+d*r*1.19,p+d*r*1.37],[r*1.12,r*1.02,r*.97,r*.81],28,.087)
 tube(cuts,[p+d*r*1.28,p+d*r*1.407,p+d*r*1.39,p+d*r*1.382,p+d*r*1.383,p+d*r*1.386,p+d*r*1.381,p+d*r*1.377],[r*.70,r*.635,r*.58,r*.56,r*.49,r*.38,r*.31,r*.23],46,.08)
def fuse(ob):
 b.context.view_layer.objects.active=ob;ob.select_set(True)
 ob.data.remesh_voxel_size=.009
 b.ops.object.voxel_remesh()
 mod=ob.modifiers.new("Cambium","SMOOTH");mod.factor=.82;mod.iterations=7
 b.ops.object.modifier_apply(modifier=mod.name)
 mod=ob.modifiers.new('Reduction','DECIMATE');mod.ratio=.29
 b.ops.object.modifier_apply(modifier=mod.name)
 ob.data.polygons.foreach_set('use_smooth',[True]*len(ob.data.polygons))
 ob.select_set(False)

import numpy as np
half=[(.135,-.031),(.235,.014),(.31,-.018),(.301,.036),(.43,.065),(.52,.139),(.391,.179),(.328,.238),(.395,.27),(.545,.285),(.501,.334),(.58,.439),(.551,.449),(.61,.63),(.464,.558),(.421,.589),(.356,.508),(.263,.485),(.198,.51),(.169,.62),(.234,.717),(.145,.698),(.092,.819),(.062,.808)]
outline=[(0,0)]+half+[(0,1)]+[(-x,y) for x,y in half[::-1]]
palette=[rgb(s) for s in ('274328','36572a','395d2c','536d30','3b6129','557032','597731','718836','819242','a2ad4a')]
rnd=random.Random(94)
lengths=[]
widths=[]
def leaf(p,a,size,tilt,hue,detail):
 y=rad(a)*cos(tilt)+Z*sin(tilt);x=rad(a-pi/2);z=x.cross(y)
 roll=U(-.92,.92);x,z=x*cos(roll)+z*sin(roll),z*cos(roll)-x*sin(roll)
 base=p+(rad(a)+Z*U(-.46,.85))*size*U(.31,.58)
 tube(stems,[p,base],[.0015,.0008],4 if detail else 3)
 idx=len(foliage.v)
 wid=U(.89,1.07);bend=U(.12,.48);curl=U(-.16,.39);phase=U(0,tau)
 color=palette[max(0,min(9,hue+choice([-2,-1,0,0,0,1,1,2])))]
 if rnd.random()<.018:color=rnd.choice([rgb("bfa441"),rgb("a68b36"),rgb("aa982e")])
 contour=outline
 if not detail:contour=[outline[j] for j in (0,2,5,6,8,10,12,14,16,18,20,21,23,25,27,29,30,32,34,36,38,40,42,44,45,48)]
 count=len(contour)
 lengths.append(size);widths.append(size*1.22*wid)
 if detail:
  rings=8
  for i in range(rings+1):
   for j,(u,v) in enumerate(contour if i else [(0,.31)]):
    u*=i/rings;v=.31+(v-.31)*i/rings
    uv.append((.5+u/1.5,(.16+v)/1.24));colors.append(color)
    h=abs(u)*curl+.06*sin(phase+8*u+5*v)*(abs(u)+.23*v)+.018*sin(24*v+phase+u*7)*abs(u)+.016*sin(u*25+v*19)*((i/rings)**3)+.035*math.exp(-28*abs(u))*sin(pi*v)
    foliage.v.append(base+size*(x*(u*wid)+y*v+z*h-Z*(v*v*bend)))
    if i:
     k=idx+1+(i-1)*count+j;l=idx+1+(i-1)*count+(j+1)%count
     foliage.f.append((idx,k,l) if i==1 else (k-count,k,l,l-count))
  return
 for j,(u,v) in enumerate([(0,.31)]+contour):
  uv.append((.5+u/1.5,(.16+v)/1.24));colors.append(color)
  h=abs(u)*curl+.058*sin(phase+8*u+5*v)*(abs(u)+.23*v)+U(-.011,.011)*(abs(u)+v)
  foliage.v.append(base+size*(x*(u*wid)+y*v+z*h-Z*(v*v*bend)))
  if j:foliage.f.append((idx,idx+j,idx+1+j%count))
def shoot(p,d,n,hue,detail=False):
 end=p+d;parts=limb(shoots,p,end,.0048 if detail else .0038,.0011,-Z*.041,6 if detail else 4,n,.055)
 a=U(0,tau);m=U(.097,.140)
 for i,q in enumerate(parts[1:]):
  a+=U(2.47,3.56)
  if detail:a=-1.33+(-1 if i%2 else 1)*1.17+rnd.uniform(-.34,.34)
  leaf(q,a,m*U(.86,1.09)*(1-.2*(i/n)**3),U(-.98,.51),hue+(i>n*.7),detail)
def crown(p,d):
 for j in range(5 if style==2 else 9):
  a=U(-pi,pi);v=(rad(a)*U(.36,1.00)+d*.44+Z*U(-.4,1.05)).normalized()
  q=shape(p+v*U(.49,.99));parts=limb(branches,p,q,.015,.004,-Z*U(.025,.14),6,5)
  hue=randint(1,6)
  for i in range(2,6):
   v2=(v*.65+rad(a+i*2.4)*.74+Z*U(-.71,.78)).normalized()
   shoot(parts[i],shape(parts[i]+v2*U(.32,.67))-parts[i],randint(7,11),hue)
flake=mat("Old lifted scales","645948",.63)
feed(bs,0,ramp(noise(32,5,.66),[(.3,"494236"),(.54,"786e5c"),(.75,"98886b")]))
bump(noise(133,4),.0021,.76)
def flakes(ob,h,lean):
 from mathutils.bvhtree import BVHTree
 bv=BVHTree.FromObject(ob,b.context.evaluated_depsgraph_get())
 mm=Mesh();rr=random.Random(386);un=rr.uniform
 for i in range(505):
  a=un(-pi,pi);d=rad(a);w=rad(a+pi/2)
  t=un(.07,h+.38);c=V((lean*t/h,0,t))+d*.47
  p,n,_,_=bv.ray_cast(c,-d,.44)
  if not p or n.dot(d)<.62:continue
  length=un(.018,.095);wide=length*un(.19,.53)
  curl=un(.002,.009);drift=un(-.45,.45)
  last=None
  for j in range(9):
   v=j/8;b0=c+Z*(length*v)+w*(drift*v*length);width=wide*(.37+.63*sin(v*pi))*un(.56,1.29)
   for l in range(5):
    x=l/2-1
    loc,normal,_,_=bv.ray_cast(b0+w*x*width+Z*un(-.0025,.0025),-d,.44)
    if not loc or (loc-p).length>length*1.55:loc=p+Z*(v*length)+w*x*width;normal=n
    mm.v.append(loc+normal*(curl*(v**3)*(.8+.35*x)+.00032-.0015*(1-v)**4))
    k=len(mm.v)-1
    if j and l:mm.f.append((k-6,k-5,k,k-1))
 o=mm.flush('07 | lifting scales',flake);m=o.modifiers.new('Cork edge','SOLIDIFY');m.thickness=.00073
 b.context.view_layer.objects.active=o;b.ops.object.modifier_apply(modifier=m.name)
def pendant(tips,k):
 state=random.getstate();random.seed(617+k)
 chosen=[]
 for p,d in sorted(tips,key=lambda v:v[0].z+U(-.8,.8)):
  if p.z>6.4 or math.hypot(p.x,p.y)<2.08 or p.y< -3.32:continue
  if any((p-c).length<1.03 for c in chosen):continue
  chosen.append(p);v=V((p.x,p.y,0)).normalized()
  end=p+v*U(.18,.47);end.z=max(U(3.06,3.94),p.z-U(.91,1.65))
  path=limb(branches,p,end,.014,.003,v*.19,6,6)
  for i in [3,4,5,6]:
   shoot(path[i],rad(i*2.4)*U(.25,.4)-Z*U(.17,.36),randint(6,8),3)
  if len(chosen)==11:break
 random.setstate(state)
def shape(p):
 p=p.copy();r=math.hypot(p.x,p.y)
 limit=[4.4,4.84,2.02,4.18][style]+.16*sin(3*math.atan2(p.y,p.x)+style)
 if r>limit:
  f=(limit+(r-limit)*.42)/r;p.x*=f;p.y*=f
 top=cap-.095*r*r
 if p.z>top:p.z=top+.37*(p.z-top)
 floor=3.44+1.44*max(0,min(1,(-p.y-.26)*1.20))
 if p.z<floor:p.z=floor-.23*(floor-p.z)
 return p
def tree(k):
 global cap,style
 style=k;lengths.clear();widths.clear()
 global collection,core,cuts,foliage,branches,shoots,stems,uv,colors
 random.seed([372,954,612,792][k])
 collection=b.data.collections.new('Platanus %02d'%(k+1));scene.collection.children.link(collection)
 core,cuts,foliage,branches,shoots,stems=[Mesh() for _ in range(6)];uv=[];colors=[]
 h=[3.14,3.31,3.09,3.24][k];cap=h+[6.67,5.72,5.25,6.95][k];lean=[.04,-.31,.29,-.155][k]
 top=V((lean,.011,h))
 ps=[V((lean*t+.034*sin(t*7),.019*sin(t*8),t*h)) for t in (-.06,0,.04,.09,.18,.28,.38,.49,.57,.68,.77,.84,.90,.96,1,1.035)]
 if k==2:
  tips=[]
  def axis(z):return V((.04*sin(1.79*z)+.024*z,.046*sin(z*2)-.011*z,z))
  pts=[axis(z) for z in (-.09,0,.09,.24,.63,1.12,1.7,2.34,2.90,3.24,3.66,4.35,4.9,5.46,5.99,6.46,7.02,7.47)]
  tube(core,pts,[.156,.146,.125,.109,.099,.092,.089,.086,.081,.081,.072,.067,.056,.049,.045,.037,.027,.021],25,.055)
  wound(axis(2.92)+V((0,-.064,0)),V((.1,-.86,.35)),.034)
  for i in range(16):
   z=3.13+i*.253;a=2.4*i+U(-.28,.28);d=rad(a);w=rad(a+pi/2)
   p=axis(z);q=p+d*U(.35,.68)+Z*U(.51,.93);r=q+d*U(.24,.73)+Z*U(.37,1.13)
   if i>12:r.z-=.51
   limb(core,p,q,.049-.0016*i,.024,w*U(-.14,.14),11,6,.06)
   path=limb(branches,q.lerp(p,.046),r,.026,.011,-Z*.10,7,6)
   for j in range(1,7):
    e=(rad(a+j*2.45)*.69+Z*U(.3,1)+d*.47).normalized()
    t=shape(path[j]+e*U(.39,.96))
    limb(branches,path[j],t,.016,.007,w*.048,6,4)
    tips.append((t,e))
 else:
  tube(core,ps,[.33,.312,.279,.253,.231,.217,.213,.212,.205,.213,.225,.227,.246,.29,.295,.214],48,.083)
  for j in range(9):
   d=rad(j*2.4);tube(core,[ps[4]+d*.14,ps[2]+d*.234,d*U(.38,.61)-Z*.066],[.067,.099,.05],12,.14)
  wound(top+V((-.075,-.183,-.24)),V((-.37,-1,.45)),.088)
  wound(top+V((.16,-.081,-.07)),V((1,-.52,.84)),.062)
  tips=[]
  arms=[5,4,6,5][k];rot=[.31,.6,-.22,.04][k];width=[1,1.13,.90,1.03][k];height=[1,.83,1.27,1.10][k]
  for i in range(arms):
   a=rot+tau*i/arms+U(-.24,.24);e=rad(a);w=rad(a+pi/2)
   p=top-Z*U(.04,.28);elbow=p+e*U(.45,.92)+Z*U(.55,1.01)+w*U(-.21,.21)
   knuckle=elbow+rad(a+U(-.49,.49))*U(.25,.83)+Z*U(.42,1.17)
   thick=U(.121,.163)
   limb(core,p,elbow,thick*1.23,thick,-Z*.09+w*U(-.09,.09),21,6)
   limb(core,elbow-e*.04-Z*.05,knuckle,thick,thick*.84,w*U(-.15,.15),19,7)
   wound(knuckle-Z*.055,e*.44+Z,.104)
   for j in range(4):
    side=(j-1.5)*.61+U(-.19,.19)
    fr=elbow if (j==0 and i%2==0) else knuckle-Z*.073
    dir0=rad(a+side)
    q=fr+dir0*U(.32,.86)*width+Z*U(.48,1.06)
    target=rad(a+side*.67)*U(2.55,3.62)*width+Z*(h+U(2.54,3.86)*height)
    if j==2:target=rad(a+.38)*U(.88,1.78)+Z*(h+U(4.89,5.54)*height)
    if j==0:target.z-=.59
    mid=q.lerp(target,.5)+w*U(-.35,.35)+Z*U(-.27,.23)
    limb(core,fr,q,.082,.049,dir0*-.064,13,5)
    parts=limb(branches,q.lerp(fr,.056),mid,.053,.034,rad(a+1)*U(-.13,.13),9,4)
    parts+=limb(branches,mid,target,.035,.019,dir0*U(-.2,.13),8,4)[1:]
    for s in range(3,9):
     v=(rad(a+side+s*2.42)*U(.6,1.0)+Z*U(-.24,1.09)+dir0*.56).normalized()
     t=shape(parts[s]+v*U(.42,1.16))
     limb(branches,parts[s],t,.024,.011,-Z*.082,7,4)
     tips.append((t,v))
 ob=core.flush('01 | bole & pollards',wood);fuse(ob)
 if k!=2:flakes(ob,h,lean)
 cuts.flush('02 | pruning cuts',scar,False)
 for p,d in tips:crown(p,d)
 if k!=2:pendant(tips,k)
 if k==0:
  p=top+V((.136,-.11,-.19));q=p+V((.245,-.18,.14))
  limb(branches,p,q,.019,.009,V((.05,0,-.037)),9,5)
  for d in [(.324,-.02,.294),(.302,-.06,-.164),(-.046,-.14,.252)]:shoot(q,V(d),4,5,True)
 branches.flush('03 | laterals',twig);shoots.flush('04 | shoots',twig);stems.flush('05 | petioles',stem)
 o=foliage.flush("06 | palmate blades",blade)
 me=o.data;indices=np.empty(len(me.loops),dtype=np.int32);me.loops.foreach_get('vertex_index',indices)
 me.uv_layers.new(name='Lamina').data.foreach_set("uv",np.asarray(uv,dtype='f')[indices].ravel())
 me.color_attributes.new("Pigment",'BYTE_COLOR','POINT').data.foreach_set("color",np.asarray(colors,dtype='f').ravel())
 me.update()
 vc=np.array([list(v.co) for v in me.vertices])
 b.context.view_layer.update()
 print('TREE',k, 'LEAVES',len(lengths),'LENGTH_CM',np.percentile(lengths,[0,50,100])*100,'WIDTH_CM',np.percentile(widths,[0,50,100])*100,'ROAD_MIN',min(min(v.co.z for v in o.data.vertices if v.co.y< -1.18) for o in collection.objects if o.dimensions.y>3 and min(v[1] for v in o.bound_box)<-1.18),'BOUNDS',vc.min(axis=0),vc.max(axis=0),'POLYS',sum(len(o.data.polygons) for o in collection.objects),'TRIS',sum(len(o.data.loop_triangles) for o in collection.objects),flush=True)
 collection.asset_mark()
 return collection
rnd0=rnd
for k in map(int,sys.argv[sys.argv.index('--')+1:]):
 rnd=random.Random(94+k)
 group=tree(k);b.data.libraries.write(os.path.abspath('A%d.blend'%(k+1)),{group},fake_user=True,compress=True)
