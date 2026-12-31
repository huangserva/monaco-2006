# SPDX-License-Identifier: MIT
from redEdge import *
from pathlib import Path
import shutil
v,t,ms=pickle.load(open(D/'geo/FullP11.pkl','rb'))
ar=np.loadtxt(D/'work/circuitSeats11.csv',delimiter=',',skiprows=1)
q=proj(ar[:,:3]+[0,0,1.2])
drop=(q[:,0]>1790)&(q[:,1]>174)&(q[:,2]>0)&(q[:,2]<65)&np.isin(ar[:,6],[2,3])
assert drop[34] and 10<drop.sum()<150
keep=np.repeat(~drop,ar[:,5].astype(int));lookup=np.cumsum(keep)-1;ff=[];mm=[]
for row,k in zip(t,ms):
 if keep[row[0]]:ff.append(tuple(lookup[list(row)]));mm.append(k)
pickle.dump((v[keep],ff,mm),open(D/'geo/SafeRed.pkl','wb'),protocol=5)
