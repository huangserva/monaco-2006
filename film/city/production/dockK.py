# SPDX-License-Identifier: MIT
from commonG import *

trees=json.load(open('trees.json'))
trees['P']=[t for t in trees['P'] if t[0] and not (-249<t[1]<-241 and 203<t[2]<208)]
for i in range(9):
 x=-245.6+i*1.68
 box('Suite',(x,208.2,3.48),(1.69,8.95,5.67))
 box('StoneD',(x,203.54,4.11),(1.72,.42,4.35))
 box('Suite',(x,203.34,6.26),(1.74,.73,.16))
 box('GlassC',(x,203.29,3.65),(1.44,.16,2.94))
 box('silver',(x,203.1,3.72),(.062,.12,2.85))
 box('AlloyF',(x,203.13,5.26),(1.69,.37,.21))
 for side in [-1,1]:box('Riviera',(x+side*.779,203.01,3.7),(.131,.55,3.11))
 if i%2==1:trees['P'].append([1+i%4,x,205.8,6.13,42*i,.51+.045*i])
 for j in (0,1,2,3):
  box('iron',(x+.42*j-.63,203.32,6.81),(.035,.042,.98))
 for h in (6.74,7.3):box('silver',(x,203.31,h),(1.69,.059,.06))
box('concrete',(-238.45,201.38,1.85),(16,5.5,.54))
# Raised apron underneath the receding handrail.
bar('StoneD',(-230.7,104.,1.45),(-228.32,141.74,1.45),1.48,1.11)
bar('Suite',(-230.7,104.,2.),(-228.32,141.74,2.),1.52,.09)
json.dump(trees,open('trees.json','w'));save('ArcadeK')
