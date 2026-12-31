# SPDX-License-Identifier: MIT
import unreal as u,os,json,math
from pathlib import Path
D=Path(os.environ['D']);S=Path(os.environ['S']);g=D/'geo'
assert Path(u.Paths.convert_relative_path_to_full(u.Paths.project_dir())).resolve()==D/'project'
E=u.EditorAssetLibrary;A=u.AssetToolsHelpers.get_asset_tools();L=u.MaterialEditingLibrary
G='/Game/MC';F='/Game/Cars/Film'
def load(path):
 o=u.load_asset(path);assert o,path
 return o
def log(*args):print('MCTEST',*args,flush=True)
def asset(path,n,model=False):
 if E.does_asset_exist(path+'/'+n):return load(path+'/'+n)
 task=u.AssetImportTask();task.filename=str((g if model else S.parent/'cars/tex' if n.startswith('Cool') else S.parent/'city/tex')/(n+('.fbx' if model else '.png')));task.destination_path=path;task.destination_name=n;task.automated=True;task.save=True
 if model:
  opt=u.FbxImportUI();opt.import_mesh=True;opt.import_textures=False;opt.import_materials=False;opt.import_as_skeletal=False
  sm=opt.static_mesh_import_data;sm.combine_meshes=True;sm.auto_generate_collision=False;sm.build_nanite=False;sm.generate_lightmap_u_vs=False;sm.normal_import_method=u.FBXNormalImportMethod.FBXNIM_COMPUTE_NORMALS;opt.static_mesh_import_data=sm;task.options=opt
 A.import_asset_tasks([task])
 return load(path+'/'+n)
# Linear colour gains, applied to the existing bark scans and leaf vein mask.
botany={
 'bark':('PlaneMottle',(.84,.83,.79),1.6),
 'Branch':('Rind',(1.66,1.74,1.85),1.25),
 'trunk':('GrowthB',(1.16,1.21,1.24),1.65),
 'leaf':('Vein',(.20,.255,.156),3.),
 'pine':('Vein',(.091,.135,.082),3.)}
def tree_inputs():
 for file in sorted((S.parent/'city/trees').glob('*')):
  if file.stem not in {v[0] for v in botany.values()}:continue
  path=G+'/Tex/'+file.stem
  if E.does_asset_exist(path):continue
  task=u.AssetImportTask();task.filename=str(file);task.destination_path=G+'/Tex'
  task.destination_name=file.stem;task.automated=True;task.save=True
  A.import_asset_tasks([task])
  t=load(path);mask=file.stem=='Vein'
  t.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_MASKS if mask else u.TextureCompressionSettings.TC_DEFAULT)
  t.set_editor_property('srgb',not mask)
  t.set_editor_property('max_texture_size',2048)
  assert E.save_loaded_asset(t,False)

