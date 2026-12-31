# SPDX-License-Identifier: MIT
"""Optional production geometry, tyre contact and camera pass on local data."""
import argparse
import json
from math import atan2, cos, degrees, hypot, pi, sin, tau
from pathlib import Path
try:
    import numpy as np
    from scipy.interpolate import CubicSpline as CS
    from scipy.spatial.transform import Rotation as R
except ImportError as exc:
    raise SystemExit(f"{exc}. Install numpy==2.2.6 and scipy==1.15.3 from requirements.txt")

# Road details are in metres, still left-positive. V, I and M hold this layer only.
V, I, M = [], [], []
def face(m, *v):
    k = len(V)
    V.extend(v)
    I.append(tuple(range(k, k + len(v))))
    M.append(m)
up = np.array([0.0, 0.0, 1.0])
X = np.array([1.0, 0.0, 0.0])
Y = np.array([0.0, 1.0, 0.0])

def vec(angle):
    return np.array([cos(angle), sin(angle), 0.0])

def solid(m, base, h, roof=None):
    k = len(V)
    n = len(base)
    V.extend(base)
    V.extend([b + h for b in base])
    I.extend([tuple(reversed(range(k, k + n))), tuple(range(k + n, k + 2 * n))])
    M.extend([m, roof or m])
    for i in range(n):
        b = k + (i + 1) % n
        I.append((k + i, b, b + n, k + n + i))
        M.append(m)

def bar(m, p, q, w, h=None):
    p = np.asarray(p)
    q = np.asarray(q)
    d = q - p
    x = np.array([-d[1], d[0], 0])
    if np.linalg.norm(x) < 1e-06:
        x = X
    x = unit(x)
    y = unit(np.cross(d, x)) * (h or w) * 0.5
    x = x * w * 0.5
    solid(m, [p - x - y, p + x - y, p + x + y, p - x + y], d)

def cyl(m, p, r, h, N=12, r2=None):
    p = np.asarray(p)
    ring = [vec(tau * j / N) for j in range(N)]
    if r2 == None:
        solid(m, [p + r * x for x in ring], up * h)
        return
    for i, d in enumerate(ring):
        face(m, p + ring[i - 1] * r, p + d * r, p + d * r2 + up * h, p + ring[i - 1] * r2 + up * h)
    face(m, *[p + x * r2 + up * h for x in ring])

def rails(surface, spans):
    V.clear()
    I.clear()
    M.clear()
    a = np.asarray(surface['stations'])
    W = a[:, 6] + 0.61

    def road(k, y, h):
        x0, y0, z, nx, ny, bank, _ = a[k]
        return np.array([x0 + y * nx, y0 + y * ny, z + y * bank + h])
    for sign in (-1, 1):
        for i in range(0, len(a), 2):
            close = any((lo <= i * surface['step'] < hi for lo, hi in spans))
            if i + 1 < len(a):
                b = (i + 2) % len(a)

                def rail(k, h, e=0):
                    return road(k, sign * (W[k] + e), h)
                if close:
                    for layer in [0, 0.335]:
                        pr = [(0.09, 0.0), (0.14, -0.078), (0.2, -0.078), (0.255, 0), (0.31, -0.078), (0.37, -0.078), (0.425, 0)]
                        for (lo, d), (hi, f) in zip(pr, pr[1:]):
                            face('metal', *[rail(i, lo + layer, d), rail(b, lo + layer, d), rail(b, hi + layer, f), rail(i, hi + layer, f)][::sign])
                    if i % 8 == 0:
                        bar('iron', rail(i, 0.02, -0.09), rail(i, 0.77, -0.09), 0.022, 0.026)
                        for z in [0.17, 0.34, 0.51, 0.68]:
                            cyl('metal', rail(i, z, -0.102), 0.022, 0.04, 6)


def geometry(base, out, surface, spans):
    rails(surface, spans)
    model = (base/'Road.obj').read_text()
    first = model.count('\nv ') + 1
    if model.count('\nvt ') != 4:
        raise ValueError('expected four base UVs')
    with (out/'Road.obj').open('x') as f:
        f.write(model)
        for point in V:
            print('v', *(round(float(x),6) for x in point), file=f)
        for material in dict.fromkeys(M):
            print('usemtl', material, file=f)
            for face_ids, name in zip(I,M):
                if name == material:
                    for j in range(1,len(face_ids)-1):
                        tri = (face_ids[0],face_ids[j],face_ids[j+1])
                        print('f', *(f'{first+k}/{u}' for u,k in enumerate(tri,1)), file=f)
    with (out/'Road.mtl').open('x') as f:
        f.write((base/'Road.mtl').read_text())
        if V:
            print('newmtl metal\nKd 0.58 0.61 0.65\nnewmtl iron\nKd 0.23 0.25 0.28',file=f)
    (out/'surface.json').write_bytes((base/'surface.json').read_bytes())
    print('RAILS_OK',len(V),'vertices',len(I),'polygons')

