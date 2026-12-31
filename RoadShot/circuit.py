# SPDX-License-Identifier: MIT
"""Build a banked road and export the exact contact triangles used by motion.py."""
from pathlib import Path
from math import ceil, dist, isfinite, hypot, radians, tan
import argparse
import csv
import json

PALETTE = dict(Paving=(.095,.115,.14), Stripe=(.85,.85,.77), Vermilion=(.78,.11,.042),
               Rail=(.22,.26,.31), Turf=(.125,.225,.165), Shoulder=(.44,.38,.25),
               Concrete=(.36,.37,.38), Panel=(.04,.08,.10))


def survey(source, spacing):
    with source.open(encoding='utf-8-sig',newline='') as f:
        samples = [tuple(float(row[k]) for k in ('x','y','z','half_width','bank_deg'))
                   for row in csv.DictReader(f)]
    if not 9<=len(samples)<=50001 or samples[0]!=samples[-1]:
        raise ValueError('repeat the first station at the end, minimum 8 stations')
    if not all(all(map(isfinite,row)) and 3<=row[3]<=15 and abs(row[4])<=12 for row in samples):
        raise ValueError('nonfinite value or width/bank out of range')
    if not .6<=spacing<=2:
        raise ValueError('spacing outside 0.6..2 m')
    marks = [0.]
    for a,b in zip(samples,samples[1:]):
        length = dist(a[:2],b[:2])
        if length<.01 or abs(b[2]-a[2])>length*.22:
            raise ValueError('too short or steep')
        marks.append(marks[-1]+length)
    if not 160<=marks[-1]<=5000:
        raise ValueError('perimeter outside 160..5000 m')
    count = ceil(marks[-1]/spacing)
    step = marks[-1]/count
    samples_out = []
    j = 0
    for i in range(count):
        s = i*step
        while marks[j+1]<s:
            j += 1
        q = (s-marks[j])/(marks[j+1]-marks[j])
        samples_out.append([u+q*(v-u) for u,v in zip(samples[j],samples[j+1])])
    # Smooth the tangent estimate across nearby input chords.
    stations = []
    span = max(2, round(4/step))
    for i,(x,y,z,w,cant) in enumerate(samples_out):
        prev,nxt = samples_out[i-span],samples_out[(i+span)%count]
        dx,dy = nxt[0]-prev[0],nxt[1]-prev[1]
        norm = hypot(dx,dy)
        if norm<span*step:
            raise ValueError('abrupt reversal near station '+str(i))
        stations.append([x,y,z,-dy/norm,dx/norm,tan(radians(cant)),w])
    return step,stations


def build(source,settings,out):
    params = json.loads(settings.read_text())['geometry']
    step,rows = survey(source,params['spacing_m'])
    n = len(rows)
    for k in ('tunnels_m','kerbs_m'):
        for a,b in params[k]:
            if not 0<=a<b<=step*n:
                raise ValueError('invalid interval '+k)
    gates = set()
    for s in params['gantries_m']:
        if not 0<=s<step*n:
            raise ValueError('gantry outside course')
        gates.add(int(s/step))
    out.mkdir(parents=True)
    triangles = []
    groups = {}
    vertex = 1
    with (out/'Road.obj').open('w') as obj:
        print('mtllib Road.mtl\nvt 0 0\nvt 1 0\nvt 1 1\nvt 0 1',file=obj)

        def panel(color,points,paved=False):
            nonlocal vertex
            p = [tuple(round(k,6) for k in v) for v in points]
            for v in p:
                print('v',*v,file=obj)
            for ids in [(0,1,2),(0,2,3)]:
                groups.setdefault(color,[]).append('f '+' '.join(f'{vertex+k}/{k+1}' for k in ids))
                if paved:
                    tri = [p[k] for k in ids]
                    a,b,c = tri
                    if (b[0]-a[0])*(c[1]-a[1]) <= (b[1]-a[1])*(c[0]-a[0])+1e-6:
                        raise ValueError('folded road, check radius and width')
                    triangles.append(tri)
            vertex += 4

        for i,r in enumerate(rows):
            s = i*step
            def point(j,factor,extra=0,lift=0):
                x,y,z,nx,ny,bank,width = rows[(i+j)%n]
                d = factor*width+extra
                return (x+d*nx,y+d*ny,z+d*bank+lift)

            def strip(name,a,b):
                panel(name,[point(0,*a),point(1,*a),point(1,*b),point(0,*b)],name=='Paving')
            strip('Paving',(-1,),(1,))
            if i%6<2:
                strip('Stripe',(0,-.04,.008),(0,.04,.008))
            kerb = any(a<=s<b for a,b in params['kerbs_m'])
            tunnel = any(a<=s<b for a,b in params['tunnels_m'])
            for side in (-1,1):
                def border(name,a,b,h0,h1):
                    ends = [(side,side*a,h0),(side,side*b,h1)]
                    strip(name,*ends[::side])
                border('Stripe',-.52,-.42,.012,.012)
                border('Vermilion' if kerb and i%4<2 else 'Stripe',-.38,0,.012,.06)
                border('Shoulder',0,.8,.06,.01)
                border('Turf',.8,21,.01,.22)
                border('Rail',.8,.8,.02,.64)
                border('Stripe',.8,.96,.64,.64)
                if tunnel or i in gates:
                    border('Concrete',.96,.96,0,5.2)
            if tunnel or i in gates:
                strip('Concrete',(1,.96,5.2),(-1,-.96,5.2))
                if i in gates:
                    panel('Panel',[point(0,-1,-.96,4),point(0,1,.96,4),
                                   point(0,1,.96,5.2),point(0,-1,-.96,5.2)][::-1])
        for name,faces in groups.items():
            print('usemtl',name,file=obj)
            obj.writelines(line+'\n' for line in faces)
    with (out/'Road.mtl').open('w') as f:
        for name in groups:
            print('newmtl',name,file=f)
            print('Kd',*PALETTE[name],file=f)
    data = dict(step=step,stations=rows,paving=triangles)
    (out/'surface.json').write_text(json.dumps(data,allow_nan=False))
    print('CIRCUIT_OK','stations',n,'length_m',round(n*step,3),'triangles',sum(map(len,groups.values())),
          'groups',len(groups),'paving',len(triangles))


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('csv','settings','output'):
        p.add_argument(name,type=Path)
    args = p.parse_args()
    try:
        build(args.csv,args.settings,args.output)
    except (ValueError,OSError,TypeError,KeyError,IndexError) as e:
        p.error(str(e))
