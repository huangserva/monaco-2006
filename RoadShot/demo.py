# SPDX-License-Identifier: MIT
"""Geometry and motion for a two-car, 24 fps calibration shot. No network access."""
import argparse
from bisect import bisect_right
import csv
import json
from math import atan2, cos, degrees, dist, hypot, isfinite, pi, sin, tau
from pathlib import Path
import xml.etree.ElementTree as et

FPS, FRAMES = 24, 84


def route(args):
    if args.csv:
        with args.csv.open(encoding='utf-8-sig', newline='') as stream:
            points = [tuple(float(row[c]) for c in ('x','y','z')) for row in csv.DictReader(stream)]
    elif args.osm:
        if not args.way:
            raise ValueError('pass a closed way ID with --way')
        doc = et.parse(args.osm)
        nodes = {n.get('id'):(float(n.get('lon')),float(n.get('lat'))) for n in doc.findall('node')}
        ids = [n.get('ref') for w in doc.findall('way') if w.get('id') == args.way for n in w.findall('nd')]
        if len(ids)<4 or ids[0]!=ids[-1]:
            raise ValueError('missing or open way; export a closed way or provide a CSV')
        x0,y0 = nodes[ids[0]]
        points = [((nodes[k][0]-x0)*111195*cos(y0*pi/180),(nodes[k][1]-y0)*111195,0) for k in ids]
    else:
        # Imaginary ring with two low rises, starting along +X.
        points = [(110*sin(t),110*(1-cos(t)),1.2*(1-cos(2*t))) for t in (j*tau/720 for j in range(720))]
        points.append(points[0])
    if len(points)<9 or points[0]!=points[-1] or not all(isfinite(v) for p in points for v in p):
        raise ValueError('need >=8 finite points and a repeated closing point')
    lengths = [0]
    for a,b in zip(points,points[1:]):
        if dist(a[:2],b[:2]) < 0.001:
            raise ValueError('duplicate plan coordinates')
        lengths.append(lengths[-1]+dist(a,b))
    total = lengths[-1]
    if not 160<=total<=20000:
        raise ValueError('expected 160 to 20000 metres')
    if args.smooth:
        try:
            from scipy.interpolate import CubicSpline
        except ImportError as exc:
            raise ValueError('need scipy==1.15.3 and numpy==2.2.6 from requirements.txt') from exc
        spline = CubicSpline(lengths, points, bc_type='periodic')
        return total, lambda s: tuple(map(float,spline(s%total)))

    def lerp(s):
        s %= total
        i = min(bisect_right(lengths,s)-1,len(points)-2)
        t = (s-lengths[i])/(lengths[i+1]-lengths[i])
        return tuple(a+(b-a)*t for a,b in zip(points[i],points[i+1]))
    return total,lerp


def location(path,s,d=0,h=0):
    x,y,z = path(s)
    a,b = path(s-0.65),path(s+0.65)
    yaw = atan2(b[1]-a[1],b[0]-a[0])
    return x-sin(yaw)*d,y+cos(yaw)*d,z+h


