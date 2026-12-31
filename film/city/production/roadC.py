# SPDX-License-Identifier: MIT
from geo import *
import sys
nm=sys.argv[1]
v,faces,m=pickle.load(open(geom/'CTrack3600.pkl','rb'))
for t,k in zip(faces,m):
 if k=='asphalt':continue
 V0={'grit':'Tarmac'}
 if nm!='TarmacC':V0.update(zinc='Inox',red='CurbRed')
 face(V0.get(k,k),*v[list(t)])
if nm!='TarmacC':exec(open('bolts.py').read(),globals())
np.save(geom/(nm+'.npy'),tree.query(np.array([V[t[0]][:2] for t in I]))[1])
save(nm)
if nm=='TarmacC':
 v,fac,m=pickle.load(open(geom/'PlaceK.pkl','rb'))
 for t,k in zip(fac,m):
  if k not in ('grit','graphite'):face(k,*v[list(t)])
 save('PlaceM')
