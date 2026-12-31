# SPDX-License-Identifier: MIT
from commonG import *
v,f,m=loadmesh('BordureF')
pickle.dump((v,f,['terra' if k=='slate' else k for k in m]),open(geom/'BordureG.pkl','wb'),protocol=5)