def road(path,total,out):
    palette = {'Asphalt':(.095,.115,.14),'Edge':(.85,.85,.77),'Band':(.8,.14,.05),
               'Steel':(.25,.29,.34),'Grass':(.125,.225,.165),'Sand':(.48,.39,.24)}
    with (out/'Road.mtl').open('w') as mat:
        for name,rgb in palette.items():
            print('newmtl',name,file=mat)
            print('Kd',*rgb,file=mat)
    # OBJ Y is flipped by the tested UE importer. Coordinates here stay in metres.
    count = round(total/1.25)
    with (out/'Road.obj').open('w') as obj:
        print('mtllib Road.mtl',file=obj)
        # UE Interchange checks UV indices even for plain diffuse materials.
        print('vt 0 0\nvt 1 0\nvt 1 1\nvt 0 1',file=obj)
        groups = {}
        idx = 1
        for i in range(count):
            s,t = i*total/count,(i+1)*total/count

            def strip(a,b,z0,z1,mat):
                nonlocal idx
                for u,d,h in [(s,a,z0),(t,a,z0),(t,b,z1),(s,b,z1)]:
                    print('v %.6f %.6f %.6f' % location(path,u,d,h),file=obj)
                groups.setdefault(mat,[]).append(idx)
                idx += 4
            strip(-5.5,5.5,0,0,'Asphalt')
            if i%6<2:
                strip(-0.042,0.042,.008,.008,'Edge')
            for side in (-1,1):
                def lateral(a,b,z0,z1,mat):
                    if side>0:
                        strip(a,b,z0,z1,mat)
                    else:
                        strip(-b,-a,z1,z0,mat)
                lateral(4.94,5.08,.009,.009,'Edge')
                lateral(5.1,5.5,.01,.065,'Edge' if i%4<2 else 'Band')
                lateral(5.5,6.2,.065,0,'Sand')
                lateral(6.2,24,0,.35,'Grass')
                lateral(6.18,6.18,.03,.63,'Steel')
                lateral(6.18,6.37,.63,.63,'Edge')
                lateral(6.18,6.18,.78,.95,'Band' if i%10<5 else 'Edge')
        for mat,indices in groups.items():
            print('usemtl',mat,file=obj)
            for start in indices:
                print('f',*(f'{start+k}/{k+1}' for k in range(4)),file=obj)
    return idx-1


def world(p):
    return [p[0]*100,-p[1]*100,p[2]*100]


def aim(p,q):
    x,y,z = (b-a for a,b in zip(p,q))
    return [0,degrees(atan2(z,hypot(x,y))),degrees(atan2(y,x))]


def animate(path):
    rows,previous,spin = {},{},{}
    def put(name,pos,angles,scale=1):
        v = [*pos,*angles,scale,1,1]
        track = rows.setdefault(name,[])
        if track:
            v[5] += 360*round((track[-1][5]-v[5])/360)
        track.append(v)
    for tick in range(-10,FRAMES+10):
        time = tick/FPS
        chase = 18 + time*16 + .5*time*time
        centres = []
        for car,s,lane in [('A',chase+4.25,-1.43),('B',chase,1.43)]:
            def local(x,y,z):
                return world(location(path,s+x,lane+y,z))
            body = local(0,0,0)
            centres.append(body)
            put(car+'_Body',body,aim(local(-1,0,0),local(1,0,0)))
            for corner in ('FL','FR','RL','RR'):
                side = 1 if corner[1]=='L' else -1
                x = 1.28 if corner[0]=='F' else -1.28
                y = side*.97
                hub = local(x,y,.35)
                name = car+'_Wheel_'+corner
                spin[name] = spin.get(name,0)-degrees(dist(previous.get(name,hub),hub)/35)
                previous[name] = hub
                roll,pitch,yaw = aim(local(x-.5,y,0),local(x+.5,y,0))
                put(name,hub,[roll,pitch+spin[name],yaw])
                put(car+'_Hub_'+corner,hub,[0,pitch,yaw])
                for k in range(6):
                    anchor = local(x+(-.26 if k%2 else .26),side*.41,.23+.10*(k//2))
                    end = local(x,side*.78,.23+.10*(k//2))
                    put(car+'_Arm_'+corner+str(k),anchor,aim(anchor,end),dist(anchor,end)/100)
        eye = world(location(path,chase-9.6,2.6,3.55))
        target = [(a+b)/2 for a,b in zip(*centres)]
        target[2] += 48
        put('Pilot',eye,aim(eye,target))
        rows.setdefault('Optics',[]).append([dist(eye,target),36])
    return rows


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('out',type=Path)
    group = p.add_mutually_exclusive_group()
    group.add_argument('--csv',type=Path)
    group.add_argument('--osm',type=Path)
    p.add_argument('--way')
    p.add_argument('--smooth',action='store_true')
    args = p.parse_args()
    try:
        total,path = route(args)
        rows = animate(path)
        args.out.mkdir(parents=True)
        count = road(path,total,args.out)
        (args.out/'shot04.json').write_text(json.dumps(rows,allow_nan=False),encoding='utf8')
        print(f'length={total:.3f} m vertices={count} tracks={len(rows)} keys={len(rows["Pilot"])}')
    except (OSError,ValueError,KeyError,et.ParseError) as exc:
        p.error(str(exc))


if __name__=='__main__':
    main()
