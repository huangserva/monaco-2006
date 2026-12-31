# SPDX-License-Identifier: MIT
"""The public boards retain the panel geometry and use the two city names."""
from geo import *
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from boards import LABELS
extra={}
def sign(p,d,label,l,h,c,text):
 # No glyph geometry on facades. Textured trackside panels are laid out below.
 d=norm(d)
 box(c,np.array(p),(l,.066,h),atan2(d[1],d[0]))
def panel(p,d,label,l,h,c,text):
 d=norm(d);out=np.cross(d,up);p=np.array(p);r=atan2(d[1],d[0])
 name=LABELS[0 if c in ('red','GPRed') else 1]
 box('GPRed' if name==LABELS[0] else 'GPGreen',p-out*.014,(l,.024,h),r)
 a=d*l*.5;b=up*h*.5
 face('panel',p-a-b,p+a-b,p+a+b,p-a+b)
 for u in [-1,1]:
  for v in [-1,1]:box('silver',p+u*(a-.034*d)+v*(b-.034*up)+out*.002,(.018,.004,.018),r)