def unit(x):
    return x / np.linalg.norm(x)

def angles(M):
    return R.from_matrix(M).as_euler('ZYX', degrees=True)[::-1] * [-1, -1, 1]

def mat(v):
    return R.from_euler('ZYX', np.array(v)[::-1] * [1, -1, -1], degrees=True).as_matrix()

def mk(z):
    return np.array([[cos(z), -sin(z), 0], [sin(z), cos(z), 0], [0, 0, 1]])

def sampler(t):
    n = np.cross(t[:, 1] - t[:, 0], t[:, 2] - t[:, 0])
    ok = (abs(n[:, 2]) > 1.0) & (abs(n[:, 2]) > 0.968 * np.linalg.norm(n, axis=1))
    t = t[ok]
    n = n[ok]
    z = -n[:, :2] / n[:, 2:]
    inv = np.linalg.inv(t[:, 1:, :2] - t[:, :1, :2])
    mid = (t.min(1) + t.max(1)) / 2
    r = np.ptp(t, axis=1) / 2

    def contact(xy, pts):
        ii = np.flatnonzero((abs(mid[:, 0] - xy[0]) < r[:, 0] + 29) & (abs(mid[:, 1] - xy[1]) < r[:, 1] + 29))
        best = -1000000.0
        for i in ii:
            q = pts[:, :2] + (xy - t[i, 0, :2])
            uv = q @ inv[i]
            h = (uv.min(1) > -2e-05) & (uv.sum(1) < 1.00002)
            if h.any():
                best = max(best, t[i, 0, 2] + (q[h] @ z[i] - pts[h, 2]).max())
        if best <= -100000.0:
            raise ValueError(f'wheel outside paving at {xy}')
        return best
    return contact

def view(a):
    x, y, z = a
    return np.degrees([0.0, atan2(z, hypot(x, y)), atan2(y, x)])


def drive(car, guide, rig, contact):
    # Reference the centre of the rear axle. Path distance and track space use cm.
    loc = np.array([100.,-100.,100.])
    front, back = rig['axles_m']
    rear, wb = -100*back, 100*(front-back)
    half, rad = rig['half_track_m'], 100*rig['radius_m']
    widths = [half*100]*2
    bt = car+'_Body'
    ref = np.asarray([row[:3]+mat(row[3:6])@[-rear,0,0] for row in guide[bt]])
    dist = np.r_[0,np.cumsum(np.linalg.norm(np.diff(ref,axis=0),axis=1))]
    q = CS(dist,ref)
    ts = np.arange(len(dist))/24.
    actual = np.gradient(dist*.01,ts)
    accel = np.gradient(actual,ts)
    rods, parts, xy = {}, [[bt]], []
    for code in ('FL','FR','RL','RR'):
        axle = front if code[0]=='F' else back
        side = 1 if code[1]=='L' else -1
        xy.append([(axle-back)*100,-half*100*side])
        parts.extend([[car+'_Wheel_'+code],[car+'_Hub_'+code]])
        parts.extend([[car+'_Arm_'+code+str(i)] for i in range(6)])
        rods[code] = [([x+axle,side*y,z],[u,side*v,w]) for x,y,z,u,v,w in rig['anchors_m']]
    xy = np.array(xy)
    # Sample both shoulder rings of the supplied 64-sided wheel, independent of Blender.
    a = np.repeat(np.arange(-32,32)*tau/64,2)
    y = np.tile([-1,1],64)*rig['tread_half_m']*100
    vv = [(a,np.c_[rad*np.sin(a),y,-rad*np.cos(a)])]*4
    rows = {p[-1]:[] for p in parts}
    spins = np.zeros(4)
    prev = None
    def add(n, x, o, k=1):
        rows[n].append([*x, *o, k, 1, 1])
    for m, (f, d) in enumerate(zip(ts, dist)):
        pt = q(d)
        h = q(d, 1)
        a = q(d, 2)
        yaw = atan2(h[1], h[0])
        slope = atan2(h[2], hypot(*h[:2]))
        k = (h[0] * a[1] - h[1] * a[0]) / hypot(*h[:2]) ** 3
        M = mk(yaw) @ R.from_rotvec([0, -slope, 0]).as_matrix()
        hubs = np.c_[xy, [0] * 4] @ M.T + pt
        steer = np.arctan2(k * xy[:, 0], 1 - xy[:, 1] * k)
        if prev is not None:
            spins += np.linalg.norm(hubs - prev, axis=1) / rad
        prev = hubs.copy()
        att = []
        for l in range(4):
            pitch = slope - spins[l]
            ang = np.degrees([0.0, pitch, yaw + steer[l]])
            att.append(ang)
            A = mat(ang)
            theta = atan2(-A[2, 0], A[2, 2])
            av, bv = vv[l]
            ids = np.searchsorted(av, [theta - 0.26, theta + 0.26])
            p = bv[ids[0]:ids[1]]
            if theta > pi - 0.26:
                p = np.vstack((p, bv[:np.searchsorted(av, theta + 0.26 - 2 * pi)]))
            if theta < -pi + 0.26:
                p = np.vstack((p, bv[np.searchsorted(av, theta - 0.26 + 2 * pi):]))
            cloud = p @ A.T
            cloud = cloud[cloud[:, 2] < -rad * 0.978]
            hubs[l, 2] = contact(hubs[l, :2], cloud)
        Fh = hubs[:2].mean(0)
        Rh = hubs[2:].mean(0)
        grad = atan2(Fh[2] - Rh[2], hypot(*(Fh - Rh)[:2]))
        roll = ((hubs[1, 2] - hubs[0, 2]) / (widths[0] * 2) + (hubs[3, 2] - hubs[2, 2]) / (widths[1] * 2)) * 0.5
        v = actual[m]
        acc = accel[m]
        alat = k * 100 * v * v
        rough = 0.12 * sin(1.65 * d) + 0.063 * sin(3.81 * d + 0.4)
        M = mk(yaw) @ R.from_euler('YX', [-grad - 0.00029 * acc - 0.00059 * sin(d * 2.1), roll + 0.00029 * alat + 0.00042 * sin(d * 1.78)]).as_matrix()
        base = Rh + (Fh - Rh) * (rear / wb) - M[:, 2] * (rad + 9.2e-05 * v * v + rough)
        add(bt, base, angles(M))
        for l, hp in enumerate(hubs):
            w, b, *arms = parts[1 + l * 8:9 + l * 8]
            add(w[-1], hp, att[l])
            ori = np.degrees([0.0, slope, yaw + steer[l]])
            add(b[-1], hp, ori)
            B = mat(ori)
            for arm, (a1, a2) in zip(arms, rods[w[0][-2:]]):
                x = base + M @ (loc * a1)
                z = hp + B @ (loc * a2) - x
                add(arm[-1], x, [0.0, degrees(atan2(z[2], hypot(*z[:2]))), degrees(atan2(z[1], z[0]))], np.linalg.norm(z) / 100)

    for key, values in rows.items():
        values = np.asarray(values)
        values[:,5] = np.unwrap(values[:,5],period=360)
        rows[key] = values.tolist()
    return rows


