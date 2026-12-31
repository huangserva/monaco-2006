# SPDX-License-Identifier: MIT
"""UE 5.9. Import local models, check two import orders, and save a new map."""
import json
import os
from pathlib import Path
import unreal as ue

data = Path(os.environ['LOOP_RUN']).resolve()
root = '/Game/LoopLab'
assets = ue.EditorAssetLibrary
tools = ue.AssetToolsHelpers.get_asset_tools()
actors = ue.get_editor_subsystem(ue.EditorActorSubsystem)
levels = ue.get_editor_subsystem(ue.LevelEditorSubsystem)
keys = json.loads((data/'road'/'shot04.json').read_text(encoding='utf8'))


def light(camera, cfg):
    late = cfg['warm']
    sun = spawn(ue.DirectionalLight, [0, 0, 15000], [0, -cfg['elevation'], cfg['azimuth'] - 270], 'LowSun')
    sc = sun.get_component_by_class(ue.DirectionalLightComponent)
    sc.set_mobility(ue.ComponentMobility.MOVABLE)
    sc.set_intensity(8.43 if late else 10.65)
    sc.set_editor_property('atmosphere_sun_light', True)
    sc.set_editor_property('light_source_angle', 1.08)
    sc.set_light_color(ue.LinearColor(1.0, 0.717, 0.46, 1) if late else ue.LinearColor(1.0, 0.97, 0.936, 1))
    post = camera.get_editor_property('post_process_settings')
    for key, value in dict(auto_exposure_method=ue.AutoExposureMethod.AEM_MANUAL, auto_exposure_apply_physical_camera_exposure=False, auto_exposure_bias=cfg['ev'], motion_blur_amount=cfg.get('shutter', 0.218), motion_blur_max=22.0, scene_fringe_intensity=0.0, bloom_intensity=0.05, vignette_intensity=0.153, lumen_skylight_leaking=0.209, lumen_full_skylight_leaking_distance=10.0, color_saturation_shadows=ue.Vector4(1.0, 1.0, 1.0, 0.82), color_contrast=ue.Vector4(1, 1, 1, 0.976)).items():
        post.set_editor_property('override_' + key, True)
        post.set_editor_property(key, value)
    camera.set_editor_property('post_process_settings', post)
    print('LOOP_LIGHT_OK', cfg['azimuth'], cfg['elevation'], cfg['ev'])

def need(condition, msg):
    if not condition:
        raise RuntimeError(msg)


def ingest(path, group, replace=False):
    task = ue.AssetImportTask()
    task.filename = str(path)
    task.destination_path = root+'/'+group
    task.automated = True
    task.replace_existing = replace
    task.save = True
    tools.import_asset_tasks([task])
    mesh = ue.load_asset(task.destination_path+'/'+path.stem)
    need(isinstance(mesh,ue.StaticMesh), 'missing mesh '+path.name)
    if not task.imported_object_paths:
        raise RuntimeError('no imported assets for '+path.name)
    return mesh


def validate(folder, pass_name):
    report = {}
    for car in 'AB':
        body = ue.load_asset(root+'/'+folder+'/'+car+'_Body')
        mats = [slot.material_interface for slot in body.static_materials]
        paint, = [m for m in mats if m and m.get_name()==car+'_Paint']
        col = ue.MaterialEditingLibrary.get_material_instance_vector_parameter_value(paint,'DiffuseColor')
        rgb = [float(col.r),float(col.g),float(col.b)]
        print('PAINT',folder,pass_name,car,paint.get_path_name(),rgb,flush=True)
        need((rgb[1]>rgb[0]*2 and rgb[2]>rgb[0]*2) if car=='A' else
             (rgb[0]>rgb[1]*2 and rgb[0]>rgb[2]*2), 'unexpected paint '+car)
        report[car] = {'material':paint.get_path_name(),'rgb':rgb}
    return report


def import_cars():
    model = data/'models'
    evidence = {}
    for order,folder in [('AB','Geo'),('BA','Reverse')]:
        for repeat in (False,True):
            for car in order:
                ingest(model/(car+'_Body.fbx'),folder,repeat)
            label = order+('_repeat' if repeat else '_first')
            evidence[label] = validate(folder,label)
    for car in 'AB':
        values = [test[car]['rgb'] for test in evidence.values()]
        need(all(v==values[0] for v in values),'order changed base colour')
    for file in sorted(model.glob('*.fbx')):
        if not file.stem.endswith('_Body'):
            ingest(file,'Geo')
    evidence['assembled'] = validate('Geo','full')
    (data/'paint.json').write_text(json.dumps(evidence,indent=2))
    return ingest(data/'road'/'Road.obj','Surface')


def spawn(kind, point, angles, label):
    roll,pitch,yaw = angles
    actor = actors.spawn_actor_from_class(kind,ue.Vector(*point),ue.Rotator(yaw=yaw,roll=roll,pitch=pitch))
    actor.set_actor_label(label)
    actor.root_component.set_mobility(ue.ComponentMobility.MOVABLE)
    return actor


