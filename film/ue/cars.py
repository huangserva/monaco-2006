# SPDX-License-Identifier: MIT
import unreal as u
from pathlib import Path
import json,math,os
B=Path(os.environ['S']).parent/'cars'
assert Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).resolve()==Path(os.environ['D'])/'project'
N='/Game/Cars'
eal=u.EditorAssetLibrary; mel=u.MaterialEditingLibrary;asset_tools=u.AssetToolsHelpers.get_asset_tools()
les=u.get_editor_subsystem(u.LevelEditorSubsystem);eas=u.get_editor_subsystem(u.EditorActorSubsystem)
def log(*args):print('FILM06',*args,flush=True)
def load(p):
 o=u.load_asset(p);assert o,p
 return o
def read(name):return json.loads((B/'checks'/(name+'.json')).read_text())
names=('F05','R01')

G=N+'/Film'
def import_fbx(fp: Path, dest_folder: str, name: str):
    full = f"{dest_folder}/{name}"
    assert full.startswith('/Game/Cars/Film/'),full
    assert not eal.does_asset_exist(full),full
    task = u.AssetImportTask()
    task.filename = str(fp); task.destination_path = dest_folder; task.destination_name = name
    task.replace_existing = True; task.automated = True; task.save = True
    opt = u.FbxImportUI()
    opt.import_mesh = True; opt.import_textures = False; opt.import_materials = False; opt.import_as_skeletal = False
    sm = opt.static_mesh_import_data
    sm.combine_meshes = True; sm.auto_generate_collision = False; sm.build_nanite = False
    sm.normal_import_method = u.FBXNormalImportMethod.FBXNIM_IMPORT_NORMALS_AND_TANGENTS
    opt.static_mesh_import_data = sm; task.options = opt
    asset_tools.import_asset_tasks([task])
    obj = u.load_asset(full)
    assert obj is not None, f"FBX IMPORT FAILED: {full}"
    log("IMPORTED FBX:", full)
    return obj

def import_tex(fp: Path, dest_folder: str, name: str, srgb=True):
    full = f"{dest_folder}/{name}"
    assert full.startswith('/Game/Cars/Film/'),full
    assert not eal.does_asset_exist(full),full
    task = u.AssetImportTask()
    task.filename = str(fp); task.destination_path = dest_folder; task.destination_name = name
    task.replace_existing = True; task.automated = True; task.save = True
    asset_tools.import_asset_tasks([task])
    tex = u.load_asset(full)
    assert tex is not None, f"TEX IMPORT FAILED: {full}"
    tex.set_editor_property("srgb", srgb)
    eal.save_loaded_asset(tex)
    log("IMPORTED TEX:", full)
    return tex

T={}
for fp in sorted((B/'tex').glob('*.png')):
 if fp.stem.startswith('Cool'):continue
 name=fp.stem;path=G+'/Tex/'+name
 t=load(path) if eal.does_asset_exist(path) else import_tex(fp,G+'/Tex',name,not name.endswith(('_R','_N')))
 if name.endswith('_N'):
  t.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_NORMALMAP)
  t.set_editor_property('flip_green_channel',True)
 elif name.endswith('_R'):t.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_MASKS)
 else:
  t.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_BC7)
  t.set_editor_property('srgb',True)
 if name.endswith('_Number'):t.set_editor_property('never_stream',True)
 eal.save_loaded_asset(t,False);T[name]=t
 log('TEX',name)
