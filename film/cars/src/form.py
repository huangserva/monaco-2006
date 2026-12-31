# SPDX-License-Identifier: GPL-3.0-or-later
import bpy,bmesh,math,json
from mathutils import Vector as V, Matrix
from math import *
from pathlib import Path
B=Path(__file__).resolve().parents[1]
def sp(x,n):return copysign(abs(x)**n,x)
palette={'Rosso':'df0d17','Azzurro':'289ff2','Sun':'ffcf14','Ocean':'07194a','Milk':'fafbfc','Rubber':'222328','Tread':'282a2e','Core':'0b0d10','Carbon':'22252a','Rim':'bcc2c9','Alloy':'565b62','Hot':'a27b56','Glass':'10192c','Chrome':'c7d3dd','Stop':'ff250a','Gold':'deac52','F_Number':'ffffff','R_Number':'ffffff',
'Pearl':'fffdf3','Sky':'71cfff','Seal':'16171b','Shadow':'08090a','Bolt':'b4ac98','Liner':'303238','Skid':'23272b','Machined':'989da1','Rotor':'545051','Wire':'36333b','Flank':'202327','Coal':'191c21','Lemon':'faeb39','DarkSteel':'333846','Tempered':'525d8e','Oxide':'7d4860','Orange':'ffa209','Teal':'229783','GlassEdge':'24365d','Tint':'526989','Camera':'ff1b10','Pad':'292929','NutR':'b02328','NutB':'244690','Pin':'f8e197','Light':'ec2809','HBlue':'1c52a5','Curb':'822020'}
palette.update(Rubber='383736',Tread='4a4744',Flank='302f2e',Channel='18191a',Sipe='242323',Harness='191a1b',MirrorPane='b8c9d9')
(B/'checks/palette.json').write_text(json.dumps(palette))
def start():
 global verts,faces,uvs,ids
 verts=[];faces=[];uvs=[];ids=[]
