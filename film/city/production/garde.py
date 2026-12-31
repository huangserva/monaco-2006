# SPDX-License-Identifier: MIT
from proj13 import *
from rayRiv import first
s=np.load(D/'track.npz');P=s['P'];W=s['W'];L=s['L'];tr=cKDTree(P[:,:2]);geo=D/'geo'
def curb(j,x,h):
 p=P[j].copy();p[:2]-=L[j]*x;p[2]+=h
 return p
v,f,m=load('Canari')
roots=[(159432,199440,[221,441,43.68],2022,9.97),(199440,239448,[216,443,43.68],2050,7.65),(389644,len(v),[218,442,43.68],2034,9.16)]
for l,h,orig,j,dist in roots:
 p=curb(j,dist,-.036);v[l:h]+=p-orig;print(j,p,tr.query(p[:2])[0])
pickle.dump((v,f,m),open(geo/'CanariBord.pkl','wb'),protocol=5)
f=[];m=[];v=[]
def face(k,*a):
 f.append(tuple(range(len(v),len(v)+len(a))));v.extend(a);m.append(k)
def edge(j):
 return [curb(j,x,h) for x,h in ((W[j]+.14,-4),(W[j]+.14,.01),(6.5,.01),(6.5,.065),(6.64,.065),(6.64,-.02),(10.67,-.02),(10.67,.065),(10.82,.065),(10.82,.01),(11.5,.01),(11.5,-4))]
for j in range(1995,2069):
 u=edge(j);w=edge(j+1)
 for k in range(len(u)-1):face('earth' if k==5 else 'paving',u[k],u[k+1],w[k+1],w[k])
v=np.asarray(v,np.float32)
rows=[]
for _,_,orig,j,x in roots:
 p=curb(j,x,2);a=first(v,f,m,p,np.array([.00001,.00001,-1.]));assert a and abs(a[1][2]-P[j,2]+.02)<.01
 rows.append([*orig[:2],*a[1],round(tr.query(p[:2])[0],3),round(x-W[j]-.22,3),a[2]])
pickle.dump((v,f,m),open(geo/'JardinBord.pkl','wb'),protocol=5)
f=[];m=[];v=[]
for sg in [-1,1]:
 for j in range(1870,2052,2):
  def pt(h,w=0,i=j):return curb(i,sg*(W[i]+w),h)
  # Match the existing panel profile at s=1026 exactly.
  def sheet(z,t,w=0,g='Inox'):
   face(g,pt(z,w),pt(z,w,j+2),pt(t,w,j+2),pt(t,w))
  sheet(.08,.77);sheet(-.53,.094,.112,'concrete')
  face('silver',pt(.77),pt(.77,0,j+2),pt(.77,.08,j+2),pt(.77,.08))
  sheet(.08,.77,.08)
  if j%4==0:
   d=np.r_[L[j,1],-L[j,0],0.]*.06
   a=pt(-.1,.084);b=pt(-.1,.19);z=np.r_[0,0,.91]
   t=[a+d,a-d,b-d,b+d]
   for i in range(4):face('iron',t[i-1],t[i],t[i]+z,t[i-1]+z)
   face('iron',*[q+z for q in t])
for j in range(1870,2051):
 face('TarmacD',curb(j,W[j]+.4,0),curb(j+1,W[j+1]+.4,0),curb(j+1,-W[j+1]-.4,0),curb(j,-W[j]-.4,0))
v=np.asarray(v,np.float32)
q=np.unique(np.array([t for t,k in zip(f,m) if k!='TarmacD']));d,i=tr.query(v[q,:2]);print('nearest to edge',min(d-W[i]),'station',min(i),max(i));assert min(d-W[i])>-.005
orig,faces,labels=load('RoadE2C')
for sg in [-1,1]:
 for h in [.08,.77]:
  err=np.min(np.linalg.norm(orig-curb(2052,sg*W[2052],h),axis=1));print('join',sg,h,err);assert err<.0001
pickle.dump((v,f,m),open(geo/'RailsBord.pkl','wb'),protocol=5)
