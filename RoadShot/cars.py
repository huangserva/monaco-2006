# SPDX-License-Identifier: GPL-3.0-or-later
"""Generate two original, unbranded electric sprint prototypes in Blender."""
import sys
from math import cos, sin, tau
from pathlib import Path
import bpy, bmesh, json
from math import pi, copysign
from mathutils import Vector as V

if not bpy.app.background or '--' not in sys.argv:
    raise SystemExit('Use blender -b --factory-startup -P cars.py -- NEW_DIRECTORY')
target = Path(sys.argv[sys.argv.index('--') + 1]).resolve()
target.mkdir(parents=True)


def color(name, rgb, rough, metal):
    material = bpy.data.materials.new(car + '_' + name)
    material.diffuse_color = (*rgb, 1)
    material.use_nodes = True
    node = material.node_tree.nodes['Principled BSDF']
    for key, value in [('Base Color', (*rgb, 1)), ('Roughness', rough), ('Metallic', metal)]:
        node.inputs[key].default_value = value
    return material


def add(points, polygons, material, smooth=False):
    mesh = bpy.data.meshes.new('Surface')
    mesh.from_pydata(points, [], polygons)
    mesh.materials.append(material)
    mesh.update()
    uv = mesh.uv_layers.new(name='CornerMap')
    for p in mesh.polygons:
        p.use_smooth = smooth
        # A local, nondegenerate chart per face. Overlap is intentional for solid colours.
        for j,index in enumerate(p.loop_indices):
            t = tau*j/p.loop_total
            uv.data[index].uv = (.5+.5*cos(t),.5+.5*sin(t))
    obj = bpy.data.objects.new('Shell', mesh)
    bpy.context.collection.objects.link(obj)
    group.append(obj)


def sweep(sections, material, axis='x', segments=32, rounded=True):
    # Axial coordinate, section centre and two radii. Ring order faces outwards.
    vertices, faces = [], []
    for d, u, v, a, b in sections:
        for j in range(segments):
            angle = j * tau / segments
            r, s = u + a*cos(angle), v + b*sin(angle)
            vertices.append((d, r, s) if axis == 'x' else (s, d, r))
    for i in range(len(sections)-1):
        for j in range(segments):
            a = i*segments+j
            b = i*segments+(j+1)%segments
            faces.append((a,b,b+segments,a+segments))
    faces.extend([tuple(reversed(range(segments))), tuple(range(len(vertices)-segments,len(vertices)))])
    add(vertices, faces, material, rounded)


def box(x, y, z, dx, dy, dz, material):
    pts = [(x+i*dx/2, y+j*dy/2, z+k*dz/2) for k in (-1,1)
           for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]]
    add(pts, [(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)], material)


def export(suffix, position=(0,0,0)):
    name = car+'_'+suffix
    bpy.ops.object.select_all(action='DESELECT')
    for part in group:
        part.select_set(True)
    bpy.context.view_layer.objects.active = group[0]
    if len(group)>1:
        bpy.ops.object.join()
    obj = bpy.context.object
    obj.name = name
    obj.data.name = name
    result = bpy.ops.export_scene.fbx(filepath=str(target/(name+'.fbx')), use_selection=True,
        axis_forward='-Y', axis_up='Z', apply_unit_scale=True, apply_scale_options='FBX_SCALE_ALL',
        object_types={'MESH'}, mesh_smooth_type='FACE', bake_anim=False, use_custom_props=False)
    if 'FINISHED' not in result:
        raise RuntimeError(name)
    obj.location = position
    print('EXPORTED',name,len(obj.data.vertices),[m.name for m in obj.data.materials])
    group.clear()
    return obj


def sp(x, n):
    return copysign(abs(x) ** n, x)

def start():
    global verts, faces, uvs, ids
    verts = []
    faces = []
    uvs = []
    ids = []