def material(n,h):
 title='M_'+n;path=G+'/Mat/'+title
 if E.does_asset_exist(path):return load(path)
 m=A.create_asset(title,G+'/Mat',u.Material,u.MaterialFactoryNew())
 m.set_editor_property('two_sided',True)
 def node(t,y):return L.create_material_expression(m,getattr(u,'MaterialExpression'+t),-400,y)
 def prop(o,k,out=''):assert L.connect_material_property(o,out,getattr(u.MaterialProperty,'MP_'+k)),k
 def val(k,v,y):
  q=node('Constant',y);q.set_editor_property('r',v);prop(q,k)
 def color(v,y):
  q=node('Constant3Vector',y);q.set_editor_property('constant',u.LinearColor(*[(int(h[i:i+2],16)/255)**2.2*v for i in [0,2,4]],1));return q
 def tex(n,k,t,y):
  q=node('TextureSample',y);q.set_editor_property('texture',load(n));q.set_editor_property('sampler_type',getattr(u.MaterialSamplerType,'SAMPLERTYPE_'+t));prop(q,k,'R' if t=='MASKS' else 'RGB')
 if n in ['Rubber','Flank']:
  tex(G+'/Tex/Cool'+n,'BASE_COLOR','COLOR',0);tex(F+'/Tex/'+n+'_R','ROUGHNESS','MASKS',340);tex(F+'/Tex/Rubber_N','NORMAL','NORMAL',700);val('SPECULAR',.246,1050)
 else:
  if n in botany:
   source,gain,repeat=botany[n];mask=source=='Vein'
   uv=node('TextureCoordinate',-400);uv.set_editor_property('u_tiling',repeat);uv.set_editor_property('v_tiling',repeat)
   q=node('TextureSample',-180);q.set_editor_property('texture',load(G+'/Tex/'+source))
   q.set_editor_property('sampler_type',u.MaterialSamplerType.SAMPLERTYPE_MASKS if mask else u.MaterialSamplerType.SAMPLERTYPE_COLOR)
   r=node('Constant3Vector',220);r.set_editor_property('constant',u.LinearColor(*gain,1.))
   t=node('Multiply',430)
   assert L.connect_material_expressions(uv,'',q,'UVs')
   if mask:
    # Keep a diffuse base under the veins on the shaded side of each crown.
    base=node('Add',100);base.set_editor_property('const_b',.56)
    assert L.connect_material_expressions(q,'R',base,'A')
    assert L.connect_material_expressions(base,'',t,'A')
   else:assert L.connect_material_expressions(q,'RGB',t,'A')
   assert L.connect_material_expressions(r,'',t,'B')
   prop(t,'BASE_COLOR');val('SPECULAR',.36,590)
   bounce=node('Multiply',1060);bounce.set_editor_property('const_b',.07 if mask else .036)
   assert L.connect_material_expressions(t,'',bounce,'A')
   prop(bounce,'EMISSIVE_COLOR')
  elif n=='roadK':
   tex(G+'/Tex/Skin_grit','BASE_COLOR','COLOR',0)
   q=node('TextureSample',330);q.set_editor_property('texture',load(G+'/Tex/Macadam'));q.set_editor_property('sampler_type',u.MaterialSamplerType.SAMPLERTYPE_NORMAL)
   r=node('Constant3Vector',570);r.set_editor_property('constant',u.LinearColor(.34,.34,1.,1.))
   t=node('Multiply',580);assert L.connect_material_expressions(q,'RGB',t,'A');assert L.connect_material_expressions(r,'',t,'B');prop(t,'NORMAL')
  elif (S.parent/'city/tex'/('Skin_'+n+'.png')).exists():
   tex(G+'/Tex/Skin_'+n,'BASE_COLOR','COLOR',0)
   if n=='grit':tex(G+'/Tex/Macadam','NORMAL','NORMAL',330)
  elif n=='road':
   tex(G+'/Tex/Pavement','BASE_COLOR','COLOR',0);tex(G+'/Tex/Macadam','NORMAL','NORMAL',330)
  else:prop(color(1.,0),'BASE_COLOR')
  if n.startswith('RoomG'):prop(color(.94,320),'EMISSIVE_COLOR')
  if n.startswith('Lum'):prop(color(7.1,321),'EMISSIVE_COLOR')
  if n=='horizon':prop(color(1.66,320),'EMISSIVE_COLOR')
  if n=='cote':tex(G+'/Tex/Water','NORMAL','NORMAL',300)
  if n in ['sea','merD']:tex(G+'/Tex/Water','NORMAL','NORMAL',300)
  if n in ['lamp','lamp2','lampA','lampW','signal']:prop(color(20 if n!='signal' else 3,300),'EMISSIVE_COLOR')
  val('METALLIC',dict(DishC=.99,GlassC=.49,ShadeC=.24,Smoke=.37,BronzeC=.34,silver=.72,zinc=.69,mirror=.39,metal=.82,iron=.56,gold=.7,glass=.34,pane=.34).get(n,0.),680)
  val('ROUGHNESS',dict(DishC=.044,PoolC=.09,GlassC=.124,Smoke=.19,ShadeC=.21,BronzeC=.16,GPRed=.54,GPGreen=.54,cote=.127,marina=.16,zinc=.39,glaze=.35,mirror=.17,silver=.32,roadK=.76,grit=.84,metal=.29,gold=.31,iron=.39,merD=.177,sea=.105,pool=.15,glass=.18,pane=.22,foam=.24,road=.78).get(n,.68),820)
 assert E.save_loaded_asset(m,False);return m

def imp(n):
 path=G+'/Tex/'+n
 if E.does_asset_exist(path):return load(path)
 t=asset(G+'/Tex',n)
 if n.endswith(('Norm','Mask')):
  t.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_NORMALMAP if n.endswith('Norm') else u.TextureCompressionSettings.TC_MASKS)
  t.set_editor_property('srgb',False)
 E.save_loaded_asset(t,False)
 return t
