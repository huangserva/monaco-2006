# SPDX-License-Identifier: GPL-3.0-or-later
"""Render RoadShot's generated meshes and integer shot keys with Cycles CPU (default) or EEVEE."""
import argparse
import json
from math import radians
from pathlib import Path
import sys

import bpy
from mathutils import Euler, Matrix, Vector

# After reflecting UE Y, forward is X, right is -Y, up is Z.
# Blender's camera looks along -Z with Y up. Columns are right, up, back.
CAMERA_BASIS = Matrix(((0, 0, -1), (-1, 0, 0), (0, 1, 0)))


def orientation(roll, pitch, yaw):
    # S R_UE S = Rz(-yaw) Ry(-pitch) Rx(roll), S = diag(1,-1,1).
    return Euler(tuple(map(radians, (roll, -pitch, -yaw))), 'XYZ').to_matrix()


def attach(name, data):
    obj = bpy.data.objects.new(name, data)
    bpy.context.scene.collection.objects.link(obj)
    return obj


def vehicles(root, tracks):
    parts = {}
    for car in 'AB':
        names = sorted(n for n in tracks if n.startswith(car + '_'))
        source = {n: car + '_Link' if '_Arm_' in n else n for n in names}
        # Load only local-space meshes. The editing layouts and hidden link
        # templates in cars.py must never affect the shot.
        with bpy.data.libraries.load(str(root/'models'/(car+'.blend'))) as (library, dest):
            dest.meshes = sorted(set(source.values()))
            if len(names) != 33 or set(dest.meshes) - set(library.meshes):
                raise ValueError('incomplete model for ' + car)
        meshes = {m.name: m for m in dest.meshes}
        for name, key in source.items():
            mesh = meshes[key]
            if any(not m.name.startswith(car + '_') for m in mesh.materials):
                raise ValueError('mixed materials on ' + key)
            parts[name] = attach(name, mesh)
        paint = meshes[car+'_Body'].materials[car+'_Paint']
        # Check the connected shader, not only the viewport colour.
        output = next(n for n in paint.node_tree.nodes
                      if n.type == 'OUTPUT_MATERIAL' and n.is_active_output)
        shader = output.inputs['Surface'].links[0].from_node
        actual = tuple(shader.inputs['Base Color'].default_value)
        if shader.type != 'BSDF_PRINCIPLED' or actual != tuple(paint.diffuse_color):
            raise ValueError('unexpected shader on ' + paint.name)
        print('PAINT_OK', paint.name, actual)
    return parts


def surface_material(name, rgb):
    # Match the old Cycles non-node Lambert surface explicitly. In 5.x
    # diffuse_color alone only updates the viewport swatch.
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*rgb, 1)
    if mat.node_tree is None:
        mat.use_nodes = True
    tree = mat.node_tree
    tree.nodes.clear()
    shader = tree.nodes.new('ShaderNodeBsdfDiffuse')
    shader.inputs['Color'].default_value = mat.diffuse_color
    shader.inputs['Roughness'].default_value = 0
    output = tree.nodes.new('ShaderNodeOutputMaterial')
    tree.links.new(shader.outputs['BSDF'], output.inputs['Surface'])
    return mat


def road(folder):
    # Only circuit.py / production.py's triangular OBJ subset. The coordinates
    # are already in Blender metres. Read diffuse colours as linear RGB.
    materials = {}
    for line in (folder/'Road.mtl').read_text().splitlines():
        tag, *args = line.split()
        if tag == 'newmtl':
            name, = args
        elif tag == 'Kd':
            materials[name] = surface_material(name, tuple(map(float, args)))
    slots = list(materials)
    vertices, faces, indices = [], [], []
    for line in (folder/'Road.obj').read_text().splitlines():
        tag, *args = line.split()
        if tag == 'v':
            vertices.append(tuple(map(float, args)))
        elif tag == 'usemtl':
            slot = slots.index(args[0])
        elif tag == 'f':
            ids = tuple(int(v.split('/')[0])-1 for v in args)
            if len(ids) != 3 or min(ids) < 0 or max(ids) >= len(vertices):
                raise ValueError('expected RoadShot triangles')
            faces.append(ids)
            indices.append(slot)
        elif tag not in ('mtllib', 'vt'):
            raise ValueError('unexpected OBJ record ' + tag)
    mesh = bpy.data.meshes.new('Road')
    mesh.from_pydata(vertices, [], faces)
    for mat in materials.values():
        mesh.materials.append(mat)
    mesh.polygons.foreach_set('material_index', indices)
    mesh.update()
    attach('Road', mesh)
    xs, ys, zs = zip(*vertices)
    side = max(max(xs)-min(xs), max(ys)-min(ys)) + 4000
    center = ((min(xs)+max(xs))/2, (min(ys)+max(ys))/2, min(zs)-.5)
    bpy.ops.mesh.primitive_plane_add(size=side, location=center)
    ground = bpy.context.object
    ground.name = 'DistantGround'
    ground.data.materials.append(materials['Turf'])
    ground.visible_shadow = False
    print('GROUND_OK', len(vertices), len(faces), 'center_m', center, 'side_m', side)