def grid(n,m,fn,mat,loop=False,tile=None,scale=(1,1),caps=False):
 off=len(verts);q=m if loop else m+1
 for i in range(n+1):
  for j in range(q):verts.append(tuple(fn(i/n,j/m)))
 if not tile and tile!=0 and scale==(1,1) and mat!='MirrorPane':
  def vv(i,j):return V(verts[off+i*q+(j%q)])
  ulen=sum((vv(i+1,m//3)-vv(i,m//3)).length for i in range(n))
  vlen=sum((vv(n//2,j+1)-vv(n//2,j)).length for j in range(m))
  scale=(max(.004,ulen/.512),max(.004,vlen/.512))
 def uv(u,v):
  if tile!=None:return (.006+u*.988,.006+v*.988)
  return (u*scale[0],v*scale[1])
 for i in range(n):
  for j in range(m):
   a=off+i*q+j;b=off+i*q+(j+1)%q
   faces.append((a,a+q,b+q,b));ids.append(mat(i/n,j/m) if callable(mat) else mat)
   u=i/n;v=j/m;w=(i+1)/n;z=(j+1)/m
   uvs.extend([uv(u,v),uv(w,v),uv(w,z),uv(u,z)])
 if caps:
  for i in [0,n]:
   faces.append(tuple(off+i*q+j for j in (range(q) if i==0 else reversed(range(q)))))
   ids.append(mat(i/n,0) if callable(mat) else mat)
   uvs.extend([(.5+.48*cos(tau*j/q),.5+.48*sin(tau*j/q)) for j in (range(q) if i==0 else reversed(range(q)))])
def finish(name,origin=(0,0,0)):
 if name.endswith('_Body'):
  import numpy as np
  x=np.array([v[0] for v in verts])
  for side,old,new in [(-1,-x.min(),2.225 if F else 2.275),(1,x.max(),2.320 if F else 2.525)]:
   t=np.clip((x*side-(1.77 if side==-1 else 1.59))/(.32 if side==-1 else .43),0,1)
   x+=side*t*(new-old)
  verts[:]=[(float(x[i]),v[1],v[2]) for i,v in enumerate(verts)]
 me=bpy.data.meshes.new(name);me.from_pydata(verts,[],faces);me.update()
 assert len(uvs)==len(me.loops)
 ob=bpy.data.objects.new(name,me);bpy.context.collection.objects.link(ob)
 slots=list(dict.fromkeys(ids))
 for s in slots:me.materials.append(bpy.data.materials[s])
 me.polygons.foreach_set('material_index',[slots.index(s) for s in ids])
 uv=me.uv_layers.new(name='UVMap');uv.data.foreach_set('uv',[e for pair in uvs for e in pair])
 bm=bmesh.new();bm.from_mesh(me);bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
 for fc in bm.faces:fc.smooth=len(fc.verts)==4
 for ed in bm.edges:
  if ed.is_manifold and ed.calc_face_angle(0.0)>.9:ed.smooth=False
 bmesh.ops.triangulate(bm,faces=[f for f in bm.faces if len(f.verts)>4])
 bm.to_mesh(me);bm.free();me.update()
 bpy.ops.object.select_all(action='DESELECT');ob.select_set(True);bpy.context.view_layer.objects.active=ob
 bpy.ops.export_scene.fbx(filepath=str(B/'models'/(name+'.fbx')),use_selection=True,object_types={'MESH'},mesh_smooth_type='FACE',use_tspace=True,axis_forward='-Y',axis_up='Z',apply_unit_scale=True,apply_scale_options='FBX_SCALE_ALL',bake_anim=False)
 ob.location=origin
 manifest[name]=[list(origin),len(me.vertices),sum(len(p.vertices)-2 for p in me.polygons),slots]
 print('PART',name,manifest[name],flush=True)
 return ob
def tube(a,b,r,mat='Carbon',s=None,n=18,flat=1):
 a,b=V(a),V(b);d=(b-a).normalized();x=d.orthogonal().normalized() if abs(d.z)>.97 else d.cross(V((0,0,1))).normalized();y=d.cross(x)
 grid(1,n,lambda u,v:a.lerp(b,u)+(x*cos(tau*v)+y*(flat*sin(tau*v)))*(r+((s if s!=None else r)-r)*u),mat,True,scale=((b-a).length/.512,r*12),caps=True)
def egg(c,r,mat,p=1):
 grid(14,24,lambda u,v:(c[0]+r[0]*sp(cos(pi*(u-.5))*cos(tau*v),p),c[1]+r[1]*sp(cos(pi*(u-.5))*sin(tau*v),p),c[2]+r[2]*sp(sin(pi*(u-.5)),p)),mat,True)
def interp(A,x):
 k=next((i for i in range(len(A)-1) if x<A[i+1][0]),len(A)-2)
 a,b=A[k:k+2];c=A[max(0,k-1)];d=A[min(len(A)-1,k+2)];dx=b[0]-a[0];t=max(0,min(1,(x-a[0])/dx))
 return [a[j]*(1-3*t*t+2*t**3)+b[j]*(3*t*t-2*t**3)+dx*((b[j]-c[j])/(b[0]-c[0])*t*(1-t)**2+(d[j]-a[j])/(d[0]-a[0])*t*t*(t-1)) for j in range(1,len(a))]
def loft(A,mat,p=.66,n=55,m=52,caps=True):
 def pos(x,a,dr=0):
  y,z,w,h=interp(A,x);return (x,y+(w+dr)*sp(cos(a),p),z+(h+dr)*sp(sin(a),p))
 grid(n,m,lambda u,v:pos(A[0][0]+(A[-1][0]-A[0][0])*u,tau*v),mat,True,scale=((A[-1][0]-A[0][0])/.512,max(p[3]+p[4] for p in A)*5.6),caps=caps)
 return pos
def foil(A,mat,sg=1,vertical=False,n=28,m=24,bend=.034):
 def point(u,v):
  y=A[0][0]+(A[-1][0]-A[0][0])*u;x,z,c,h,th=interp(A,y)
  t=(1-cos(tau*v))*.5
  X=x+c*(.5-t);Z=z+h*(t-.48)+th*sin(tau*v)*(1.3-t)-bend*min(.32,c)*sin(pi*t)
  return (X,sg*Z,y) if vertical else (X,sg*y,Z)
 grid(n,m,point,mat,True,caps=True)
 return point
def clamp(x,a=0,b=1):return max(a,min(b,x))
def curve(fun,r,mat='Seal',n=45,m=8,flat=1,loop=False):
 # Tube in a minimally rotating frame. Most lines here represent physical panel gaps.
 ps=[V(fun(i/n)) for i in range(n+1)];xx=[];yy=[]
 for i,p in enumerate(ps):
  tangent=(ps[min(n,i+1)]-ps[max(0,i-1)]).normalized()
  if not i:u=tangent.orthogonal().normalized()
  else:u=(xx[-1]-tangent*xx[-1].dot(tangent)).normalized()
  xx.append(u);yy.append(tangent.cross(u))
 def pt(u,v):
  i=round(u*n);a=tau*v
  return ps[i]+(xx[i]*cos(a)+yy[i]*(flat*sin(a)))*(r if not callable(r) else r(u))
 grid(n,m,pt,mat,True,caps=not loop)
def pointfit(A,u):
 return interp(A,A[0][0]+u*(A[-1][0]-A[0][0]))
def pipe(points,r,mat='Carbon',n=32,m=10,flat=1):
 curve(lambda t:pointfit([(i,*a) for i,a in enumerate(points)],t),r,mat,n,m,flat)
def disk(c,axis,r,depth,ma,segments=16):
 c=V(c);ax=V(axis).normalized();tube(c-ax*depth*.5,c+ax*depth*.5,r,ma,n=segments)
def bolt(c,axis,r=.0052,ma='Bolt',slot=True):
 c=V(c);z=V(axis).normalized();e=z.orthogonal().normalized();v=z.cross(e)
 disk(c,z,r*1.22,r*.25,'Seal',14)
 disk(c+z*r*.134,z,r,r*.30,ma,14)
 if slot:
  d=(e*.86+v*.48)*.66*r
  tube(c+z*r*.29-d,c+z*r*.29+d,r*.11,'Shadow',n=6)
def torus(c,axis,r,w,ma,n=48,m=10):
 c=V(c);z=V(axis).normalized();e=z.orthogonal().normalized();v=z.cross(e)
 grid(m,n,lambda u,t:c+(e*cos(t*tau)+v*sin(t*tau))*(r+w*cos(tau*u))+z*w*sin(tau*u),ma,True)
def ring3(profile,center,axis,ma,n=48,flat=1):
 c=V(center);z=V(axis).normalized();e=z.orthogonal().normalized();v=z.cross(e)
 def point(u,t):
  d,r=profile[round(u*(len(profile)-1))]
  return c+z*d+(e*cos(t*tau)+v*(flat*sin(t*tau)))*r
 grid(len(profile)-1,n,point,ma,True)
def polygon(points,direction,mat,bevel=0):
 # Solid extruded, triangulated curved-outline panel. Rim is a different face group.
 p=[V(x) for x in points];d=V(direction);N=len(points);k=len(verts)
 verts.extend(tuple(v) for v in p);verts.extend(tuple(v+d) for v in p)
 for j in range(2):
  f=tuple(range(k+N*j,k+N*(j+1)))
  faces.append(f if j else tuple(reversed(f)));ids.append(mat)
  for vid in faces[-1]:
   x,y,z=verts[vid];uvs.append(((x+.248*y)/.512,(z+.35*y)/.512))
 for j in range(N):
  i=(j+1)%N;faces.append((k+j,k+i,k+i+N,k+j+N));ids.append(mat)
  uvs.extend([(0,0),((p[j]-p[i]).length*2,0),((p[j]-p[i]).length*2,d.length*2),(0,d.length*2)])
def planeside(s,outline,y,th,mat):
 polygon([(x,s*y,z) for x,z in outline],(0,s*th,0),mat)
def ellipse_patch(surf,du,dv,ma,steps=36):
 def p(u,v):
  t=v*tau;return surf(du*max(.002,u)*cos(t),dv*max(.002,u)*sin(t))
 grid(5,steps,p,ma,True)
def bez(A,t):
 pts=[V(x) for x in A]
 while len(pts)>1:pts=[p.lerp(q,t) for p,q in zip(pts,pts[1:])]
 return pts[0]
def polish(c,axis,w,l,mat):
 ax=V(axis).normalized();k=V(c)
 ring3([(0,w*.85),(.2*l,w),(.85*l,w), (l,w*.875),(.9*l,w*.60),(.2*l,w*.59)],k,axis,mat,24)
 disk(k+ax*.08*l,axis,w*.72,.0015,'Core',20)
def mechanism():
 # One fixed local-X link mesh scaled to each animated wishbone and pushrod.
 start()
 A=[(0,.006,.005),(.033,.009,.008),(.076,.015,.007),(.145,.022,.0075),(.34,.024,.008),(.75,.020,.0065),(.906,.017,.006),(.95,.010,.007),(1.,.008,.005)]
 def blade(u,v):
  w,h=interp(A,u)
  return (u,w*cos(tau*v),h*sin(tau*v)*(1+.37*cos(tau*v)))
 grid(24,24,blade,'Carbon',True,scale=(1.14,.18),caps=True)
 for x,d in [(0,1),(1,-1)]:
  tube((x,0,0),(x+d*.052,0,0),.0107,'Machined',.0097,18)
  tube((x+d*.046,0,0),(x+d*.084,0,0),.0115,'DarkSteel',.0122,8)
  tube((x+d*.06,0,0),(x+d*.066,0,0),.0124,'Gold',n=14)
  tube((x+d*.081,0,0),(x+d*.102,0,0),.0139,'Alloy',.0153,18,flat=.65)
  grid(10,14,lambda u,v:(x+.018*cos(tau*v)*sin(pi*u),.012*sin(tau*v)*sin(pi*u),.011*cos(pi*u)),'Rim',True)
  disk((x,0,0),(0,0,1),.006,.029,'Alloy',8)
 finish(car+'_Link')
def suspension():
 # Chassis pickup plates, bolts and inspection holes where the inner ends exit the monocoque.
 for c,rr in rods.items():
  s=1 if c[1]=='L' else -1;front=c[0]=='F'
  for j,(a,b) in enumerate(rr):
   if front:
    x,y,z=a
    end=V(b)+V(wheel_xyz[c]);q=V(a)
    if q.z>interp(A,x)[1]+interp(A,x)[3]-.008:continue
    for k in range(22):
     y0,z0,w,h=interp(A,q.x)
     reach=w*max(.005,1-abs((q.z-z0)/h)**(2/.57))**(.57/2)
     q=q.lerp(end,clamp((reach-abs(q.y))/(.00001+abs(end.y-q.y)),0,.8))
    if q.y*s>.37:continue
    axis=(end-V(a)).normalized()
    tube(q-axis*.013,q+axis*.025,.024 if j!=4 else .02,'DarkSteel',.015,18,.74)
    tube(q+axis*.024,q+axis*.028,.016,'Rim',.014,16,.82)
    for dx in [-.019,.019]:bolt(q+V((dx,.005*s,.009)),(0,s,.14),.0034)
   else:
    d=V(b)+V(wheel_xyz[c])-V(a)
    tube(V(a),V(a)+d.normalized()*.108,.015,'DarkSteel',.013,16)

