# SPDX-License-Identifier: MIT
import osmium as o, numpy as np, json,os,rasterio
from pyproj import Transformer
from shapely.geometry import Polygon,LineString
from collections import Counter
xy=Transformer.from_crs(4326,'+proj=aeqd +lat_0=43.735 +lon_0=7.425 +ellps=WGS84',always_xy=True)
dem=rasterio.open(str(__import__('pathlib').Path(__file__).resolve().parents[1]/'terrain/dem.tif'))
rel=[];ways={}
class Reader(o.SimpleHandler):
 def relation(self,r):
  if r.id==148194:
   print(dict(r.tags));rel.extend(m.ref for m in r.members if m.type=='w')
 def way(self,w):
  if all(n.location.valid() for n in w.nodes) and len(w.nodes)>1:ways[w.id]=(dict(w.tags),np.array(xy.transform(*zip(*[(n.lon,n.lat) for n in w.nodes]))).T)
Reader().apply_file(str(__import__('pathlib').Path(__file__).resolve().parents[1]/'odbl/mc.osm.pbf'),locations=True)
