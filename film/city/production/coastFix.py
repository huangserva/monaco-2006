# SPDX-License-Identifier: MIT
from pathlib import Path
import json,os,numpy as np,pickle
D=Path(os.environ['D']);g=D/'geo'
from scipy.spatial import cKDTree
z=np.load(D/'track.npz');P=z['P'];L=z['L']
v,f,m=pickle.load(open(g/'SortieG.pkl','rb'));c=np.array([v[list(t)].mean(0) for t in f]);j=cKDTree(P[:,:2]).query(c[:,:2])[1]
d=((c[:,:2]-P[j,:2])*L[j]).sum(1)
keep=~((d>5.8)&(d<6.76)&(j>=4192)&(np.asarray(m)=='iron')&(c[:,2]-P[j,2]>.86))
print('Exterior railing faces',sum(~keep))
out=[(t,k) for t,k,take in zip(f,m,keep) if take]
pickle.dump((v,*zip(*out)),open(g/'SortieCove.pkl','wb'))