def grid(n, m, fn, mat, loop=False, tile=None, scale=(1, 1), caps=False):
    off = len(verts)
    q = m if loop else m + 1
    for i in range(n + 1):
        for j in range(q):
            verts.append(tuple(fn(i / n, j / m)))
    if not tile and tile != 0 and (scale == (1, 1)):

        def vv(i, j):
            return V(verts[off + i * q + j % q])
        ulen = sum(((vv(i + 1, m // 3) - vv(i, m // 3)).length for i in range(n)))
        vlen = sum(((vv(n // 2, j + 1) - vv(n // 2, j)).length for j in range(m)))
        scale = (max(0.004, ulen / 0.512), max(0.004, vlen / 0.512))

    def uv(u, v):
        if tile != None:
            return ((tile % 4 + 0.006 + u * 0.988) / 4, 1 - (tile // 4 + 1 - 0.006 - v * 0.988) / 8)
        return (u * scale[0], v * scale[1])
    for i in range(n):
        for j in range(m):
            a = off + i * q + j
            b = off + i * q + (j + 1) % q
            faces.append((a, a + q, b + q, b))
            ids.append(mat(i / n, j / m) if callable(mat) else mat)
            u = i / n
            v = j / m
            w = (i + 1) / n
            z = (j + 1) / m
            uvs.extend([uv(u, v), uv(w, v), uv(w, z), uv(u, z)])
    if caps:
        for i in [0, n]:
            faces.append(tuple((off + i * q + j for j in (range(q) if i == 0 else reversed(range(q))))))
            ids.append(mat(i / n, 0) if callable(mat) else mat)
            uvs.extend([(0.5 + 0.48 * cos(tau * j / q), 0.5 + 0.48 * sin(tau * j / q)) for j in (range(q) if i == 0 else reversed(range(q)))])

def tube(a, b, r, mat, s=None, n=18, flat=1):
    a, b = (V(a), V(b))
    d = (b - a).normalized()
    x = d.orthogonal().normalized() if abs(d.z) > 0.97 else d.cross(V((0, 0, 1))).normalized()
    y = d.cross(x)
    grid(1, n, lambda u, v: a.lerp(b, u) + (x * cos(tau * v) + y * (flat * sin(tau * v))) * (r + ((s if s != None else r) - r) * u), mat, True, scale=((b - a).length / 0.512, r * 12), caps=True)

def interp(A, x):
    k = next((i for i in range(len(A) - 1) if x < A[i + 1][0]), len(A) - 2)
    a, b = A[k:k + 2]
    c = A[max(0, k - 1)]
    d = A[min(len(A) - 1, k + 2)]
    dx = b[0] - a[0]
    t = max(0, min(1, (x - a[0]) / dx))
    return [a[j] * (1 - 3 * t * t + 2 * t ** 3) + b[j] * (3 * t * t - 2 * t ** 3) + dx * ((b[j] - c[j]) / (b[0] - c[0]) * t * (1 - t) ** 2 + (d[j] - a[j]) / (d[0] - a[0]) * t * t * (t - 1)) for j in range(1, len(a))]

def loft(A, mat, p=0.66, n=55, m=52, caps=True):

    def pos(x, a, dr=0):
        y, z, w, h = interp(A, x)
        return (x, y + (w + dr) * sp(cos(a), p), z + (h + dr) * sp(sin(a), p))
    grid(n, m, lambda u, v: pos(A[0][0] + (A[-1][0] - A[0][0]) * u, tau * v), mat, True, scale=((A[-1][0] - A[0][0]) / 0.512, max((p[3] + p[4] for p in A)) * 5.6), caps=caps)
    return pos

def foil(A, mat, sg=1, vertical=False, n=28, m=24, bend=0.034):

    def point(u, v):
        y = A[0][0] + (A[-1][0] - A[0][0]) * u
        x, z, c, h, th = interp(A, y)
        t = (1 - cos(tau * v)) * 0.5
        X = x + c * (0.5 - t)
        Z = z + h * (t - 0.48) + th * sin(tau * v) * (1.3 - t) - bend * min(0.32, c) * sin(pi * t)
        return (X, sg * Z, y) if vertical else (X, sg * y, Z)
    grid(n, m, point, mat, True, caps=True)
    return point

def clamp(x, a=0, b=1):
    return max(a, min(b, x))

def curve(fun, r, mat, n=45, m=8, flat=1, loop=False):
    ps = [V(fun(i / n)) for i in range(n + 1)]
    xx = []
    yy = []
    for i, p in enumerate(ps):
        tangent = (ps[min(n, i + 1)] - ps[max(0, i - 1)]).normalized()
        if not i:
            u = tangent.orthogonal().normalized()
        else:
            u = (xx[-1] - tangent * xx[-1].dot(tangent)).normalized()
        xx.append(u)
        yy.append(tangent.cross(u))

    def pt(u, v):
        i = round(u * n)
        a = tau * v
        return ps[i] + (xx[i] * cos(a) + yy[i] * (flat * sin(a))) * (r if not callable(r) else r(u))
    grid(n, m, pt, mat, True, caps=not loop)

def pointfit(A, u):
    return interp(A, A[0][0] + u * (A[-1][0] - A[0][0]))

def pipe(points, r, mat, n=32, m=10, flat=1):
    curve(lambda t: pointfit([(i, *a) for i, a in enumerate(points)], t), r, mat, n, m, flat)

def disk(c, axis, r, depth, ma, segments=16):
    c = V(c)
    ax = V(axis).normalized()
    tube(c - ax * depth * 0.5, c + ax * depth * 0.5, r, ma, n=segments)

def torus(c, axis, r, w, ma, n=48, m=10):
    c = V(c)
    z = V(axis).normalized()
    e = z.orthogonal().normalized()
    v = z.cross(e)
    grid(m, n, lambda u, t: c + (e * cos(t * tau) + v * sin(t * tau)) * (r + w * cos(tau * u)) + z * w * sin(tau * u), ma, True)

def make_mesh(name):
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.update()
    ob = bpy.data.objects.new(name, me)
    bpy.context.collection.objects.link(ob)
    slots = list(dict.fromkeys(ids))
    for s in slots:
        me.materials.append(bpy.data.materials[s])
    me.polygons.foreach_set('material_index', [slots.index(s) for s in ids])
    uv = me.uv_layers.new(name='UVMap')
    uv.data.foreach_set('uv', [e for pair in uvs for e in pair])
    bm = bmesh.new()
    bm.from_mesh(me)
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    for fc in bm.faces:
        fc.smooth = len(fc.verts) == 4
    bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4])
    bm.to_mesh(me)
    bm.free()
    me.update()
    group.append(ob)

def cast_wheel(s):
    start()
    W = 0.158
    a = 0.112

    def lathe(profile, mat, n=120, cap=False):

        def p(u, v):
            y, r = profile[round(u * (len(profile) - 1))]
            t = tau * v
            return (r * cos(t), s * y, r * sin(t))
        grid(len(profile) - 1, n, p, mat, True, caps=cap)
    for side in (-1, 1):
        lathe([(side * y, r) for y, r in [(a, 0.35), (0.14, 0.333), (W, 0.294), (W, 0.19), (0.144, 0.163)]], rubber.name, 64)
    tread = [(-a, 0.35)]
    for center in [-0.078, -0.026, 0.026, 0.078]:
        offsets = [(-0.012, 0.3495), (-0.008, 0.3494), (-0.005, 0.348), (-0.003, 0.343)]
        tread.extend([(center + o, r) for o, r in offsets] + [(center - o, r) for o, r in offsets[::-1]])
    tread.append((a, 0.35))
    cuts = [(0, 0.004), (0.25, 0), (0.5, 0), (0.75, 0)]
    N = 64

    def tr(u, v):
        j = round(v * N)
        k = round(u * (len(tread) - 1))
        y, r = tread[k]
        angle, depth = cuts[j % len(cuts)]
        d = abs(y / a)
        ang = tau * (j // len(cuts) + angle) / 16 + 0.14 * (d ** 1.56 - 1)
        depth *= clamp((a - abs(y)) / 0.008) * clamp(abs(y) / 0.016)
        r = min(r, 0.35 - depth) if depth > 8e-05 else r - depth
        return (r * cos(ang), s * y, r * sin(ang))
    grid(len(tread) - 1, N, tr, rubber.name, True, scale=(1, 4))
    lathe([(-W, 0.185), (-W, 0.166), (W, 0.166), (W, 0.185), (W + 0.004, 0.189), (W, 0.198), (-W, 0.198), (-W, 0.185)], silver.name, 64)
    torus((0, s * W, 0), (0, 1, 0), 0.18, 0.006, paint.name)
    count = 9
    for j in range(count):
        t = tau * j / count + 0.027

        def spoke(u, v):
            r = 0.037 + 0.126 * u
            t1 = t + 0.033 * sin(u * pi)
            w = (0.0083 + 0.0114 * (1 - u) ** 4 + 0.0052 * u ** 7) * sp(cos(tau * v), 0.5)
            offset = W - 0.057 + 0.032 * sin(pi * u * 0.65) + 0.007 * u + (0.0145 + 0.005 * (1 - u)) * sp(sin(tau * v), 0.6)
            return (r * cos(t1) - w * sin(t1), s * offset, r * sin(t1) + w * cos(t1))
        grid(10, 12, spoke, silver.name, True, caps=True)
    disk((0, s * 0.13, 0), (0, 1, 0), 0.048, 0.071, paint.name)
    disk((0, s * 0.17, 0), (0, 1, 0), 0.022, 0.012, silver.name)
    make_mesh('Wheel')
    print('CAST_OK', len(verts), len(faces))

def upright(s):
    start()
    tube((0, 0, 0), (0, -s * 0.164, 0), 0.0235, silver.name, 0.0245, 32)
    for y in [-0.032, 0.032]:

        def jaw(u, v):
            t = pi + 0.89 * (u - 0.52)
            a = tau * v
            r = 0.119 + (0.024 - 0.004 * cos(tau * u)) * sp(cos(a), 0.52)
            return (r * cos(t), s * (y + 0.0121 * sp(sin(a), 0.54)), r * sin(t))
        grid(20, 16, jaw, frame.name, True, caps=True)
    disk((0, 0, 0), (0, 1, 0), 0.126, 0.016, frame.name, 48)
    pipe([(-0.114, -s * 0.036, 0), (-0.1, -s * 0.083, 0.036), (-0.048, -s * 0.14, 0.063), (0, -s * 0.164, 0)], 0.005, silver.name)
    make_mesh('Upright')

def sculpt(profile):
    shape = profile[car]
    start()
    loft(shape['body'],paint.name)
    loft(shape['roof'],canopy.name,p=.86)
    foil(profile['foil'],paint.name)
    for y in (-.37,.37):
        tube((-1.5,y,.62),(-1.63,y,.99),.037,frame.name,flat=.62)
        tube((-1.95,y,.47),(-1.9,y,.47),.088,lamp.name,flat=.44)
    make_mesh('Loft')
    box(0,0,.16,3.57,1.23,.09,frame)
    box(1.73,0,.18,.34,1.45,.05,silver)
    print('LOFT_OK',car,len(verts),len(faces),len(uvs))


config = target.parent/'studio.json'
studio = json.loads(config.read_text()) if config.is_file() else None

for car, rgb in [('A',(0.012,0.43,0.36)), ('B',(0.86,0.16,0.018))]:
    bpy.ops.wm.read_factory_settings(use_empty=True)
    group = []
    paint = color('Paint',rgb,0.25,0.32)
    rubber = color('Rubber',(0.026,0.028,0.032),0.84,0)
    frame = color('Frame',(0.065,0.078,0.097),0.52,0.35)
    silver = color('Alloy',(0.55,0.59,0.64),0.22,0.72)
    canopy = color('Canopy',(0.022,0.066,0.108),0.15,0.48)
    lamp = color('Lamp',(0.96,0.033,0.014),0.3,0.06)
    if studio is not None:
        sculpt(studio)
    else:
        height = 0.85 if car == 'A' else 0.78
        sweep([(-1.91,0,0.48,0.42,0.15),(-1.53,0,0.49,0.55,0.27),
               (-0.6,0,0.53,0.68,0.35),(0.45,0,0.49,0.65,0.32),
               (1.3,0,0.37,0.45,0.2),(1.93,0,0.34,0.22,0.12),
               (2.02,0,0.34,0.07,0.055)],paint)
        sweep([(-1.15,0,0.67,0.28,0.16),(-0.58,0,height,0.44,0.34),
               (-0.1,0,height,0.45,0.39),(0.46,0,0.71,0.38,0.24),
               (0.91,0,0.57,0.22,0.09)],canopy)
        box(0,0,0.16,3.56,1.18,0.085,frame)
        box(1.68,0,0.175,0.4,1.38,0.055,silver)
        for sign in (-1,1):
            box(-1.915,sign*0.245,0.5,0.04,0.27,0.081,lamp)
            box(-1.52,sign*0.39,0.81,0.082,0.049,0.48,frame)
            box(-1.57,sign*0.735,1.06,0.39,0.048,0.21,paint)
            sweep([(-0.86,sign*0.55,0.35,0.13,0.11),(-0.4,sign*0.61,0.38,0.18,0.19),
                   (0.67,sign*0.57,0.35,0.12,0.12)],paint)
        box(-1.56,0,1.085,0.32,1.46,0.073,paint)
        box(-1.712,0,1.11,0.04,1.46,0.055,silver)
    export('Body')
    for corner in ['FL','FR','RL','RR']:
        sign = 1 if corner[1]=='L' else -1
        centre = (1.28 if corner[0]=='F' else -1.28,sign*0.97,0.35)
        if studio is not None:
            cast_wheel(sign)
        else:
            profile = [(-0.158,0.294),(-0.14,0.333),(-0.112,0.35),(0.112,0.35),(0.14,0.333),(0.158,0.294)]
            sweep([(y,0,0,r,r) for y,r in profile],rubber,'y',64)
            for offset, radius, material in [(0.162,0.218,silver),(0.168,0.179,frame),(0.174,0.072,paint)]:
                sweep([(y,0,0,radius,radius) for y in sorted((sign*(offset-0.01),sign*offset))],material,'y',48)
            for i in range(6):
                a = tau*i/6
                box(0.135*cos(a),sign*0.17,0.135*sin(a),0.044,0.012,0.044,silver)
        export('Wheel_'+corner,centre)
        if studio is not None:
            upright(sign)
        else:
            box(0,-sign*0.19,0,0.115,0.06,0.29,frame)
        export('Hub_'+corner,centre)
    sweep([(0,0,0,0.017,0.017),(1,0,0,0.017,0.017)],silver,segments=12)
    link = export('Link')
    link.hide_render = True
    link.hide_set(True)
    bpy.ops.wm.save_as_mainfile(filepath=str(target/(car+'.blend')),compress=True)
