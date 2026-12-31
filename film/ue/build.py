# SPDX-License-Identifier: MIT
import unreal as u,os,json,math
from pathlib import Path
D=Path(os.environ['D']);S=Path(os.environ['S']);g=D/'geo'
assert Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).resolve()==D/'project'
E=u.EditorAssetLibrary;A=u.AssetToolsHelpers.get_asset_tools();L=u.get_editor_subsystem(u.LevelEditorSubsystem);B=u.get_editor_subsystem(u.EditorActorSubsystem)
G='/Game/MC';F='/Game/Cars/Film'
def load(path):
 o=u.load_asset(path);assert o,path
 return o
def log(*args):print('MCTEST',*args,flush=True)
V=u.Vector;R=u.Rotator
def rot(v):return R(roll=v[0],pitch=v[1],yaw=v[2])
def spawn(cls,p=V(),r=rot([0,0,0])):return B.spawn_actor_from_class(cls,p,r)
exec((S/'wind.py').read_text())
def hills():
 key=G+'/Mat/M_PineraieFinal'
 if E.does_asset_exist(key):return load(key)
 m=A.create_asset('M_PineraieFinal',G+'/Mat',u.Material,u.MaterialFactoryNew())
 m.set_editor_property('two_sided',True);m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_UNLIT)
 p=mel.create_material_expression(m,u.MaterialExpressionWorldPosition,-710,100)
 q=mel.create_material_expression(m,u.MaterialExpressionCustom,-310,100)
 q.set_editor_property('output_type',u.CustomMaterialOutputType.CMOT_FLOAT3)
 q.set_editor_property('code','float3 p=(float3)WS*.00081;float2 q=float2(p.x+.341*p.z,p.y-.624*p.z);float a=.52;float r=0;\n[unroll]for(int k=0;k<5;k++){float2 v=frac(q);v=v*v*(3.-2.*v);int2 t=(int2)floor(q);uint4 h=uint4(t.x,t.x+1,t.x,t.x+1)*1597334677u ^ uint4(t.y,t.y,t.y+1,t.y+1)*3812015801u;h=(h^(h>>16))*0x7feb352du;h=(h^(h>>15))*0x846ca68bu;h=h^(h>>16);float4 w=float4(h)*(1./4294967296.);r+=a*lerp(lerp(w.x,w.y,v.x),lerp(w.z,w.w,v.x),v.y);q=float2(.62*q.x+.785*q.y,-.785*q.x+.62*q.y)*2.06+14.4;a*=.531;}\nreturn lerp(float3(.068,.095,.071),float3(.166,.188,.142),smoothstep(.15,.875,r));')
 w=u.CustomInput();w.set_editor_property('input_name','WS');q.set_editor_property('inputs',[w])
 assert mel.connect_material_expressions(p,'',q,'WS')
 assert mel.connect_material_property(q,'',u.MaterialProperty.MP_EMISSIVE_COLOR)
 E.save_loaded_asset(m,False)
 return m
def geo(path,name,pos=(0,0,0),angles=(0,0,0),scale=1,label=None):
 if path==F and name.endswith('_Body'):
  name=('Grip2_' if str(label).startswith('Grip') else 'Oval_' if cfg['id']==9 and name.startswith('F05') else 'Shell2_')+name
 sm=load(path+'/Geo/'+name)
 o=spawn(u.StaticMeshActor,V(*pos),rot(angles));o.set_actor_label(label or name)
 mc=o.static_mesh_component;mc.set_mobility(u.ComponentMobility.MOVABLE);mc.set_static_mesh(sm)
 if scale!=1:o.set_actor_scale3d(V(scale,1,1))
 if path==G:
  for i,ms in enumerate(sm.get_editor_property('static_materials')):
   k=str(ms.material_slot_name).removeprefix('MC_');k='Suite' if name in ('FairF','Epingle','Loews') and k=='cement' else k;k=dict(marina='merD',asphalt='PaveD',grit='PaveD',Tarmac='TarmacD',zinc='Inox',red='CurbRed').get(k,k);mc.set_material(i,load(G+'/Mat/M_'+k))
 if name=='MountainB2':
  for i in range(mc.get_num_materials()):mc.set_material(i,hills())
 if name in ['Icons','Promenade','Garden']:
  for i in range(mc.get_num_materials()):
   if mc.get_material(i).get_name() in ['M_leaf','M_palm','M_pine']:mc.set_material(i,load(F+'/Mat/M_Hide'))
 if name.find('Wheel_')>=0:
  for i in range(mc.get_num_materials()):
   mat=mc.get_material(i).get_name()
   if mat=='M_Tread':mc.set_material(i,load(G+'/Mat/M_rubberDry'))
   if mat in ('M_Rubber','M_Flank'):mc.set_material(i,load(G+'/Mat/'+mat))
 if path==G:
  envActors[name]=o;env2(name,mc)
 return o
