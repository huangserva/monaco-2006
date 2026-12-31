# SPDX-License-Identifier: GPL-3.0-or-later
"""Wheel geometry in its own spindle frame. Y is the axle, Z world up before spin."""

def wheel(s, front):
    start()
    W = 0.135 if front else 0.175
    si = s

    def lathe(profile, mat, n=120, cap=False):

        def p(u, v):
            y, r = profile[round(u * (len(profile) - 1))]
            t = tau * v
            return (r * cos(t), s * y, r * sin(t))
        grid(len(profile) - 1, n, p, mat, True, caps=cap)
    shoulder = [(W - 0.016, 0.33), (W - 0.012, 0.3295), (W - 0.008, 0.3284), (W - 0.004, 0.3262), (W - 0.0009, 0.3227), (W + 0.002, 0.317), (W + 0.0031, 0.311), (W + 0.0035, 0.306), (W + 0.004, 0.303), (W + 0.0044, 0.298), (W + 0.0051, 0.29), (W + 0.006, 0.283), (W + 0.0062, 0.279), (W + 0.0066, 0.276), (W + 0.0068, 0.271), (W + 0.0072, 0.262), (W + 0.00764, 0.247), (W + 0.00785, 0.235), (W + 0.00755, 0.225), (W + 0.0072, 0.215), (W + 0.0061, 0.208), (W + 0.0054, 0.203), (W + 0.005, 0.2), (W + 0.0057, 0.198), (W + 0.0056, 0.197), (W + 0.0049, 0.193), (W + 0.0055, 0.19), (W + 0.003, 0.185), (W + 0.002, 0.18), (W - 0.001, 0.177), (W - 0.007, 0.174)]
    for sidewall in [-1, 1]:
        lathe([(sidewall * y, r) for y, r in shoulder], 'Rubber', 176)
        for k in [9, 12, 21, 26]:
            y, r = shoulder[k]
            lathe([(sidewall * y, r + 0.0011), (sidewall * (y + 0.0007), r + 0.0004), (sidewall * (y + 0.0008), r - 0.0005), (sidewall * y, r - 0.001)], 'Flank', 112)
    a = W - 0.016
    tread = [(-a, 0.33), (-a + 0.002, 0.32995)]
    for j in [-1.5, -0.5, 0.5, 1.5]:
        center = j * (0.047 if front else 0.061)
        offsets = [(-0.016, 0.3299), (-0.0105, 0.32992), (-0.009, 0.32981), (-0.0077, 0.32945), (-0.0068, 0.32859), (-0.0059, 0.3271), (-0.00495, 0.323), (-0.0037, 0.32198), (-0.00295, 0.32156)]
        tread.extend([(center + o, r) for o, r in offsets] + [(center - o, r) for o, r in offsets[::-1]])
    tread.extend([(a - 0.002, 0.32995), (a, 0.33)])

    def tr(u, v):
        y, r = tread[round(u * (len(tread) - 1))]
        return (r * cos(tau * v), s * y, r * sin(tau * v))

    def surface(u, v):
        k = round(u * (len(tread) - 1))
        return 'Channel' if min(tread[k][1], tread[k + 1][1]) < 0.327 else 'Tread'
    grid(len(tread) - 1, 540, tr, surface, True, scale=(W * 3.91, 4.04))
    lathe([(W - 0.035, 0.168), (W - 0.014, 0.177), (W - 0.003, 0.182), (W + 0.002, 0.182), (W + 0.005, 0.18), (W + 0.006, 0.177), (W + 0.006, 0.172), (W + 0.004, 0.169), (W + 0.001, 0.168), (W, 0.164), (W - 0.011, 0.16), (W - 0.026, 0.155), (-W + 0.017, 0.155), (-W + 0.006, 0.157), (-W + 0.003, 0.17), (-W + 0.008, 0.18)], 'Machined' if F else 'Alloy')
    lathe([(W + 0.005, 0.175), (W + 0.0064, 0.1745), (W + 0.0064, 0.173), (W + 0.005, 0.172)], 'Chrome')
    lathe([(W - 0.007, 0.17), (W + 0.002, 0.17), (W + 0.002, 0.161), (W - 0.004, 0.158), (W - 0.02, 0.156)], 'Alloy' if F else 'DarkSteel')
    lathe([(W + 0.002, 0.164), (W + 0.003, 0.1637), (W + 0.003, 0.163), (W + 0.002, 0.1624)], 'Pin' if F else 'Rim')
    lathe([(-W + 0.015, 0.1554), (W - 0.024, 0.1554)], 'Skid')
    count = 14 if F else 12
    for j in range(count):
        t = tau * j / count + 0.027

        def spoke(u, v):
            r = 0.037 + 0.126 * u
            t1 = t + (0.028 if F else -0.048) * sin(u * pi)
            w = (0.0083 + 0.0114 * (1 - u) ** 4 + 0.0052 * u ** 7) * sp(cos(tau * v), 0.5)
            offset = W - 0.057 + 0.032 * sin(pi * u * 0.65) + 0.007 * u + (0.0145 + 0.005 * (1 - u)) * sp(sin(tau * v), 0.6)
            return (r * cos(t1) - w * sin(t1), s * offset, r * sin(t1) + w * cos(t1))
        grid(16, 16, spoke, 'Rim' if F else 'Alloy', True, caps=True)
        if F:
            curve(lambda u: spoke(0.18 + 0.76 * u, 0.19), 0.00082, 'Alloy', 10, 5)
        tt = t + pi / count
        disk((0.048 * cos(tt), s * (W - 0.027), 0.048 * sin(tt)), (0, s, 0), 0.0045, 0.004, 'Core', 12)
    lathe([(-0.067, 0.052), (W - 0.058, 0.059), (W - 0.045, 0.059), (W - 0.033, 0.056), (W - 0.027, 0.051), (W - 0.027, 0.035), (W - 0.031, 0.031), (-0.064, 0.027)], 'Machined' if F else 'Alloy')
    lathe([(W - 0.029, 0.04), (W - 0.024, 0.041), (W - 0.019, 0.04), (W - 0.017, 0.036), (W - 0.017, 0.03)], 'DarkSteel')
    lathe([(W - 0.018, 0.037), (W - 0.016, 0.037), (W - 0.014, 0.034)], 'Gold')

    def nut(u, v):
        ds = [(-0.018, 0.029), (-0.015, 0.033), (-0.001, 0.033), (0.003, 0.0295), (0.004, 0.023), (0.002, 0.021), (-0.013, 0.021)]
        y, r = ds[round(u * 6)]
        t = tau * v
        r += 0.0018 * cos(12 * t) ** 3 * (0 < u < 0.54)
        return (r * cos(t), s * (W + y), r * sin(t))
    grid(6, 96, nut, 'NutB' if s > 0 else 'NutR', True)
    lathe([(W - 0.012, 0.021), (W + 0.001, 0.0215), (W + 0.0045, 0.021), (W + 0.005, 0.019), (W + 0.0034, 0.016), (W - 0.022, 0.0152)], 'Machined', 60)
    disk((0, s * (W - 0.018), 0), (0, s, 0), 0.02, 0.003, 'Core', 32)
    for t in [pi / 2, pi * 1.5]:
        disk((0.026 * cos(t), s * (W + 0.004), 0.026 * sin(t)), (0, s, 0), 0.0023, 0.003, 'Lemon', 10)
    for t in [0.13, pi + 0.13]:
        pt = V((0.148 * cos(t), s * (W - 0.016), 0.148 * sin(t)))
        tube(pt, pt + V((0, s * 0.021, 0)), 0.0034, 'DarkSteel', n=12)
        tube(pt + V((0, s * 0.015, 0)), pt + V((0, s * 0.023, 0)), 0.004, 'Bolt', n=8)
    for frontface in [-1, 1]:
        k = frontface * 0.0136
        lathe([(k - 0.0037, 0.059), (k - 0.0037, 0.135), (k - 0.0028, 0.137), (k + 0.003, 0.137), (k + 0.0037, 0.135), (k + 0.0037, 0.059)], 'Rotor', 96)
    for j in range(48):
        t = tau * j / 48
        p = [(r * cos(t + a), -s * 0.011, r * sin(t + a)) for r, a in [(0.073, 0), (0.133, 0.12), (0.134, 0.15), (0.073, 0.05)]]
        polygon(p, (0, s * 0.022, 0), 'DarkSteel')
        for ring in [0, 1]:
            a = t + 0.048 * ring
            rad = 0.105 + 0.018 * ring
            disk((rad * cos(a), s * 0.01725, rad * sin(a)), (0, s, 0), 0.0026, 0.0008, 'Core', 7)
        if j % 4 == 0:
            bolt((0.067 * cos(t), s * 0.01783, 0.067 * sin(t)), (0, s, 0), 0.0048, 'Gold', False)
    for j in (0, 1):
        ang = j * pi - 0.32
        disk((0.282 * cos(ang), s * (W + 0.0068), 0.282 * sin(ang)), (0, s, 0), 0.0038, 0.0012, 'Pin' if j else 'NutR', 12)
    for j in range(72):
        a = j * tau / 72 + 0.04
        tube((0.299 * cos(a), s * (W + 0.004), 0.299 * sin(a)), (0.304 * cos(a), s * (W + 0.004), 0.304 * sin(a)), 0.00056, 'Flank', n=5)

