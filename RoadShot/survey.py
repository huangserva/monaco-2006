# SPDX-License-Identifier: MIT
"""Convert an ordered local relation and user profiles to a closed route.csv."""
import argparse
import csv
import json
from math import cos, sin, tau
from pathlib import Path
from tempfile import TemporaryDirectory
try:
    import numpy as np
    import osmium as o
    from pyproj import Transformer
    from scipy.ndimage import gaussian_filter1d
    from scipy.interpolate import CubicHermiteSpline, PchipInterpolator
except ImportError as exc:
    raise SystemExit(f'{exc}. Install map-requirements.txt in the Python 3.12 environment')


def fixture(path):
    # A generated loop centred on the origin. The second half is stored backwards.
    nodes = [f'<node id="{j+1}" lat="{.00084*sin(tau*j/80):.7f}" lon="{.001*cos(tau*j/80):.7f}"/>'
             for j in range(80)]
    def way(k, seq):
        return f'<way id="{k}">'+''.join(f'<nd ref="{j+1}"/>' for j in seq)+'</way>'
    path.write_text('<osm version="0.6">'+''.join(nodes)+way(1,range(41))+
                    way(2,[0,*range(79,39,-1)])+'<relation id="1">'+
                    '<member type="way" ref="1" role=""/><member type="way" ref="2" role=""/>'+
                    '</relation></osm>')


def read(path, cfg):
    lon, lat = map(float,cfg['origin_lon_lat'])
    xy = Transformer.from_crs(4326,f'+proj=aeqd +lat_0={lat} +lon_0={lon} +ellps=WGS84',always_xy=True)
    rel = []
    ways = {}

    class Reader(o.SimpleHandler):

        def relation(self, r):
            if r.id == cfg['relation']:
                rel.extend((m.ref for m in r.members if m.type == 'w'))

        def way(self, w):
            if all((n.location.valid() for n in w.nodes)) and len(w.nodes) > 1:
                ways[w.id] = (dict(w.tags), np.array(xy.transform(*zip(*[(n.lon, n.lat) for n in w.nodes]))).T)
    Reader().apply_file(str(path), locations=True)
    parts = []
    order = cfg['order'] or list(range(len(rel)))
    if sorted(order) != list(range(len(rel))) or not rel:
        raise ValueError('expected all relation way indices, once each')
    for i in order:
        p = ways[rel[i]][1]
        if parts:
            last = parts[-1][-1]
            if np.linalg.norm(p[-1] - last) < np.linalg.norm(p[0] - last):
                p = p[::-1]
            gap = np.linalg.norm(p[0] - last)
            if gap > 2:
                raise ValueError(f'gap at member {i} exceeds two metres')
        parts.append(p)

    if np.linalg.norm(parts[-1][-1]-parts[0][0])>2:
        raise ValueError('unclosed route')
    print('RELATION_OK',len(rel),'ways')
    return np.vstack(parts+[parts[0][:1]])


def sample(path, cfg):
    arc = np.r_[0,np.cumsum(np.linalg.norm(np.diff(path,axis=0),axis=1))]
    if not 160<=arc[-1]<=5000:
        raise ValueError('expected 160 to 5000 metres')
    a = np.linspace(0,arc[-1],round(arc[-1]*2),endpoint=False)
    pts = np.column_stack([np.interp(a,arc,axis) for axis in path.T])
    pts = gaussian_filter1d(pts,3,axis=0,mode='wrap')
    for start,end in cfg['bridges_m']:
        lo,hi = np.searchsorted(a,[start,end])
        if not 10<=lo<hi<len(a)-10:
            raise ValueError('bridge must leave 10 samples at each end')
        tangent = np.array([(pts[lo]-pts[lo-10])/(a[lo]-a[lo-10]),
                            (pts[hi+10]-pts[hi])/(a[hi+10]-a[hi])])
        pts[lo:hi] = CubicHermiteSpline(a[[lo,hi]],pts[[lo,hi]],tangent)(a[lo:hi])
    for station,width,sd in cfg['smooth_m']:
        if width<=0 or not 0<sd<=100 or not 0<=station<a[-1]:
            raise ValueError('invalid smoothing window')
        weight = np.clip((width - abs(a - station)) / 11, 0, 1)
        weight = weight ** 2 * (3 - 2 * weight)
        pts += (gaussian_filter1d(pts, sd, axis=0, mode='wrap') - pts) * weight[:, None]

    arc = np.r_[0,np.cumsum(np.linalg.norm(np.diff(np.vstack([pts,pts[0]]),axis=0),axis=1))]
    a = arc[:-1]
    def interp(table):
        if table[0][0]!=0 or table[-1][0]!=1 or table[-1][1]!=table[0][1]:
            raise ValueError('profiles must cover [0,1] and close')
        return PchipInterpolator([r[0] for r in table],[r[1] for r in table])(a/arc[-1])
    Z = interp(cfg['height_m'])
    W = interp(cfg['half_width_m'])
    def norm(x):
        return x / np.linalg.norm(x, axis=-1, keepdims=True)

    def left(x):
        return np.stack([-x[..., 1], x[..., 0]], -1)

    def diff(x, k=1):
        return np.roll(x, -k, axis=0) - np.roll(x, k, axis=0)

    def ix(s):
        return int(np.argmin(abs(a - s)))

    T = norm(diff(pts))
    L = left(T)
    shots = cfg['planes_m']
    for s,t in shots:
        if not 28<(s+t)/2<a[-1]-28:
            raise ValueError('plane too close to seam')
    def planes():
        for s, t in shots:
            i = ix((s + t) / 2)
            grade = (Z[i + 16] - Z[i - 16]) / (a[i + 16] - a[i - 16])
            g = T[i] * grade
            blend = np.clip((27 - abs(a - a[i])) / 18, 0, 1)
            Z[:] += blend * (Z[i] + (pts - pts[i]) @ g - Z)
            yield g
    gs = list(planes())
    edgeG = np.gradient(Z, a)[:, None] * T
    for (s, t), g in zip(shots, gs):
        blend = np.clip((27 - abs(a - a[ix((s + t) / 2)])) / 18, 0, 1)
        blend = blend * blend * (3 - 2 * blend)
        edgeG += (g - edgeG) * blend[:, None]

    bank = np.rad2deg(np.arctan(np.sum(edgeG*L,axis=1)))
    rows = np.column_stack([pts,Z,W,bank])
    if not np.isfinite(rows).all() or min(W)<3 or max(W)>15 or max(abs(bank))>12:
        raise ValueError('invalid widths or banking')
    return np.vstack([rows,rows[0]])


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('config',type=Path)
    p.add_argument('output',type=Path)
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument('--fixture',action='store_true')
    source.add_argument('--osm',type=Path,help='small trusted local .osm or .osm.pbf')
    args = p.parse_args()
    try:
        cfg = json.loads(args.config.read_text())
        with TemporaryDirectory() as tmp:
            path = args.osm
            if args.fixture:
                path = Path(tmp)/'generated.osm'
                fixture(path)
            if not path.is_file():
                raise ValueError('expected local map file')
            rows = sample(read(path,cfg),cfg)
        with args.output.open('x',newline='') as f:
            table = csv.writer(f)
            table.writerow(['x','y','z','half_width','bank_deg'])
            table.writerows(rows)
        print('SURVEY_OK',len(rows),'rows')
    except (ValueError,KeyError,IndexError,TypeError,RuntimeError,OSError) as exc:
        p.error(str(exc))


if __name__=='__main__':
    main()
