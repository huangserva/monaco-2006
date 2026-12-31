# SPDX-License-Identifier: GPL-3.0-or-later
"""Seat, coaming, steering console and two original helmet liveries. No face or hands."""

def interior():
    seatcol = 'Rosso' if F else 'Sun'
    egg((0.048, 0, 0.431), (0.353, 0.236, 0.081), 'Shadow', 0.56)
    egg((-0.14, 0, 0.536), (0.156, 0.192, 0.134), 'Pad', 0.5)
    for s in [-1, 1]:
        A = [(-0.564, s * 0.158, 0.518, 0.065, 0.078), (-0.384, s * 0.194, 0.55, 0.078, 0.114), (-0.255, s * 0.222, 0.578, 0.083, 0.12), (-0.171, s * 0.232, 0.585, 0.071, 0.108), (-0.077, s * 0.239, 0.569, 0.065, 0.074), (0.055, s * 0.244, 0.543, 0.059, 0.052), (0.195, s * 0.232, 0.54, 0.052, 0.051), (0.31, s * 0.214, 0.551, 0.055, 0.058), (0.452, s * 0.195, 0.544, 0.049, 0.073), (0.61, s * 0.184, 0.517, 0.036, 0.073)]
        coam = loft(A, seatcol, 0.57, 69, 44)
        pass
        pass
        curve(lambda u: coam(-0.407 + 0.797 * u, pi / 2 + s * 0.66, 0.0004), 0.00105, 'Seal', 42, 8)
        for i in [-0.363, -0.201, -0.068, 0.08, 0.236, 0.364]:
            p = coam(i, pi / 2 - s * 0.47, 0.0017)
            bolt(p, (0, 0.31 * s, 0.935), 0.0043)
        b = [(-0.285, 0.132 * s, 0.529, 0.046, 0.131), (-0.187, 0.158 * s, 0.546, 0.056, 0.139), (-0.063, 0.177 * s, 0.537, 0.035, 0.084), (0.062, 0.189 * s, 0.503, 0.031, 0.069), (0.221, 0.173 * s, 0.483, 0.036, 0.091), (0.334, 0.153 * s, 0.481, 0.049, 0.099), (0.396, 0.143 * s, 0.493, 0.054, 0.084)]
        pad = loft(b, 'Carbon', 0.63, 42, 32)
        curve(lambda u: pad(-0.251 + 0.507 * u, pi / 2 + s * 0.49, 0.0011), 0.0035, 'Liner', 29, 7)
        for j in range(18):
            x = -0.215 + 0.025 * j
            tube(pad(x, pi / 2 + s * 0.56, 0.003), pad(x + 0.012, pi / 2 + s * 0.56, 0.003), 0.0007, 'Wire', n=5)
        egg((-0.155, s * 0.146, 0.608), (0.112, 0.036, 0.058), 'Pad', 0.56)

        def belt(u, v):
            return (-0.132 + 0.289 * u, s * (0.146 - 0.074 * u + 0.056 * (v - 0.5)), 0.573 - 0.071 * u + 0.022 * sin(pi * u))
        grid(23, 10, belt, 'Harness' if F else 'Ocean')
        for a in [0.05, 0.94]:
            curve(lambda u: belt(u, a), 0.0011, 'Pin', 20, 5)
        pass

    def screen(u, v):
        a = 1.52 * (u - 0.5) * 2
        return V((0.287 + 0.131 * cos(a) + v * 0.018, 0.201 * sin(a), 0.571 + 0.044 * cos(a) + v * (0.024 + 0.012 * cos(a))))
    grid(48, 6, screen, 'GlassEdge')
    curve(lambda u: screen(u, 1), 0.0017, 'Rim', 44, 7)
    curve(lambda u: screen(u, 0), 0.0028, 'Seal', 44, 7)
    for j in range(9):
        bolt(screen(0.078 + 0.844 * j / 8, 0.084), (1, 0, 0.37), 0.0024, 'Machined', False)
    wheel_console()
    helmet()