def distant_ground(road):
    # World bounds include banking and the outer turf. UE units are centimetres.
    centre, extent = road.get_actor_bounds(False)
    point = [centre.x, centre.y, centre.z-extent.z-50]
    size = 4000 + 2*max(extent.x,extent.y)/100
    plane = ue.load_asset('/Engine/BasicShapes/Plane')
    need(isinstance(plane,ue.StaticMesh),'missing built-in Plane')
    path = root+'/Surface/DistantTurf'
    if assets.does_asset_exist(path):
        mat = ue.load_asset(path)
    else:
        mat = tools.create_asset('DistantTurf',root+'/Surface',ue.Material,ue.MaterialFactoryNew())
        edit = ue.MaterialEditingLibrary
        colour = edit.create_material_expression(mat,ue.MaterialExpressionConstant3Vector,-340,-120)
        colour.set_editor_property('constant',ue.LinearColor(.125,.225,.165,1))
        rough = edit.create_material_expression(mat,ue.MaterialExpressionConstant,-340,100)
        rough.set_editor_property('r',.94)
        need(edit.connect_material_property(colour,'',ue.MaterialProperty.MP_BASE_COLOR),'ground colour')
        need(edit.connect_material_property(rough,'',ue.MaterialProperty.MP_ROUGHNESS),'ground roughness')
        # NullRHI can save the graph. The rendering process compiles it on load.
        need(assets.save_loaded_asset(mat,False),'save ground material')
    existing = [a for a in actors.get_all_level_actors() if a.get_actor_label()=='DistantGround']
    need(len(existing)<=1,'duplicate distant ground')
    ground = existing[0] if existing else spawn(ue.StaticMeshActor,point,[0,0,0],'DistantGround')
    ground.set_actor_enable_collision(False)
    ground.set_actor_location(ue.Vector(*point),False,True)
    ground.set_actor_scale3d(ue.Vector(size,size,1))
    component = ground.static_mesh_component
    component.set_static_mesh(plane)
    component.set_material(0,mat)
    component.set_cast_shadow(False)
    print('GROUND_OK','side_m',size,'z_cm',point[2],'reused',bool(existing),flush=True)


def stage():
    need(len(keys)==68 and all(len(x)==104 for x in keys.values()),'expected 68 tracks of 104 keys')
    need(not assets.does_directory_exist(root),'start with an unused project')
    surface = import_cars()
    need(levels.new_level(root+'/S04'),'cannot create map')
    road = spawn(ue.StaticMeshActor,[0,0,0],[0,0,0],'Loop')
    road.static_mesh_component.set_static_mesh(surface)
    road.set_actor_scale3d(ue.Vector(100,100,100))
    distant_ground(road)
    for label,track in keys.items():
        if label=='Optics':
            continue
        row = track[10]
        kind = ue.CineCameraActor if label=='Pilot' else ue.StaticMeshActor
        obj = spawn(kind,row[:3],row[3:6],label)
        if label=='Pilot':
            camera = obj.get_cine_camera_component()
            film = camera.filmback
            film.sensor_width = 36
            film.sensor_height = 20.25
            camera.filmback = film
            focus = camera.focus_settings
            focus.focus_method = ue.CameraFocusMethod.MANUAL
            focus.smooth_focus_changes = False
            focus.manual_focus_distance = keys['Optics'][10][0]
            camera.focus_settings = focus
            camera.current_focal_length = keys['Optics'][10][1]
            camera.current_aperture = 11
        else:
            part = label[0]+'_Link' if '_Arm_' in label else label
            mesh = ue.load_asset(root+'/Geo/'+part)
            need(isinstance(mesh,ue.StaticMesh),part)
            obj.static_mesh_component.set_static_mesh(mesh)
            obj.set_actor_scale3d(ue.Vector(*row[6:9]))
    profile = data/'studio.json'
    if profile.exists():
        light(camera,json.loads(profile.read_text())['lighting'])
    else:
        sun = spawn(ue.DirectionalLight,[0,0,2500],[0,-36,-56],'LowSun')
        sun.light_component.set_intensity(7.2)
        sun.light_component.set_editor_property('atmosphere_sun_light',True)
    spawn(ue.SkyAtmosphere,[0,0,0],[0,0,0],'Air')
    ambient = spawn(ue.SkyLight,[0,0,600],[0,0,0],'Ambient')
    ambient.light_component.set_editor_property('real_time_capture',True)
    ambient.light_component.set_intensity(0.85)
    pp = spawn(ue.PostProcessVolume,[0,0,0],[0,0,0],'Exposure')
    pp.unbound = True
    settings = pp.settings
    settings.override_auto_exposure_method = True
    settings.auto_exposure_method = ue.AutoExposureMethod.AEM_MANUAL
    settings.override_auto_exposure_apply_physical_camera_exposure = True
    settings.auto_exposure_apply_physical_camera_exposure = False
    settings.override_auto_exposure_bias = True
    settings.auto_exposure_bias = -0.45
    pp.settings = settings
    need(levels.save_current_level(),'save failed')
    print('LOOP_STAGE_OK',len(keys),'tracks',flush=True)


stage()
