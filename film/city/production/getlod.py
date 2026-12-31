# SPDX-License-Identifier: GPL-3.0-or-later
exec(open('ground.py').read())
for name in ['RoadEG'+k+'LOD' for k in 'CHTP']:
 v,a=read(D/(name+'.fbx'));np.savez(D/(name+'.npz'),v=v,a=a);print(name,len(a))