def pbr(n,mt):
 title='M_'+n;path=G+'/Mat/'+title
 if E.does_asset_exist(path):return
 m=A.create_asset(title,G+'/Mat',u.Material,u.MaterialFactoryNew())
 m.set_editor_property('two_sided',True)
 def node(t,y):return L.create_material_expression(m,getattr(u,'MaterialExpression'+t),-400,y)
 def prop(o,k,out=''):assert L.connect_material_property(o,out,getattr(u.MaterialProperty,'MP_'+k)),k
 def link(a,out,b,k):assert L.connect_material_expressions(a,out,b,k)
 def sample(n,t,y):
  q=node('TextureSample',y);q.set_editor_property('texture',imp(n));q.set_editor_property('sampler_type',getattr(u.MaterialSamplerType,'SAMPLERTYPE_'+t));return q
 b=sample(n+'Base','COLOR',0)
 if n.startswith('Tarmac'):
  uv=node('TextureCoordinate',-460);uv.set_editor_property('coordinate_index',1)
  mask=sample(n+'LineMask' if n.startswith('TarmacE') else 'LineDMask','MASKS',-320);link(uv,'',mask,'UVs')
  out=node('Multiply',-150);link(b,'RGB',out,'A');link(mask,'R',out,'B');b=out
 prop(b,'BASE_COLOR','' if n.startswith('Tarmac') else 'RGB')
 prop(sample(n+'Mask','MASKS',330),'ROUGHNESS','R')
 prop(sample(n+'Norm','NORMAL',660),'NORMAL','RGB')
 v=node('Constant',990);v.set_editor_property('r',float(mt));prop(v,'METALLIC')
 assert E.save_loaded_asset(m,False)

tree_inputs()
for fp in sorted((S.parent/'city/tex').glob('Skin_*.png')):imp(fp.stem)
for n in ['CoolRubber','CoolFlank','Pavement','Macadam','Water']:
 t=imp(n)
 if n in ['Macadam','Water']:
  t.set_editor_property('compression_settings',u.TextureCompressionSettings.TC_NORMALMAP)
  t.set_editor_property('srgb',False);E.save_loaded_asset(t,False)
for n,mt in json.load(open(S.parent/'city/pbr.json')).items():pbr(n,mt)
for n,h in json.load(open(S.parent/'city/pal.json')).items():material(n,h)
for n in ['BoardRed','BoardGreen','Branch']:material(n,'ffffff')
for n in ['Rubber','Flank']:material(n,'303030')
if not E.does_asset_exist(G+'/Tex/T_Rivage'):
 t=u.AssetImportTask();t.filename=str(S.parent/'city/tex/T_Rivage.hdr');t.destination_path=G+'/Tex';t.automated=True;t.save=True;A.import_asset_tasks([t])
cube=load(G+'/Tex/T_Rivage')
if not E.does_asset_exist(G+'/Mat/Sky'):
 m=A.create_asset('Sky',G+'/Mat',u.Material,u.MaterialFactoryNew())
 m.set_editor_property('two_sided',True);m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_UNLIT)
 def sky_node(n,x,y):return L.create_material_expression(m,getattr(u,'MaterialExpression'+n),x,y)
 vec=sky_node('CameraVectorWS',-980,0);neg=sky_node('Multiply',-740,0);neg.set_editor_property('const_b',-1.)
 tx=sky_node('TextureSample',-540,0);tx.texture=cube;tx.sampler_type=u.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR
 mul=sky_node('Multiply',-220,0);mul.set_editor_property('const_b',1.94)
 for a,o,b,k in [(vec,'',neg,'A'),(neg,'',tx,'UVs'),(tx,'RGB',mul,'A')]:assert L.connect_material_expressions(a,o,b,k)
 assert L.connect_material_property(mul,'',u.MaterialProperty.MP_EMISSIVE_COLOR)
 assert E.save_loaded_asset(m,False)
if not E.does_asset_exist(F+'/Tex/RT_RearView'):
 rt=A.create_asset('RT_RearView',F+'/Tex',u.TextureRenderTarget2D,u.TextureRenderTargetFactoryNew())
 rt.set_editor_property('size_x',1536);rt.set_editor_property('size_y',594)
 E.save_loaded_asset(rt,False)
shots=json.load(open(S.parent/'shots/edit.json'))
need=set()
for title in os.environ['TAKES'].split():
 cfg=shots[title]
 need.update(cfg['meshes'])
 need.update(('Plane'+str(n) if n else 'Shrub') for n,*_ in cfg['trees'])
for n in sorted(need):
 assert (g/(n+'.fbx')).exists(),n
 obj=asset(G+'/Geo',n,True)
 log('Imported',n,obj.get_num_triangles(0))
