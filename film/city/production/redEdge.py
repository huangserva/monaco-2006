# SPDX-License-Identifier: MIT
from sprint import *
import pickle
import csv
d=json.load(open('inputs/GPPD11W.json'));p=d['Pilot'][10];m=mat(p[3:6]);lens=d['Optics'][10][1]*1920/36
def proj(pts):
 z,y,h=((pts*loc-p[:3])@m).T
 return np.c_[960+lens*y/z,540-lens*h/z,z*.01]
