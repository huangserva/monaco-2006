# SPDX-License-Identifier: GPL-3.0-or-later
import bpy,sys,os,json,numpy as np
from mathutils import Vector,Matrix
from pathlib import Path
sys.path.insert(0,str(Path(bpy.utils.resource_path('LOCAL'))/'scripts/addons_core'))
from io_scene_fbx.parse_fbx import parse
D=Path(os.environ['D'])
def one(n,k):return next(e for e in n.elems if e.id==k)
def read(f):
 file,version=parse(str(f));geo=one(one(file,b'Objects'),b'Geometry')
 xyz=np.array(one(geo,b'Vertices').props[0],dtype=float).reshape(-1,3)*[1,-1,1]
 idx=np.array(one(geo,b'PolygonVertexIndex').props[0],dtype=np.int32).reshape(-1,3)
 assert np.all(idx[:,2]<0);idx[:,2]=-idx[:,2]-1
 return xyz,idx