def light(scene, path):
    cfg = json.loads(path.read_text())['lighting'] if path.is_file() else dict(
        azimuth=214, elevation=36, warm=False, ev=-.45)
    scene.view_settings.exposure = cfg['ev']
    scene.view_settings.look = 'AgX - Medium High Contrast'
    sun = bpy.data.lights.new('Sun', 'SUN')
    sun.energy = 6
    sun.angle = radians(1.08)
    sun.color = (1, .717, .46) if cfg['warm'] else (1, .97, .936)
    rays = orientation(0, -cfg['elevation'], cfg['azimuth']-270).col[0]
    attach('Sun', sun).rotation_euler = rays.to_track_quat('-Z', 'Y').to_euler()
    world = bpy.data.worlds.new('Sky')
    scene.world = world
    if world.node_tree is None:
        world.use_nodes = True
    world.cycles.sampling_method = 'MANUAL'
    world.cycles.sample_map_resolution = 128
    nodes, links = world.node_tree.nodes, world.node_tree.links
    sky = nodes.new('ShaderNodeTexSky')
    # Prefer the single-scattering sky to preserve the 4.x lighting.
    available = sky.bl_rna.properties['sky_type'].enum_items.keys()
    for model in ('NISHITA', 'SINGLE_SCATTERING', 'MULTIPLE_SCATTERING'):
        if model in available:
            sky.sky_type = model
            break
    else:
        raise RuntimeError(f'No compatible sky model in {available}')
    print('SKY_OK', sky.sky_type)
    sky.sun_disc = False
    sky.sun_elevation = radians(cfg['elevation'])
    sky.sun_rotation = radians(360-cfg['azimuth'])
    background = nodes['Background']
    links.new(sky.outputs[0], background.inputs['Color'])
    background.inputs['Strength'].default_value = .22


def update(scene, parts, tracks, frame):
    scene.frame_set(frame)
    index = frame-998
    for name, obj in parts.items():
        x, y, z, r, p, h, sx, sy, sz = tracks[name][index]
        basis = orientation(r, p, h)
        if obj == scene.camera:
            basis = basis @ CAMERA_BASIS
        obj.matrix_world = Matrix.LocRotScale(Vector((x/100, -y/100, z/100)),
                                              basis, Vector((sx, sy, sz)))
    focus, lens = tracks['Optics'][index]
    camera = scene.camera.data
    camera.lens = lens
    camera.dof.focus_distance = focus/100
    bpy.context.view_layer.update()
    return dict(frame=frame, lens_mm=camera.lens, focus_m=camera.dof.focus_distance,
                world={n: [list(row) for row in o.matrix_world] for n, o in parts.items()})


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('root', type=Path)
    parser.add_argument('--frames', required=True)
    parser.add_argument('--width', type=int, required=True)
    parser.add_argument('--samples', type=int, required=True)
    parser.add_argument('--engine', choices=('cycles', 'eevee'), default='cycles',
                        help='Cycles CPU (default) or EEVEE on the active graphics backend')
    args = parser.parse_args(sys.argv[sys.argv.index('--')+1:])
    root = args.root.resolve()
    first, last = map(int, args.frames.split(':') if ':' in args.frames else [args.frames]*2)
    if not 998 <= first <= last <= 1101:
        parser.error('expected one key or inclusive range in 998..1101')
    if not 64 <= args.width <= 7680 or args.width % 32 or not 1 <= args.samples <= 4096:
        parser.error('width must be 64..7680 in steps of 32, samples 1..4096')
    tracks = json.loads((root/'road'/'shot04.json').read_text())
    frames = root/'frames'
    frames.mkdir()
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    if args.engine == 'cycles':
        scene.render.engine = 'CYCLES'
        scene.cycles.device = 'CPU'
        scene.cycles.samples = args.samples
        scene.cycles.use_denoising = True
        scene.cycles.denoiser = 'OPENIMAGEDENOISE'
        scene.cycles.denoising_use_gpu = False
        scene.cycles.max_bounces = 4
    else:
        # Engine enums are dynamic. Prefer the 4.x name where registered.
        for engine in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE'):
            try:
                scene.render.engine = engine
            except (TypeError, ValueError):
                continue
            if scene.render.engine == engine:
                break
        else:
            raise RuntimeError('No EEVEE renderer in Blender ' + bpy.app.version_string)
        scene.eevee.taa_render_samples = args.samples
        print('EEVEE_OK', scene.render.engine, scene.eevee.taa_render_samples, flush=True)
    render = scene.render
    render.use_persistent_data = True
    render.fps = 24
    render.resolution_x, render.resolution_y = args.width, args.width*9//16
    render.resolution_percentage = 100
    render.image_settings.file_format = 'PNG'
    render.image_settings.color_mode = 'RGB'
    render.image_settings.color_depth = '8'
    render.use_overwrite = False
    road(root/'road')
    light(scene, root/'studio.json')
    parts = vehicles(root, tracks)
    cam = bpy.data.cameras.new('Pilot')
    cam.sensor_fit = 'HORIZONTAL'
    cam.sensor_width, cam.sensor_height = 36, 20.25
    cam.clip_start, cam.clip_end = .05, 10000
    cam.dof.use_dof = True
    cam.dof.aperture_fstop = 11
    parts['Pilot'] = scene.camera = attach('Pilot', cam)
    print('CAMERA_OK', cam.sensor_fit, cam.sensor_width, cam.sensor_height, cam.dof.aperture_fstop)
    with (root/'poses.jsonl').open('x') as poses:
        for frame in range(first, last+1):
            record = update(scene, parts, tracks, frame)
            target = frames/f'S04Test.{frame:04d}.png'
            if target.exists():
                raise FileExistsError(target)
            render.filepath = str(target)
            result = bpy.ops.render.render(write_still=True)
            if 'FINISHED' not in result or not target.stat().st_size:
                raise RuntimeError('render failed for ' + target.name)
            print(json.dumps(record, allow_nan=False), file=poses, flush=True)
            print('BLENDER_FRAME_OK', frame, record['lens_mm'], record['focus_m'], flush=True)
    device = scene.cycles.device if args.engine == 'cycles' else scene.render.engine
    print('BLENDER_RENDER_DONE', last-first+1, 'frames', device, flush=True)


if __name__ == '__main__':
    main()
