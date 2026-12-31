# SPDX-License-Identifier: MIT
from commonG import *
pt,t=pathG(1120,1193,-1,6)
skin([['Suite','ApronF','ApronF','ApronF']]*len(t),np.stack([pt(.044,-.063),pt(.053,.087),pt(.26,.087),pt(1.18,.087),pt(2.2,.068)],1))
for j in range(0,len(t),7):
 p=road(round(t[j]*2),-W[round(t[j]*2)]-.075,.089);q=road(round(t[j]*2),-W[round(t[j]*2)]-1.6,.088);bar('iron',p,q,.008)
save('TrottoirG')
