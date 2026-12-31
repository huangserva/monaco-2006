# SPDX-License-Identifier: MIT
from geo import *
from scipy.spatial import cKDTree
from sprint import mat
from collections import Counter
import pickle
def load(n):return pickle.load(open(D/'geo'/(n+'.pkl'),'rb'))
