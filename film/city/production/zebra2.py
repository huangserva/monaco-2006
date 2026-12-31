# SPDX-License-Identifier: MIT
from commonG import *
g=D/'geo';v,f,m=pickle.load(open(g/'RoadEGC.pkl','rb'))
keep=[]
for t,k in zip(f,m):
 p=v[list(t)]
 keep.append(not(k=='worn' and np.linalg.norm(p.mean(0)-P[2274])<7.3 and len(t)==4 and .47<np.linalg.norm(p[0]-p[-1])<.49))
print(len(f)-sum(keep))
np.save(g/'RoadE2C.npy',np.load(g/'RoadEGC.npy')[np.repeat(keep,list(map(len,f)))])
pickle.dump((v,*zip(*[(t,k) for t,k,b in zip(f,m,keep) if b])),open(g/'RoadE2C.pkl','wb'))
