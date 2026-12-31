# SPDX-License-Identifier: MIT
from camD import *
import pickle
g=D/'geo'
v,f,m=pickle.load(open(g/'Epingle.pkl','rb'))
keep=np.ones(len(f),bool)
for i,(t,k) in enumerate(zip(f,m)):
 if k in ('GPRed','GPGreen') and v[list(t),0].mean()>382 and 578<v[list(t),1].mean()<589:
  if m[i:i+6]==[k]*6:keep[i:i+30]=False
f,m=zip(*[(t,k) for t,k,u in zip(f,m,keep) if u])
pickle.dump((v,f,m),open(g/'HotelBlock.pkl','wb'))
