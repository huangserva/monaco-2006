# SPDX-License-Identifier: MIT
from pathlib import Path
s=Path('streetV.py').read_text()
s=s[:s.index('for i in range(ix(1934)')].replace('1181,1197,1213,1229,1245,1261,1277,1293,1309','1324,1340,1356').replace('DescentV','EndRoadN').replace('descent.json','endtrees.json').replace('PrintGV','PrintGN').replace('1181,1299','1299,1355')
s+="""
for j,(x,y,k,theta) in enumerate([(287,706,6,.18),(309,699,8,.2),(333,706,5,.22),(353,705,7,.32)]):
 d=vec(theta)[:2];a=np.array([x,y]);facade(a+d*12,a-d*12,26,k,3.15,3.58,'paris')
save('RimN')
"""
Path('generated_tail.py').write_text(s)