shots=json.load(open(S.parent/'shots/edit.json'))
for title in os.environ['TAKES'].split():
 tag=title[2];envActors={};cfg=shots[title];mp=G+'/'+title
 if E.does_asset_exist(G+'/Q_'+title+'Q'):continue
 assert not E.does_asset_exist(mp)
 assert L.new_level(mp)
 world=u.get_editor_subsystem(u.UnrealEditorSubsystem).get_editor_world()
 for name in cfg['meshes']:geo(G,name)
 for n,x,y,z,r,k in cfg['trees']:
  obj=geo(G,'Plane'+str(n) if n else 'Shrub',(x*100,-y*100,z*100),(0,0,r))
  obj.set_actor_scale3d(V(k,k,k) if n else V(k,1,1))
 cars=[geo(F,k,b,r,s,l) for k,b,r,s,l in cfg['parts']]
 for j in [0,1]:
  name,b,r,_,_=cfg['parts'][33*j];cars.append(geo(F,name,b,r,1,'Grip'+str(j)))
 if cfg['id']==9:exec((S/'mirrorV.py').read_text())
 late=cfg.get('late');mov=cfg.get('motion')
 sun=spawn(u.DirectionalLight,V(0,0,15000),rot([0,-late[1],late[0]-270] if late else [0,-38.4064,-6.62493]))
 sc=sun.get_component_by_class(u.DirectionalLightComponent);sc.set_mobility(u.ComponentMobility.MOVABLE);sc.set_intensity(8.43 if late else 10.65);sc.set_editor_property('atmosphere_sun_light',True);sc.set_editor_property('light_source_angle',1.08)
 sc.set_light_color(u.LinearColor(1.,.717,.46,1) if late else u.LinearColor(1.,.97,.936,1))
 dome=spawn(u.StaticMeshActor);dc=dome.static_mesh_component;dc.set_static_mesh(load('/Engine/BasicShapes/Sphere'));dc.set_material(0,load(G+'/Mat/Sky'));dc.set_cast_shadow(False);dc.set_editor_property("visible_in_ray_tracing",False);dome.set_actor_scale3d(V(6000,6000,6000))
 skyLight=spawn(u.SkyLight,V(0,0,17000));sk=skyLight.get_component_by_class(u.SkyLightComponent);sk.set_mobility(u.ComponentMobility.MOVABLE);sk.set_editor_property('source_type',u.SkyLightSourceType.SLS_SPECIFIED_CUBEMAP);sk.set_editor_property('cubemap',load(G+'/Tex/T_Rivage'));sk.set_editor_property('lower_hemisphere_is_black',True);sk.set_editor_property('lower_hemisphere_color',u.LinearColor(.96,.878,.798,1));sk.set_light_color(u.LinearColor(1.,.95,.865,1.));sk.set_intensity(1.03 if tag=="T" else .785 if late else 1.10)
 fog=spawn(u.ExponentialHeightFog,V(0,0,80));fc=fog.get_component_by_class(u.ExponentialHeightFogComponent);fc.set_fog_density(.012 if tag=='T' else .005);fc.set_start_distance(8500);fc.set_editor_property('fog_inscattering_luminance',u.LinearColor(.45,.57,.73,1.));fc.set_editor_property('fog_max_opacity',.64)
 if tag=='T':
  for j in range(23):
   i=round((2096-j*5.5)*2)
   roadpts=json.load(open(S.parent/'odbl/lightroad.json'))
   x,y,z=roadpts["P"][i];dx,dy=roadpts["L"][i]
   bounce=spawn(u.PointLight,V((x+dx*1.7)*100,-(y+dy*1.7)*100,(z+2.97)*100)).get_component_by_class(u.PointLightComponent)
   bounce.set_mobility(u.ComponentMobility.MOVABLE);bounce.set_intensity(6.2 if j<7 else 10.5);bounce.set_attenuation_radius(954);bounce.set_light_color(u.LinearColor(1.,.933,.855,1.));bounce.set_cast_shadows(True);bounce.set_editor_property("source_radius",84.)
  for j in range(8):
   for side in [-1,1]:
    p=V((238.65+j*4.47+side*1.69)*100,-(308.24+j*2.27-side*3.32)*100,1113+j*5)
    lc=spawn(u.SpotLight,p,rot([0,-72.,63. if side<0 else -117.])).get_component_by_class(u.SpotLightComponent);lc.set_mobility(u.ComponentMobility.MOVABLE);lc.set_editor_property('outer_cone_angle',74.);lc.set_editor_property('inner_cone_angle',29.);lc.set_intensity(28 if side<0 else 19);lc.set_attenuation_radius(780);lc.set_light_color(u.LinearColor(1.,.628,.345,1) if (j+side)%3 else u.LinearColor(.88,.925,1.,1));lc.set_cast_shadows(True);lc.set_editor_property("source_radius",19.)
 if cfg['id'] in (8,9):
  for j in range(37):
   i=round(2*((1791.5 if cfg['id']==8 else 1915.)+4.5*j))
   x,y,z=roadpts["P"][i];dx,dy=roadpts["L"][i]
   lc=spawn(u.SpotLight,V((x+dx*1.91)*100,-(y+dy*1.91)*100,(z+4.29)*100),rot([0,-62.,math.degrees(math.atan2(dy,-dx))])).get_component_by_class(u.SpotLightComponent)
   lc.set_mobility(u.ComponentMobility.MOVABLE);lc.set_editor_property('outer_cone_angle',28. if cfg['id']==8 else 46.);lc.set_editor_property('inner_cone_angle',15.);lc.set_intensity(383 if cfg["id"]==8 else 35);lc.set_attenuation_radius(685);lc.set_light_color(u.LinearColor(1.,.744,.51,1) if j%2 else u.LinearColor(.816,.933,1.,1));lc.set_editor_property('source_radius',18.);lc.set_cast_shadows(True)
 if cfg['id'] in (8,9):
  for j in range(31):
   i=round(((1795 if cfg['id']==8 else 1918)+j*5)*2);dx,dy=roadpts['L'][i];x,y,z=roadpts['P'][i]
   pc=spawn(u.PointLight,V((x-dx*4.46)*100,-(y-dy*4.46)*100,(z+3.25)*100)).get_component_by_class(u.PointLightComponent)
   pc.set_mobility(u.ComponentMobility.MOVABLE);pc.set_intensity(58 if cfg["id"]==8 else 62);pc.set_attenuation_radius(643);pc.set_light_color(u.LinearColor(.96,.864,.77,1));pc.set_cast_shadows(True);pc.set_editor_property('source_radius',52.)
 if tag=='H':sk.set_intensity(1.41)
 if cfg['id']==1:sk.set_intensity(1.75)
 if cfg['id']==4:sk.set_intensity(2.01);sk.set_light_color(u.LinearColor(1.,.85,.68,1.))
 eye=V(*cfg['eye']);aim=V(*cfg['aim'])
 cam=spawn(u.CineCameraActor,eye,u.MathLibrary.find_look_at_rotation(eye,aim));cam.set_actor_label('Pilot')
 cc=cam.get_cine_camera_component()
 fb=cc.filmback;fb.sensor_width=36;fb.sensor_height=20.25;cc.filmback=fb
 cc.current_focal_length=cfg['lens'];cc.current_aperture=20. if cfg["id"]==9 else 2.8 if cfg["id"] in (11,12,13) else 11.
 fs=cc.focus_settings;fs.focus_method=u.CameraFocusMethod.MANUAL;fs.manual_focus_distance=cfg['focus'];fs.smooth_focus_changes=False;cc.focus_settings=fs
 post=cc.get_editor_property('post_process_settings')
 for key,value in dict(auto_exposure_method=u.AutoExposureMethod.AEM_MANUAL,auto_exposure_apply_physical_camera_exposure=False,auto_exposure_bias=cfg.get("ev",-.72 if late else -1.12),motion_blur_amount=cfg.get('shutter',.218) if mov else .08,motion_blur_max=22.,scene_fringe_intensity=0.,bloom_intensity=.05,vignette_intensity=.153,lumen_skylight_leaking=.285 if tag=="H" else .209 if tag!="T" else .18 if cfg["id"]==8 else .126,lumen_full_skylight_leaking_distance=10.,color_saturation_shadows=u.Vector4(1.,1.,1.,.58 if cfg["id"]==4 else .82),color_contrast=u.Vector4(1,1,1,.976)).items():
  post.set_editor_property('override_'+key,True);post.set_editor_property(key,value)
 cc.set_editor_property('post_process_settings',post)
 assert L.save_current_level()
 seq=A.create_asset('SQ_'+title,G,u.LevelSequence,u.LevelSequenceFactoryNew())
 seq.set_display_rate(u.FrameRate(24,1));seq.set_playback_start(990);seq.set_playback_end(1008+cfg['N'])
 bind=seq.add_possessable(cam)
 if mov:exec((S/'keys.py').read_text())
 cut=seq.add_track(u.MovieSceneCameraCutTrack).add_section();cut.set_range(990,1008+cfg['N'])
 bid=u.MovieSceneObjectBindingID();bid.set_editor_property('guid',bind.get_id());cut.set_camera_binding_id(bid)
 assert E.save_loaded_asset(seq,False)
 N=cfg['N'];sid=cfg['id']
 cases=[('Q',0,N,64,3840)]
 if title in {'GPCD02P','GPHD06P','GPTD08W','GPPD13V'}:
  cases.append(('Check',8+{'GPCD02P':30,'GPHD06P':24,'GPTD08W':38,'GPPD13V':47}[title],1,32,1920))
 for ext,start,count,ns,res in cases:
  preview=res<1920
  name=title+ext
  q=A.create_asset('Q_'+name,G,u.MoviePipelineQueue,None);job=q.allocate_new_job(u.MoviePipelineExecutorJob);job.job_name=name;job.map=u.SoftObjectPath(mp);job.sequence=u.SoftObjectPath(G+'/SQ_'+title)
  config=job.get_configuration();config.find_or_add_setting_by_class(u.MoviePipelineDeferredPassBase)
  config.find_or_add_setting_by_class(u.MoviePipelineImageSequenceOutput_PNG)
  aa=config.find_or_add_setting_by_class(u.MoviePipelineAntiAliasingSetting)
  aa.spatial_sample_count=1;aa.temporal_sample_count=ns;aa.override_anti_aliasing=True;aa.engine_warm_up_count=32;aa.render_warm_up_count=8 if preview else 32;aa.use_camera_cut_for_warm_up=True
  out=config.find_or_add_setting_by_class(u.MoviePipelineOutputSetting)
  out.output_directory=u.DirectoryPath(str(D/'frames'/name));out.file_name_format=name+'.{frame_number}';out.output_resolution=u.IntPoint(res,res*9//16);out.use_custom_frame_rate=True;out.output_frame_rate=u.FrameRate(24,1)
  out.use_custom_playback_range=True;out.custom_start_frame=1000+start;out.custom_end_frame=1000+start+count
  assert E.save_loaded_asset(q,False)
 log('DONE',title,cc.current_aperture,cc.focus_settings.manual_focus_distance)