def camera(data, lens, subject):
    pilot, dist = [], []
    for n,(lead,trail) in enumerate(zip(data['A_Body'],data['B_Body'])):
        t, s = np.clip((n-10)/83,0,1), (n-10)/24
        b, q = np.array(lead[:3]), np.array(trail[:3])
        M = mat(trail[3:6])
        a, z = np.asarray(lens['offset_m'])
        e = q + M @ ((a+(z-a)*t)*[100,-100,100])
        aim = q+(b-q)*lens['focus_a']+[0,0,48]
        mm = np.interp(t,[0,1],lens['focal_mm'])
        u = aim-e
        focus = (b+M@[0,0,48]-e)@unit(u) if subject=='A' else (q+[0,0,45]-e)@unit(u)
        angles0 = view(u)
        angles0 += np.array([0.079 * sin(3 * s + 0.9), 0.037 * sin(5.72 * s) + 0.007 * sin(19 * s), 0.068 * sin(4.5 * s + 0.44) + 0.011 * sin(13.6 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])

    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.46 + 0.2 * np.sin(np.arange(len(p))[:, None] * 0.08))
    data['Pilot'] = p.tolist()
    data['Optics'] = dist


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ('base','shot','profile','output'):
        parser.add_argument(name,type=Path)
    args = parser.parse_args()
    try:
        profile = json.loads(args.profile.read_text())
        shot = json.loads(args.shot.read_text())
        surface = json.loads((args.base/'surface.json').read_text())
        guide = json.loads((args.base/'shot04.json').read_text())
        if profile['focus_car'] not in ('A','B'):
            raise ValueError('focus_car must be A or B')
        for stations,columns in [(profile['foil'],6)]+[(profile[key][part],5) for key in 'AB' for part in ('body','roof')]:
            arr = np.asarray(stations,dtype=float)
            if (arr.ndim!=2 or len(arr)<2 or arr.shape[1]!=columns or
                    not np.all(np.isfinite(arr)) or min(np.diff(arr[:,0]))<=0 or
                    np.min(arr[:,[3,-1]])<=0):
                raise ValueError('check section order, dimensions and radii')
        contact = sampler(np.asarray(surface['paving'])*[100,-100,100])
        data = {}
        for car in 'AB':
            data.update(drive(car,guide,shot['rig'],contact))
        camera(data,shot['camera'],profile['focus_car'])
        keys = json.dumps(data,allow_nan=False)
        args.output.mkdir()
        geometry(args.base,args.output,surface,profile['rail_m'])
        (args.output/'shot04.json').write_text(keys)
        print('PRODUCTION_OK',len(data),'tracks',len(data['Pilot']),'keys')
    except (IndexError,ValueError,KeyError,TypeError,OSError,ArithmeticError) as error:
        parser.error(str(error))


if __name__=='__main__':
    main()
