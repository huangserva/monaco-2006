# SPDX-License-Identifier: MIT
from commonG import *
v,f,m=loadmesh('RivageL')
# Recovered point edits, in original vertex order before orphan removal.
with np.load('inputs/shore_adjustment.npz',allow_pickle=False) as edits:
 assert len(v)==1686755
 v[edits['indices']]=edits['coordinates']
pickle.dump((v,f,m),open(geom/'RivageM.pkl','wb'),protocol=5)