def wheel_console():

    def point(y, z, depth=0):
        return V((0.226 + 0.372 * z - depth, y, 0.553 + z + 0.283 * depth))
    tube((0.398, 0, 0.454), (0.247, 0, 0.554), 0.023, 'Carbon', 0.019, 22)
    for c, w, d, m in [(0.0, 0.048, 0.028, 'Alloy'), (0.006, 0.037, 0.023, 'Gold'), (0.019, 0.031, 0.021, 'Carbon')]:
        disk(point(0, 0, c), (-1, 0, 0.372), w, d, m, 25)

    def outline(t):
        y = 0.132 * sp(cos(t * tau), 0.54)
        z = 0.085 * sp(sin(t * tau), 0.6)
        return point(y, z)
    curve(outline, lambda t: 0.012 + 0.005 * abs(cos(tau * t)) ** 3, 'Pad', 73, 12, loop=True)
    pts = [(-0.091, 0.081), (-0.059, 0.096), (0.053, 0.096), (0.095, 0.076), (0.106, 0.017), (0.076, -0.058), (0.051, -0.07), (-0.058, -0.07), (-0.085, -0.045), (-0.106, 0.005)]
    polygon([point(y, z, 0.005) for y, z in pts], (0.016, 0, -0.006), 'Carbon')
    for s in [-1, 1]:
        polygon([point(s * y, z, -0.024) for y, z in [(0.061, 0.058), (0.132, 0.073), (0.137, 0.058), (0.127, -0.031), (0.099, -0.05), (0.079, -0.017)]], (0.005, 0, -0.001), 'Machined')
        for j, ma in enumerate(['Rosso', 'Teal', 'Sun', 'Sky', 'Orange', 'Milk']):
            y = s * (0.076 + j % 2 * 0.018)
            z = 0.067 - j // 2 * 0.022
            pt = point(y, z, 0.013)
            disk(pt, (-1, 0, 0.372), 0.009, 0.006, 'Machined', 12)
            disk(pt + V((-0.004, 0, 0.002)), (-1, 0, 0.372), 0.007, 0.008, ma, 12)
        for j, z in enumerate([-0.006, -0.04]):
            y = 0.051 * s
            pt = point(y, z, 0.015)
            disk(pt, (-1, 0, 0.372), 0.016, 0.01, 'DarkSteel', 16)
            disk(pt + V((-0.006, 0, 0.002)), (-1, 0, 0.372), 0.013, 0.011, 'NutR' if j else 'NutB', 12)
            tube(pt + V((-0.013, 0, 0.004)), pt + V((-0.011, s * 0.009, 0.012)), 0.002, 'Milk', n=6)
    polygon([point(y, z, 0.009) for y, z in [(-0.058, 0.041), (0.058, 0.041), (0.058, 0.084), (-0.058, 0.084)]], (0.004, 0, -0.001), 'Glass')
    for j in range(13):
        p = point((j - 6) * 0.009, 0.089, 0.011)
        disk(p, (-1, 0, 0.35), 0.0027, 0.005, ['Teal', 'Orange', 'NutR'][min(2, j // 5)], 9)
    for i in range(3):
        y = (i - 1) * 0.028
        pt = point(y, 0.009, 0.018)
        disk(pt, (-1, 0, 0.34), 0.01, 0.011, 'Gold' if i == 1 else 'Rim', 11)
        bolt(pt + V((-0.007, 0, 0.002)), (-1, 0, 0.34), 0.004)

def helmet():
    H = [(0.539, -0.017, 0.102, 0.084), (0.553, -0.028, 0.135, 0.101), (0.583, -0.025, 0.15, 0.12), (0.614, -0.03, 0.152, 0.134), (0.651, -0.039, 0.151, 0.139), (0.674, -0.044, 0.152, 0.139), (0.718, -0.045, 0.151, 0.134), (0.748, -0.046, 0.142, 0.127), (0.778, -0.048, 0.125, 0.111), (0.801, -0.05, 0.102, 0.091), (0.819, -0.051, 0.064, 0.058), (0.827, -0.052, 0.024, 0.022), (0.828, -0.052, 0.002, 0.002)]

    def skull(t, z, d=0):
        x, rx, ry = interp(H, z)
        a = cos(t)
        b = sin(t)
        chin = clamp((0.662 - z) / 0.086)
        return V((x + (rx + d) * sp(a, 0.943) + 0.0091 * max(0, a) ** 3 * chin, (ry + d) * sp(b, 0.953), z + d * clamp((z - 0.728) * 10)))
    color = 'Rosso' if F else 'Sky'
    grid(60, 96, lambda u, v: skull(tau * v, 0.539 + 0.289 * u), color, True, scale=(0.67, 1.72), caps=True)

    def band(z0, z1, mat, offset=0.0013, amp=0, curve=0):

        def pos(u, v):
            a = tau * u
            z = z0 + (z1 - z0) * v + amp * cos(a) + curve * sin(a) ** 2
            return skull(a, z, offset)
        grid(88, 6, pos, mat)
    band(0.544, 0.556, 'Carbon', 0.0019)
    band(0.556, 0.563, 'Alloy', 0.0014)
    if F:
        band(0.578, 0.584, 'Gold', 0.0017, 0.005)
        band(0.589, 0.611, 'Milk', 0.0015, 0.002, 0.012)
        band(0.612, 0.616, 'Gold', 0.0016, 0.002, 0.012)
        band(0.711, 0.717, 'Gold', 0.0016, 0.002, -0.014)
        band(0.717, 0.747, 'Pearl', 0.0016, 0.003, -0.013)
        band(0.747, 0.751, 'Gold', 0.0017, 0.003, -0.013)
        band(0.755, 0.764, 'Curb', 0.0015, 0.006, -0.016)
        band(0.776, 0.779, 'Pearl', 0.00175, 0.004, 0.001)
        band(0.78, 0.781, 'Pin', 0.00183, 0.004, 0.001)
    else:
        band(0.557, 0.59, 'Sun', 0.0015)
        band(0.592, 0.627, 'Sun', 0.0019, 0.004, 0.0)
        band(0.628, 0.715, 'Rosso', 0.0016, -0.001, -0.021)
        band(0.655, 0.698, 'Sun', 0.0021, -0.001, -0.021)
        band(0.702, 0.715, 'Milk', 0.0024, 0.001, -0.021)
        band(0.714, 0.746, 'Pearl', 0.0021, 0.003, -0.018)
        band(0.746, 0.764, 'Ocean', 0.0023, 0.002, -0.015)
        band(0.779, 0.816, 'HBlue', 0.0013)
        band(0.79, 0.828, 'Ocean', 0.00205)
        band(0.788, 0.79, 'Pearl', 0.00233)

        def brow(u, v, e):
            a = (u - 0.5) * 2.1
            return skull(a, 0.751 + 0.0335 * v - 0.0025 * sin(a) ** 2, e)
        grid(58, 10, lambda u, v: brow(u, v, 0.0032), 'Azzurro')
        curve(lambda t: brow(t, 0.007, 0.00375), 0.00161, 'Sun', 37, 8)
        curve(lambda t: brow(t, 0.985, 0.00375), 0.00102, 'Milk', 37, 8)
        pass
        for pos in [0.008, 0.86]:
            pass

        def topmark(u, v):
            dy = (u - 0.5) * 1.23
            dx = (0.53 - v) * 1.91
            raw = math.hypot(dy, dx)
            z = 0.82788 - (0.0111 * raw * raw + 0.00072 * raw)
            return skull(atan2(dy, dx), z, 0.00264)
        pass
    for s in [-1, 1]:
        for k, (height, thick, ma) in enumerate([(0.751, 0.004, 'Gold' if F else 'Milk'), (0.762, 0.012, 'Milk' if F else 'Sun'), (0.777, 0.004, 'Gold' if F else 'Rosso')]):

            def ribbon(u, v):
                a = 0.22 + 2.77 * u
                return skull(s * a, height + thick * v + 0.009 * sin(2.4 * a) - 0.027 * sin(0.96 * a) ** 4, 0.0025)
            grid(53, 4, ribbon, ma)
        if F:
            for j in range(4):
                a = 0.41 + 0.6 * j

                def star(u, v):
                    k = round(v * 10)
                    r = (0.0121 if k % 2 == 0 else 0.0054) * u
                    return skull(s * (a + cos(k * pi / 5) * r / 0.105), 0.798 + sin(k * pi / 5) * r * 0.72, 0.00245)
                grid(2, 10, star, 'Pin', True)
        else:
            for z in [0.785, 0.793]:
                curve(lambda t: skull(s * (0.88 + 0.61 * t), z + 0.009 * t, 0.0022), 0.0013, 'Pin', 12, 6)
            curve(lambda t: skull(s * 1.162, 0.776 + t * 0.036, 0.0028), 0.002, 'Pin', 13, 6)
        a = 1.7 * s
        p = skull(a, 0.635, 0.0037)
        ax = (cos(a), sin(a), 0)
        disk(p, ax, 0.0126, 0.0055, 'Carbon', 24)
        disk(p + V(ax) * 0.003, ax, 0.009, 0.005, 'Machined', 14)
        bolt(p + V(ax) * 0.0067, ax, 0.0052, 'DarkSteel')
        pass
        pass
        pass

    def visor(a, v, e=0.005):
        x = a / 1.4
        z0 = 0.639 + 0.022 * abs(x) ** 1.9
        z1 = 0.717 - 0.006 * abs(x) ** 1.8
        z = z0 + (z1 - z0) * v
        return skull(a, z, e + 0.0033 * (1.0 - x * x) * sin(pi * clamp(v)))
    for w, l, h, ma, e in [(1.458, -0.069, 1.067, 'Seal', 0.0037), (1.386, 0, 1, 'GlassEdge', 0.0052), (1.359, 0.04, 0.964, 'Glass', 0.0062), (1.267, 0.873, 0.918, 'Tint', 0.0067)]:
        grid(61, 16 if l == 0.04 else 6, lambda u, v: visor((u - 0.5) * 2 * w, l + (h - l) * v, e), ma)
    for s in [-1, 1]:
        p = visor(1.307 * s, 0.496, 0.0082)
        ax = (0.227, 0.974 * s, 0.081)
        disk(p, ax, 0.0125, 0.006, 'DarkSteel', 16)
        bolt(p + V(ax) * 0.004, ax, 0.0072, 'Rim')
        for i in [0.84, 1.019]:
            q = visor(i * s, 0.487, 0.0075)
            bolt(q, (cos(i), s * sin(i), 0), 0.0031, 'Bolt', False)
        for j in range(3):
            curve(lambda u: skull(s * (0.143 + 0.208 * u), 0.582 + j * 0.0068 + 0.0037 * u, 0.0023), 0.00145, 'Seal', 13, 6)
        if F:
            curve(lambda t: skull(s * (0.44 + 0.29 * t), 0.769 + 0.009 * t, 0.0025), 0.0033, 'Curb', 12, 7)
        else:
            curve(lambda t: skull(s * (0.428 + 0.273 * t), 0.795 + 0.007 * t, 0.00254), 0.0024, 'Ocean', 12, 7)
    pass
    grid(24, 7, lambda u, v: skull((u - 0.5) * 0.38, 0.566 + 0.022 * v, 0.0034), 'Core')
    for k in range(4):
        curve(lambda t: skull(-0.164 + 0.328 * t, 0.568 + 0.0055 * k, 0.0047), 0.0014, 'Wire', 15, 5)
