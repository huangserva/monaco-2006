# SPDX-License-Identifier: MIT
from pathlib import Path
import json,numpy as np
root=Path(__file__).resolve().parents[1]
D=root/'build'
(D/'work').mkdir(exist_ok=True,parents=True)
track=np.load(D/'track.npz')
P,L=track['P'],track['L']
loc=np.array([100,-100,100])
edit=json.load(open(root/'shots/edit.json'))
poses={k[2]:v for k,v in edit.items()}
