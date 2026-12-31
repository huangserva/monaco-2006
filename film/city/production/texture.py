# SPDX-License-Identifier: MIT
from PIL import Image
from scipy.ndimage import gaussian_filter as gauss
import numpy as np,os
from pathlib import Path
d=Path(os.environ['D'])/'geo'
r=np.random.default_rng(82)
def noise(s):
 a=gauss(r.standard_normal((2048,2048)),s,mode='wrap');return a/a.std()
gr=noise(.38)*7+noise(1.7)*4+noise(8)*2+noise(39)*3+noise(137)*4
def save(name,data):Image.fromarray(np.clip(data,0,255).astype('uint8')).save(d/(name+'.png'))
save('Pavement',np.dstack([gr+74,gr+74,gr+76]))
for n,h in [('Macadam',gr*.015),('Water',noise((3,13))*.105+noise((7,19))*.14+noise((25,35))*.38)]:
 dy,dx=np.gradient(h);v=np.dstack([-dx,-dy,np.ones_like(dx)])
 save(n,v/np.linalg.norm(v,axis=2,keepdims=True)*127+128)
