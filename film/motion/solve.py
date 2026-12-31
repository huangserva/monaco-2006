# SPDX-License-Identifier: MIT
from shared import *
from extraCar import CS,mat,mk,hypot,atan2,sin,cos,unit,pi
import extraCar,drivePad,sprintCar,sys
def view(a):
    x, y, z = a
    return np.degrees([0.0, atan2(z, hypot(x, y)), atan2(y, x)])

def shot1(i=1, ver='M'):
    extraCar.main(i)
    tag = extraCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = extraCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = '1'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        i0 = 1087.5 + 47 * t
        pt = CS(np.arange(1030, 1190, 0.5), P[2060:2380])(i0)
        d = CS(np.arange(1030, 1190, 0.5), L[2060:2380])(i0)
        e = (pt + np.r_[d * (-3.85 + 5.5 * t ** 2), 0.32]) * loc
        aim = 0.9 * b + 0.1 * q + [0, 0, 102 + 69 * (1 - t)]
        mm = 136 - 84 * t
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot2(i=2, ver='M'):
    extraCar.main(i)
    tag = extraCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = extraCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = 'U'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = b + B @ [935 - 264 * t, -579 + 97 * t + 13 * sin(t * 5.4), 65 + 8 * sin(t * 4.31)]
        aim = b + B @ [-39 - 12 * t, -31 + 16 * t, 111 + 10 * sin(t * 3)]
        mm = 47 - 6 * t
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot3(i=3, ver='A'):
    drivePad.main(i)
    tag = drivePad.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = drivePad.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('pad%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = t * N / 24
        z = 0.0
        a = 0.0
        roll = 0.0
        e = b + M @ [17 + 30 * t, -183, 76 - 6 * t]
        aim = b + M @ [129, -63, 32]
        mm = 50
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot4(i=4, ver='M'):
    extraCar.main(i)
    tag = extraCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = extraCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = '3'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = q + M @ [-803 - 131 * t, -205 - 120 * sin(2.86 * t), 95 + 30 * t]
        aim = 0.73 * q + 0.27 * b + [0, 0, 73]
        mm = 48
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        focus = (q + [0, 0, 45] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot5(i=5, ver='M'):
    extraCar.main(i)
    tag = extraCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = extraCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = 'J'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = b + M @ [-7, 14 + 0.43 * sin(25 * s), 119 + 0.33 * sin(32 * s) + 0.42 * sin(9 * s)]
        aim = b + M @ [154, -5, 68 + 0.28 * sin(18 * s)]
        mm = 19
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot6(i=6, ver='M'):
    extraCar.main(i)
    tag = extraCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = extraCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = 'R'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = np.array([36890.0, -59750.0, 2241.5]) + [476 * (1 - t), -229 * (1 - t), 98 + 335 * max(0, 1 - t) ** 1.4]
        aim = 0.52 * b + 0.48 * q + [0, 0, 178 - 24 * t]
        mm = 34 - 9 * t
        aim += np.array([14 * sin(t * 6.9 + 0.1) + 3.2 * sin(t * 17), 6 * cos(t * 8), 4.5 * sin(t * 9.25)])
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.7 + 0.53 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.154))
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot7(i=7, ver='M'):
    extraCar.main(i)
    tag = extraCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = extraCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = 'J'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = anchor(1511, 3.78, 0.288)
        blend = np.clip((t - 0.48) / 0.38, 0, 1)
        blend = blend * blend * (3 - 2 * blend)
        aim = (b + M @ [126, -66, 33]) * (1 - blend) + (q + mat(w[3:6]) @ [90, -60, 35]) * blend
        mm = 32 - 5 * sin(pi * t)
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot8(i=8, ver='M'):
    extraCar.main(i)
    tag = extraCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = extraCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = '7'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = b + M @ [123 - 95 * t, -313, 66 + 9 * t]
        aim = b + M @ [1 - 9 * t, 0, 106]
        mm = 15.16 - 0.68 * t
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot9(i=9, ver='M'):
    extraCar.main(i)
    tag = extraCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = extraCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = '6'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = b + M @ [-17, 51, 78]
        aim = b + M @ [18.38, 65.68, 72.26]
        mm = 65
        eye = b + M @ [16.6, 64.9, 73]
        to = q + mat(w[3:6]) @ [42, 0, 47]
        glass.append([*eye, *view(to - eye), 1, 1, 1])
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot10(i=10, ver='M'):
    extraCar.main(i)
    tag = extraCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = extraCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = 'U'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = b + B @ [963 - 322 * t, 147 - 70 * sin(t * 4.34), 47 + 20 * t]
        aim = b + B @ [-27, 66 - 34 * t, 73]
        mm = 44 - 4 * t
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot11(i=11, ver='M'):
    sprintCar.main(i)
    tag = sprintCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = sprintCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = '0'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        s0, path = sprintCar.route('P', 0)
        station = s0(2685) + (s0(2732) - s0(2685)) * (1.04 * t - 0.04 * t * t) + 14.8 - 3.1 * t
        h = path(station, 1)
        e = path(station) + unit(np.r_[-h[1], h[0], 0]) * (-305 + 69 * t) + [0, 0, 290 - 140 * t]
        aim = 0.72 * b + 0.28 * q + [0, 0, 85]
        mm = 49 - 8 * t
        if i == 13 and t > 0.81:
            t0 = np.clip((t - 0.81) / 0.18, 0, 1)
            t0 = t0 * t0 * (3 - 2 * t0)
            e = (1 - t0) * e + t0 * (b + mk(np.radians(-0.0 + 76)) @ [930, -270, 131])
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        angles0 += np.array([0.22 * sin(5.2 * s), 0.136 * sin(7.1 * s + 0.3), 0.5 * sin(4.01 * s) + 0.18 * sin(11.65 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot12(i=12, ver='M'):
    sprintCar.main(i)
    tag = sprintCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = sprintCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = '0'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = np.array([-22635.,-710.,358.], dtype=float)
        mm = 56
        j = m - 10
        start = max(0.0, (20 - j) / 35)
        tail = max(0.0, j - 20)
        e += np.array([-40 * start ** 1.82, -2080 * start ** 1.35 + 99 * (tail - 2 * (1 - np.exp(-tail / 2))), 89 * start])
        u0 = np.clip(tail / 18.0, 0, 1)
        u0 = u0 * u0 * (3 - 2 * u0)
        e[0] += u0 * (b[0] - 337 - e[0])
        aim = 0.59 * b + 0.41 * q + [48 + 18 * (1 - start), 0, 143 + 53 * start]
        if i == 13 and t > 0.81:
            t0 = np.clip((t - 0.81) / 0.18, 0, 1)
            t0 = t0 * t0 * (3 - 2 * t0)
            e = (1 - t0) * e + t0 * (b + mk(np.radians(-0.0 + 76)) @ [930, -270, 131])
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        angles0 += np.array([0.22 * sin(5.2 * s), 0.136 * sin(7.1 * s + 0.3), 0.5 * sin(4.01 * s) + 0.18 * sin(11.65 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data
def shot13(i=13, ver='M'):
    sprintCar.main(i)
    tag = sprintCar.tags[i - 1]
    n = 'GP' + tag + 'D%02d' % i + ver
    N = sprintCar.script[i - 1][-1]
    data = json.load(open(D / 'work' / ('extra%02d.json' % i)))
    f = np.array(data['F05_Body'])
    r = np.array(data['R01_Body'])

    def anchor(s, d, h):
        return (P[round(s * 2)] + np.r_[L[round(s * 2)] * d, h]) * loc
    ver = '0'
    pilot = []
    dist = []
    glass = []
    for m, (v, w) in enumerate(zip(f, r)):
        b = v[:3]
        M = mat(v[3:6])
        B = mk(np.radians(v[5]))
        q = w[:3]
        t = (m - 10) / (N - 1)
        s = (m - 10) / 24
        e = b + B @ [1190 - 330 * t + 88 * sin(6 * t), -295 - 112 * sin(t * 3.28), 150 - 83 * sin(t * 3.1)]
        aim = 0.66 * b + 0.34 * q + [0, 0, 81]
        mm = 52 - 15 * t
        d = np.array([0.9837, 0.1797])
        u0 = (e[:2] / loc[:2] - np.array([-217.85, -26.57])) @ d
        e[:2] += d * (min(3.55, u0) - u0) * loc[:2]
        if i == 13 and t > 0.81:
            t0 = np.clip((t - 0.81) / 0.18, 0, 1)
            t0 = t0 * t0 * (3 - 2 * t0)
            e = (1 - t0) * e + t0 * (b + mk(np.radians(-0.0 + 76)) @ [930, -270, 131])
        u = aim - e
        focus = np.linalg.norm(u) if i in (3, 5, 7, 8, 9, 11) else (b + M @ [0, 0, 48] - e) @ unit(u)
        angles0 = view(u)
        angles0 += np.array([0.14 * sin(3 * s + 0.9), 0.112 * sin(5.72 * s) + 0.035 * sin(19 * s), 0.185 * sin(4.5 * s + 0.44) + 0.048 * sin(13.6 * s)])
        angles0 += np.array([0.22 * sin(5.2 * s), 0.136 * sin(7.1 * s + 0.3), 0.5 * sin(4.01 * s) + 0.18 * sin(11.65 * s)])
        pilot.append([*e, *angles0, 1, 1, 1])
        dist.append([max(focus, 8), mm])
    p = np.array(pilot)
    p[:, 3:6] = np.unwrap(p[:, 3:6], period=360, axis=0)
    p[:, 4:6] -= np.gradient(p[:, 4:6], axis=0) * (0.36 + 0.16 * np.sin((np.arange(len(p)) - 8)[:, None] * 0.13))
    a = np.array(dist)
    a[:, 0] -= 0.48 * np.gradient(a[:, 0])
    dist = a.tolist()
    data['Pilot'] = p.tolist()
    data['Optics'] = dist
    if glass:
        data['Rear'] = glass
    return data

if __name__=='__main__':
 edited='--raw' not in sys.argv
 adjustments=json.load(open(root/'motion/edits.json'))
 args=[x for x in sys.argv[1:] if x!='--raw']
 for i,title in enumerate(edit,1):
  if args and str(i) not in args:continue
  calc=globals()['shot%d'%i]()
  ref=json.load(open(root/'shots'/(title+'.json')))
  assert set(calc)==set(ref)
  delta={}
  for key,a in calc.items():
   a=np.array(a)
   b=np.asarray(ref[key])
   assert a.shape==b.shape
   if a.shape[1]==9:a[:,3:6]+=360*np.round((b[10,3:6]-a[10,3:6])/360)
   if edited and key in adjustments[title]:a=a+np.asarray(adjustments[title][key])
   delta[key]=float(np.abs(a-b).max())
   calc[key]=a.tolist()
  (D/'work'/(title+'.json')).write_text(json.dumps(calc))
  print(title,'max absolute channel error',max(delta.values()),max(delta,key=delta.get),flush=True)
