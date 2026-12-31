# SPDX-License-Identifier: MIT
import numpy as np,os,json,math
from pathlib import Path
D=Path(os.environ['D']);tr=np.load(D/'track.npz')
P,L=tr['P'],tr['L']
loc=np.array([100,-100,100])
