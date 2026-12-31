# SPDX-License-Identifier: GPL-3.0-or-later
def bush(c,r,shape,group):
 n=390 if shape else 290
 tw=Mesh();leaves=[Mesh() for _ in range(4)]
 for _ in range(n):
  v=V((U(-1,1),U(-1,1),U(-.85,1)))
  v.normalize()
  if shape:v/=max(abs(t) for t in v)
  axis=V((v.x*r[0],v.y*r[1],v.z*r[2]))*U(.84,1.03);tip=axis+V(c)
  tail=tip-axis*.51;middle=tip.lerp(tail,.41)+V((U(-.04,.04),U(-.04,.04),-.031))
  tube(tw,[tail,middle,tip],[.005,.003,.001],3)
  for j in range(10):
   p=middle.lerp(tip,j*.105)
   a=j*2.4+U(-.4,.4);d=(rad(a)+Z*U(-.68,1.28)+v*.39).normalized()*U(.045,.083);w=rad(a+pi/2)*U(.012,.023)
   m=choice(leaves if j>5 else leaves[:3]);k=len(m.v)
   m.v.extend([p,p+d*.35+w*.77,p+d*.73+w,p+d,p+d*.71-w,p+d*.32-w*.8,p+d*.54+Z*.012])
   m.f.extend([(k+t,k+(t+1)%6,k+6) for t in range(6)])
 tw.flush("Branchlets",black)
 for m,mat0 in zip(leaves,group):m.flush("Broadleaf hedge",mat0)
 if shape:box(c,(r[0]*1.56,r[1]*1.38,r[2]*1.42),group[0],.065)
 else:
  bm=bmesh.new();bmesh.ops.create_icosphere(bm,subdivisions=3,radius=1.)
  for v in bm.verts:v.co=V([a*b*.8 for a,b in zip(v.co,r)])
  data=b.data.meshes.new("Interior");bm.to_mesh(data);bm.free();ob=b.data.objects.new("Inner foliage",data);ob.location=c;collection.objects.link(ob);data.materials.append(group[0])
greens=[mat("Privet",s,.5) for s in ['1c2b18','2b421f','3a5022','667635']]
reds=[mat("Loropetalum",s,.52) for s in ['2b1821','453039','54323b','784654']]
for j in range(4):
 x0=xs[j];x1=xs[j+1];n=round((x0-x1-1.4)/.83);width=(x0-x1-1.4)/n
 for i in range(n):
  x=x0-.7-(i+.5)*width;red=i in (0,n-1) and j<3
  u=U(.46,.62) if red else U(.295,.333)
  bush((x,U(-.21,-.12),u*.93),((u if red else width*.56),u*1.12,u),not red,reds if red else greens)
for j in range(4,len(xs)-1):box(((xs[j]+xs[j+1])/2,0,.26),(xs[j]-xs[j+1]-1.5,.76,.52),greens[0],.065)
for j in range(13):instance(groups[(j+1)%4],(5-j*6.7,U(12,18),U(-1.81,-.79)),U(0,tau),U(.9,1.36))
for j in range(19):instance(groups[j%4],(8-j*4.7,U(7,10),U(-2.1,-1.31)),U(0,tau),U(.47,.80))
