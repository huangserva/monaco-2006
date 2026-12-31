# SPDX-License-Identifier: MIT
"""Build exactly one test job in the staging project. No render starts here."""
import json
import os
from pathlib import Path
import unreal as ue

work = Path(os.environ['LOOP_RUN']).resolve()
tracks = json.loads((work/'road'/'shot04.json').read_text())
folder = '/Game/LoopLab'
level = folder+'/S04'
world = ue.get_editor_subsystem(ue.UnrealEditorSubsystem).get_editor_world()
if world.get_path_name().split('.')[0]!=level:
    raise RuntimeError('open S04')
def verify_map():
    visible = ue.get_editor_subsystem(ue.EditorActorSubsystem).get_all_level_actors()
    def find(label):
        obj, = [a for a in visible if a.get_actor_label()==label]
        return obj
    surface = find('Loop')
    mesh = surface.static_mesh_component.static_mesh
    if mesh.get_path_name()!=folder+'/Surface/Road.Road' or tuple(
            round(getattr(surface.get_actor_scale3d(),axis),4) for axis in 'xyz')!=(100,100,100):
        raise ValueError('wrong road or scale on reopen')
    sections = mesh.get_num_sections(0)
    if not 1<=sections<=64:
        raise ValueError('unexpected road section count')
    ground = find('DistantGround')
    component = ground.static_mesh_component
    if (component.static_mesh.get_path_name()!='/Engine/BasicShapes/Plane.Plane' or
            component.get_material(0).get_path_name()!=folder+'/Surface/DistantTurf.DistantTurf'):
        raise ValueError('wrong distant ground mesh or material')
    centre, extent = surface.get_actor_bounds(False)
    p, e = ground.get_actor_bounds(False)
    clearance = centre.z-extent.z-p.z
    if (abs(clearance-50)>.1 or e.x-abs(p.x-centre.x)<extent.x+199999 or
            e.y-abs(p.y-centre.y)<extent.y+199999):
        raise ValueError('wrong distant ground height or coverage')
    print('GROUND_REOPEN_OK count=1 clearance_cm',clearance,'material DistantTurf',flush=True)
    for tag in ('Air','LowSun','Ambient','Exposure','Pilot'):
        find(tag)
    pieces = 0
    for name,rows in tracks.items():
        if name in ('Pilot','Optics'):
            continue
        actor = find(name)
        expected = name[0]+'_Link' if '_Arm_' in name else name
        if actor.static_mesh_component.static_mesh.get_name()!=expected:
            raise ValueError('wrong mesh for '+name)
        pos = actor.get_actor_location()
        if any(abs(getattr(pos,axis)-value)>.02 for axis,value in zip('xyz',rows[10][:3])):
            raise ValueError('reopen location mismatch: '+name)
        pieces += 1
    if pieces!=66 or len(tracks)!=68:
        raise ValueError('expected two full vehicles')
    print('REOPEN_OK',mesh.get_path_name(),'scale=100 sections',sections,'slots',len(mesh.static_materials),
          'parts',pieces,'A_Body B_Body sun sky exposure camera',flush=True)


verify_map()

library = ue.EditorAssetLibrary
tools = ue.AssetToolsHelpers.get_asset_tools()
all_actors = ue.get_editor_subsystem(ue.EditorActorSubsystem).get_all_level_actors()
targets = {}
for obj in all_actors:
    name = obj.get_actor_label()
    if name in tracks:
        if name in targets or obj.root_component.get_editor_property('mobility')!=ue.ComponentMobility.MOVABLE:
            raise ValueError('duplicate label or static actor '+name)
        targets[name] = obj
if set(targets) != set(tracks)-{'Optics'} or len(targets)!=67:
    raise ValueError('expected camera and 66 vehicle components')
if any(library.does_asset_exist(folder+'/'+n) for n in ['Drive','Frame']):
    raise FileExistsError('sequence or queue already exists')


def write(track,rows):
    section = track.add_section()
    section.set_range(990,1108)
    channels = section.get_all_channels()
    if len(channels)!=len(rows[0]):
        raise ValueError('wrong channel count')
    for offset,values in enumerate(rows):
        for channel,value in zip(channels,values):
            channel.add_key(ue.FrameNumber(998+offset),float(value),
                            interpolation=ue.MovieSceneKeyInterpolation.LINEAR)


seq = tools.create_asset('Drive',folder,ue.LevelSequence,ue.LevelSequenceFactoryNew())
seq.set_display_rate(ue.FrameRate(24,1))
seq.set_playback_start(990)
seq.set_playback_end(1108)
bindings = {}
for label,obj in targets.items():
    binding = seq.add_possessable(obj)
    bindings[label] = binding
    write(binding.add_track(ue.MovieScene3DTransformTrack), tracks[label])
camera = seq.add_possessable(targets['Pilot'].get_cine_camera_component())
camera.set_parent(bindings['Pilot'])
for idx,prop in enumerate(['FocusSettings.ManualFocusDistance','CurrentFocalLength']):
    track = camera.add_track(ue.MovieSceneFloatTrack)
    track.set_property_name_and_path(prop.split('.')[-1],prop)
    write(track,[[pair[idx]] for pair in tracks['Optics']])
cut = seq.add_track(ue.MovieSceneCameraCutTrack).add_section()
cut.set_range(990,1108)
ref = ue.MovieSceneObjectBindingID()
ref.set_editor_property('guid',bindings['Pilot'].get_id())
cut.set_camera_binding_id(ref)
if not library.save_loaded_asset(seq,False):
    raise RuntimeError('cannot save sequence')
queue = tools.create_asset('Frame',folder,ue.MoviePipelineQueue,None)
job = queue.allocate_new_job(ue.MoviePipelineExecutorJob)
job.job_name = 'S04Test'
job.map = ue.SoftObjectPath(level)
job.sequence = ue.SoftObjectPath(folder+'/Drive')
setting = job.get_configuration().find_or_add_setting_by_class
setting(ue.MoviePipelineDeferredPassBase)
setting(ue.MoviePipelineImageSequenceOutput_PNG)
aa = setting(ue.MoviePipelineAntiAliasingSetting)
aa.override_anti_aliasing = True
aa.spatial_sample_count = 1
aa.temporal_sample_count = 8
aa.use_camera_cut_for_warm_up = True
aa.engine_warm_up_count = 32
aa.render_warm_up_count = 8
output = setting(ue.MoviePipelineOutputSetting)
output.output_resolution = ue.IntPoint(960,540)
output.output_directory = ue.DirectoryPath(str(work/'frames'))
output.file_name_format = 'S04Test.{frame_number}'
output.use_custom_frame_rate = True
output.output_frame_rate = ue.FrameRate(24,1)
output.use_custom_playback_range = True
output.custom_start_frame = 1008
output.custom_end_frame = 1009
if not library.save_loaded_asset(queue,False):
    raise RuntimeError('cannot save queue')
print('LOOP_QUEUE_OK',len(seq.get_bindings()),'bindings',len(queue.get_jobs()),'job',flush=True)