paints=['Rosso','Azzurro','Sun','Ocean','Milk','Sky','Pearl','HBlue','Camera']
hard=['Rim','Chrome','Machined','Alloy','Bolt','DarkSteel','Hot','Tempered','Oxide','Gold','Pin','NutR','NutB','Rotor','Wire']
rain_names=paints+['Rubber','Tread','Flank','Channel','Sipe','Carbon','Skid','Machined','Rim','Alloy','Rotor','DarkSteel']
palette=read('palette')
def material(name,h,wet=False):
 title='M_'+name+('_Wet' if wet else '')
 path=G+'/Mat/'+title
 if eal.does_asset_exist(path):return load(path)
 m=asset_tools.create_asset(title,G+'/Mat',u.Material,u.MaterialFactoryNew());m.set_editor_property('two_sided',True)
 def node(typ,y,x=-480):return mel.create_material_expression(m,getattr(u,'MaterialExpression'+typ),x,y)
 def prop(n,key,out=''):assert mel.connect_material_property(n,out,getattr(u.MaterialProperty,'MP_'+key)),key
 def scalar(v,key,y):
  q=node('Constant',y);q.set_editor_property('r',v);prop(q,key)
 def cvec(h,y=0):
  q=node('Constant3Vector',y);q.set_editor_property('constant',u.LinearColor(*[(int(h[i:i+2],16)/255)**2.2 for i in [0,2,4]],1.))
  return q
 def sample(tag,typ,y):
  q=node('TextureSample',y);q.set_editor_property('texture',T[tag]);q.set_editor_property('sampler_type',getattr(u.MaterialSamplerType,'SAMPLERTYPE_'+typ));return q
 if name.endswith('_Number') or name=='Hide':
  m.set_editor_property('blend_mode',u.BlendMode.BLEND_MASKED)
  m.set_editor_property('opacity_mask_clip_value',.41)
  if name=='Hide':scalar(0.,'OPACITY_MASK',0)
  else:
   q=sample(name,'COLOR',0);prop(q,'BASE_COLOR','RGB');prop(q,'OPACITY_MASK','A');scalar(.401,'ROUGHNESS',410);scalar(.009 if name.endswith('Number') else .051,'SPECULAR',760)
   scalar(.03,'METALLIC',550)
 else:
  if name in paints:
   m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_CLEAR_COAT)
   assert m.get_editor_property('shading_model')==u.MaterialShadingModel.MSM_CLEAR_COAT
   scalar(.92 if wet else .81,'CUSTOM_DATA0',1070)
   prop(sample('Rain_R' if wet else 'Clear_R','MASKS',370),'CUSTOM_DATA1','R')
   prop(sample('Rain_N' if wet else 'Clear_N','NORMAL',710),'NORMAL','RGB')
   scalar(.232 if wet else .284,'ROUGHNESS',1260)
   scalar(.153 if name=='Azzurro' else .055 if name in ['Rosso','Sun'] else .028,'METALLIC',1400)
   prop(cvec(h),'BASE_COLOR')
  elif name in ['Rubber','Tread','Flank','Channel','Sipe','Carbon','Skid','Deck']:
   tex='Twill' if name=='Carbon' else 'Rubber' if name=='Deck' else name
   if name=='Deck':
    prop(cvec(h),'BASE_COLOR');scalar(.403,'ROUGHNESS',480)
   else:
    prop(sample(tex+('Wet' if wet and name in ['Rubber','Tread','Flank','Channel','Sipe'] else '')+'_C','COLOR',0),'BASE_COLOR','RGB')
    prop(sample(tex+('Wet' if wet else '')+'_R','MASKS',365),'ROUGHNESS','R')
   prop(sample('Twill_N' if name in ['Carbon','Skid'] else (name+'_N' if name in ['Channel','Tread','Sipe'] else 'Rubber_N'),'NORMAL',730),'NORMAL','RGB')
   scalar(.19 if name=='Carbon' else .0,'METALLIC',1110)
   if name in ['Rubber','Tread','Flank','Channel','Sipe']:
    scalar((.283 if name=='Channel' else .344) if wet else .246,'SPECULAR',1320)
  else:
   q=cvec(h);prop(q,'BASE_COLOR')
   if name in ['Stop','Light']:prop(q,'EMISSIVE_COLOR')
   if name in hard and name not in ['Chrome','Gold','Pin','NutR','NutB','Wire','Hot','Oxide','Tempered']:
    prop(sample('Brushed_N','NORMAL',340),'NORMAL','RGB')
    prop(sample('MetalWet_R' if wet else 'Metal_R','MASKS',670),'ROUGHNESS','R')
   else:
    scalar({'Core':.695,'MirrorPane':.056,'Harness':.64,'Liner':.534,'Pad':.6,'Shadow':.81,'Seal':.485,'Glass':.055,'GlassEdge':.107,'Tint':.133,'Chrome':.074,'Pin':.176,'Wire':.419,'Hot':.362,'Light':.086,'Stop':.17}.get(name,.23),'ROUGHNESS',670)
   scalar(.925 if name in hard else .76 if name in ['Glass','GlassEdge','Tint','MirrorPane'] else .025,'METALLIC',1065)
 assert eal.save_loaded_asset(m,False)
 return m
used=set(sum([r[3] for k in 'FR' for r in read(k)['mesh'].values()],[]))
mats={n:material(n,h) for n,h in dict(palette,Hide='000000',Deck='2d3138').items() if n in used or n in ['Hide','Deck']}
wets={}
log('MATERIALS',len(mats),len(wets))
for car in names:
 for name,meta in read(car[0])['mesh'].items():
  path=G+'/Geo/'+name
  if not eal.does_asset_exist(path):
   sm=import_fbx(B/'models'/(name+'.fbx'),G+'/Geo',name)
  else:sm=load(path)
  slots=[]
  for idx,sl in enumerate(sm.get_editor_property('static_materials')):
   n=str(sl.material_slot_name).split('.')[0];slots.append(n)
   assert n in mats,n
   sm.set_material(idx,mats[n])
  assert set(meta[3])==set(slots),(name,meta[3],slots)
  assert eal.save_loaded_asset(sm,False)
  log('GEO',name,len(slots),sm.get_bounding_box())
log('IMPORT_DONE')


for fp in sorted((B/'models').glob('*.fbx')):
 if fp.stem.startswith(('Shell2_','Grip2_','Oval_')) and not eal.does_asset_exist(G+'/Geo/'+fp.stem):
  sm=import_fbx(fp,G+'/Geo',fp.stem)
  for i,sl in enumerate(sm.get_editor_property('static_materials')):
   sm.set_material(i,mats[str(sl.material_slot_name).split('.')[0]])
  assert eal.save_loaded_asset(sm,False)
