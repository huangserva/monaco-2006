# SPDX-License-Identifier: MIT
from geo import *
# Open arcade that supports the uphill pavement beyond the north edge of the course
for i in range(ix(2256),ix(2552),10):
 at,row=frame(road(i,-W[i]-1.37),atan2(*T[i][::-1]))
 row('shade',2.5,-.66,3.04,5.09,1.21,6.17)
 row('glass',2.5,.02,2.35,4.63,.14,3.92)
 for j in range(11):
  lo=j*pi/11;hi=(j+1)*pi/11
  def pt(t,d):return at(2.5+d*cos(t),.17,3.62+d*.72*sin(t))
  face('glass',at(2.5,.17,3.62),pt(lo,2.18),pt(hi,2.18))
  face('plaster',pt(lo,2.18),pt(hi,2.18),pt(hi,2.4),pt(lo,2.4))
 row('plaster',.11,.16,1.97,.49,.63,4.28)
 row('cream',2.52,.11,5.98,5.08,1.58,.37)
 row('iron',2.5,.68,6.89,5.15,.069,.082)
 for j in range(5):row('iron',j,.68,6.45,.04,.05,.91)
 if i%20<10:
  cyl('wood',at(1,-1,6.1),.18,2.99,8)
  for j in range(4):bush(at(1,-1,8.23)+vec(j*1.58)*1.3,1.91,2.45)
for j in range(26):
 i=ix(2548+j*3.7)
 p=road(i,-W[i]-3,.15)
 cyl('wood',p,.25,5.61,9)
 for jj in range(5):bush(p+vec(2.41*jj)*1.5+up*4.46,2.32,2.67)
for j in range(26):
 i=ix(2548-j*4.1)
 p=road(i,W[i]+2,.1);cyl('wood',p,.21,5.12,9)
 for l in range(11):
  q=vec(l*2.41);w=vec(1.57+l*2.41);o=p+up*5.03
  face('pine',o,o+q*1.61+w*.44+up*.62,o+q*2.7-up*.44,o+q*1.61-w*.44+up*.62)
# shore berths beneath stands
for s in np.arange(2598,2657,3):
 i=ix(s);at,row=frame(road(i,W[i]+8.,-.52),atan2(*T[i][::-1]))
 row('paving',0,0,-.28,3.85,15.71,.69)
for j in range(25):
 i=ix(2854+3.11*j);at,row=frame(road(i,0,-.49),atan2(*T[i][::-1]));row('paving',0,1.5,-.21,3.53,16,.68)
# tower and glazed gallery on pit side, central mast
at,row=frame(np.array([-265.,14.,2.08]),1.668)
for j in range(4):
 row('glass',0,0,2.1+j*3.21,11.69,5.39,3.11)
 row('cream',0,0,3.62+j*3.21,12.45,6.54,.32)
 for n in range(8):row('iron',-5.77+1.63*n,-2.71,2.04+j*3.21,.07,.13,3.05)
for x in [-6,6]:row('plaster',x,0,7,.56,5.58,14.)
row('iron',0,0,15,.07,.09,6.)
save('GalerieD')
