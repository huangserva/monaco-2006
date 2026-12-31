# SPDX-License-Identifier: MIT
from geo import *
# Hairpin look before eastern land reclamation
for name in ['TerraB','District0','District1','District2']:
 v,f,m=pickle.load(open(geom/(name+'.pkl'),'rb'))
 for t,c in zip(f,m):
  v1=v[list(t)]
  if c!='marina' and (v1[:,0]>397).all() and (v1[:,1]>548).all() and v1[:,1].max()<810 and v1[:,0].max()<630 and v1[:,1].mean()<v1[:,0].mean()*.94+351:continue
  face(c,*v1)
 save('H'+name)

