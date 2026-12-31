# SPDX-License-Identifier: MIT
from camD import *
from scipy.spatial.transform import Rotation as R
def mat(v):return R.from_euler('ZYX',np.array(v)[::-1]*[1,-1,-1],degrees=True).as_matrix()