def hub(s, front):
    start()
    tube((0, 0, 0), (0, -s * 0.164, 0), 0.0235, 'Alloy', 0.0245, 32)
    egg((-0.006, -s * 0.119, 0), (0.073, 0.032, 0.114), 'Carbon', 0.72)
    for y in [-0.032, 0.032]:

        def jaw(u, v):
            t = pi + 0.89 * (u - 0.52)
            a = tau * v
            r = 0.119 + (0.024 - 0.004 * cos(tau * u)) * sp(cos(a), 0.52)
            return (r * cos(t), s * (y + 0.0121 * sp(sin(a), 0.54)), r * sin(t))
        grid(20, 16, jaw, 'Hot' if F else 'DarkSteel', True, caps=True)
        for z in [-0.032, 0.032]:
            disk((-0.112, s * y, z), (0, s, 0), 0.015, 0.028, 'Machined', 14)
            bolt((-0.112, s * (y + copysign(0.014, y)), z), (0, s * copysign(1, y), 0), 0.005, 'Bolt')
    for t in [pi - 0.315, pi + 0.315, pi]:
        tube((0.1465 * cos(t), -0.036, 0.1465 * sin(t)), (0.1465 * cos(t), 0.036, 0.1465 * sin(t)), 0.0068, 'Alloy', n=10)
    pipe([(-0.115, -s * 0.038, 0.052), (-0.104, -s * 0.095, 0.078), (-0.045, -s * 0.14, 0.062), (-0.01, -s * 0.137, 0.083)], 0.0045, 'Wire', 20, 8)
    for dx, dz in [(-0.017, 0.088), (0.016, 0.088), (-0.017, -0.085), (0.018, -0.085), (-0.047, 0.016)]:
        center = (dx, -s * (0.136 if front else 0.144), dz)
        disk(center, (0, 0, 1), 0.013, 0.025, 'Machined', 12)
        bolt(V(center) + V((0, 0, 0.013)), (0, 0, 1), 0.008, 'Rim', False)

    def scoop(u, v):
        t = tau * v
        c = cos(t)
        a = sin(t)
        width = 0.021 + 0.009 * u
        return (0.028 + 0.087 * u, -s * (0.139 + 0.046 * u + width * sp(c, 0.55)), 0.008 + 0.021 * u + (0.042 + 0.009 * u) * sp(a, 0.55))
    grid(12, 32, scoop, 'Carbon', True)
    curve(lambda t: scoop(1, t), 0.0031, 'Flank', 34, 7, loop=True)
    grid(2, 32, lambda u, v: (0.096, -s * (0.181 + 0.026 * sp(cos(tau * v), 0.55) * u), 0.028 + 0.047 * sp(sin(tau * v), 0.55) * u), 'Shadow', True)
    for i in range(-3, 4):
        tube((0.099, -s * (0.181 + 0.006 * i), -0.01), (0.099, -s * (0.181 + 0.006 * i), 0.064), 0.001, 'Alloy', n=5)
