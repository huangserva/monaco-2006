# SPDX-License-Identifier: MIT
from commonG import *

import os
colormats(RoomGGlintK='53636e',RoomGShadeK='63747d',RoomGMarineK='516367')
phaseTime=float(os.getenv('FLAG_SECONDS','0'))
s=open('bedJ.py').read().split("def spot(")[0]
s=s.replace("   for s in [-1,1]:","""   if j==3:
    extent=max(extent,.83+.13*(k%4))
    row(['RoomGGlintK','RoomGShadeK','RoomGMarineK'][k%3],x,y-2.688,z+1.568,dx-.236,.011,2.806)
   for s in [-1,1]:""")
s=s.replace("for j in range(5):","save('VoilesK')\nfor j in range(5):").replace('2.35,26.67])','2.35,27.16])\n cyl(\'silver\',pole-.46*up,.046,.492,24)').replace('ph=8.4*t','ph=-phaseTime*5.1+8.4*t').replace('1.423*t','1.423*t').replace("save('DraperyJ')","save('PavillonK')")
s=s.replace('1509,1,16','1509,1,64').replace('if i%14==0','if i%56==0').replace("save('ParterreJ')","save('ParterreK')")
exec(s,globals(),globals())
