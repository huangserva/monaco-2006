# SPDX-License-Identifier: MIT
"""Convert trusted local intermediates only. Never unpickle downloaded files."""
from pathlib import Path
import numpy as np, os, sys, pickle
g=Path(os.environ["D"])/"geo"
assets=g.parent/"layers"
assets.mkdir(exist_ok=True)
for name in sys.argv[1:]:
 v,f,m=pickle.load(open(g/(name+'.pkl'),'rb'))
 v=np.asarray(v,dtype=np.float32)
 if (g/(name+'.npy')).exists():uv=np.load(g/(name+'.npy'))
 else:uv=None
 # Vector lettering in this project uses vertical triangles.
 rem=set()
 for j,(face,k) in enumerate(zip(f,m)):
  if len(face)==3 and k in ('gold','foam','cream','red','blue','GPRed','GunBlue','kerb','canopy','iron','gun','bronze','plaster','white','dark','Chalk','worn') and name not in ('Fanion2','Boats2','MountainB2','HillsideB2'):
   z=v[list(face)]
   if abs((z[1,0]-z[0,0])*(z[2,1]-z[0,1])-(z[1,1]-z[0,1])*(z[2,0]-z[0,0]))<.000024:rem.add(j)
 if rem:
  if uv is not None:uv=uv[np.repeat([j not in rem for j in range(len(f))],[len(t) for t in f])]
  m=[k for j,k in enumerate(m) if j not in rem];f=[t for j,t in enumerate(f) if j not in rem]
 m=['panel' if k.startswith('Banner') else k for k in m]
 slots=list(dict.fromkeys(m));lookup={n:i for i,n in enumerate(slots)}
 indices=np.fromiter((n for t in f for n in t),dtype=np.int32)
 keep,ix=np.unique(indices,return_inverse=True)
 payload=dict(vertices=v[keep],loops=ix.astype('i'),sizes=np.array(list(map(len,f)),dtype='i'),materials=np.array([lookup[k] for k in m],dtype='i'),slots=np.array(slots))
 if uv is not None:payload['uv']=uv
 np.savez_compressed(assets/(name+'.npz'),**payload)
