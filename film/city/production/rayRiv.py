# SPDX-License-Identifier: MIT
import numpy as np
def first(v,f,m,o,l):
 orig=np.array([a[0] for a in f]);best=1e3;ret=None
 for j in ([0,1] if max(map(len,f))>3 else [0]):
  k=np.array([len(a)>j+2 for a in f]);pts=v[np.array([[t[0],t[j+1],t[j+2]] for t,b in zip(f,k) if b])]
  a,b,c=pts.transpose(1,0,2);e=b-a;g=c-a
  h=np.cross(l,g);det=(h*e).sum(1)
  s=o-a;u=(s*h).sum(1)/(det+1e-11);q=np.cross(s,e);w=q@l/(det+1e-11);z=(g*q).sum(1)/(det+1e-11)
  d=np.where((u>=0)&(w>=0)&(u+w<=1)&(z>.01),z,1e4);i=np.argmin(d)
  if d[i]<best:best=d[i];ret=(round(best,3),np.round(o+best*l,3).tolist(),np.array(m)[k][i])
 return ret
