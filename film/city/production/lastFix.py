# SPDX-License-Identifier: MIT
from proj13 import *
s=np.load(D/'track.npz');P=s['P'];W=s['W'];L=s['L'];tr=cKDTree(P[:,:2])
geo=D/'geo'
def save(n):
 pickle.dump((v,f,m),open(geo/(n+'.pkl'),'wb'),protocol=5)
def clearance(w):
 d,i=tr.query(w[:,:2]);return float((d-W[i]).min())
v,f,m=load('Canari')
for l,h,orig,j in [(159432,199440,[221,441,43.68],2022),(199440,239448,[216,443,43.68],2050),(389644,len(v),[218,442,43.68],2034)]:
 p=P[j].copy();p[:2]-=L[j]*7.65;p[2]-=.035
 v[l:h]+=p-orig
 base=v[l:l+48];base[base[:,2]<p[2],2]=p[2]-1.75
 print('palm',p,tr.query(p[:2])[0],clearance(base))
 assert tr.query(p[:2])[0]>=7.4
save('CanariRetour')
v,f,m=load('Palace2')
normal=np.array([np.sin(.628),np.cos(.628),0.])
for n in range(11):
 k=105035+1308*n;assert m[k]=='paving' and m[k+1307] in ('grass','petal','pine','leaf','palm','forest')
 w=v[f[k][0]:f[k+1307][-1]+1];d=max(0,n-5)*.478
 w-=d*normal
 ix=np.unique(np.array(f[k:k+6]).flatten());v[ix[v[ix,2]<44],2]=43.31
 print('garden',n,clearance(w));assert clearance(w)>.64
save('RetraitPalace')
v,f,m=load('RivageM')
for k in range(67862,68438,12):
 assert m[k:k+1][0]=='Riviera'
 ix=np.unique(np.array(f[k:k+6]).flatten());g=ix[v[ix,2]<20.2]
 assert len(g)>0
 q=clearance(v[ix])
 if q>.34:v[g,2]=14.0
 else:print('wall inside?',k,q)
save('RivageSol')
f=[];m=[];v=[]
def face(*a):
 f.append(tuple(range(len(v),len(v)+len(a))));v.extend(a);m.append('concrete')
def edge(j):
 p=P[j].copy();p[:2]-=L[j]*(W[j]+.155);p[2]+=.158
 return p,p-np.r_[L[j]*.38,0],p-np.r_[0,0,2.3]
for j in range(2961,3060):
 a,b,c0=edge(j);d,e,g=edge(j+1);face(a,b,e,d);face(a,d,g,c0)
v=np.asarray(v,np.float32);print('rail base',clearance(v));save('SousLisse')
