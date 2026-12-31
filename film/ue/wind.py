# SPDX-License-Identifier: MIT
mel=u.MaterialEditingLibrary
codes={
'flag':'float a=saturate(frac((-p.y-59530.)/235.)*1.58);return float3(8.,1.,2.1)*a*sin(p.y*.051+p.z*.018+t*4.3);',
'leaf':'return float3(1.28,.56,.4)*sin(p.x*.013+p.y*.021+p.z*.024+t*2.1);',
'water':'return float3(0,0,2.6*sin(.02*p.x+.014*p.y+t*1.5)+.74*sin(p.y*.051-t*2.));',
'fans':'return float3(1.7,.8,1.4)*sin(.019*p.x+.0091*p.y+.007*p.z+t*2.2);',
'pennant':'return float3(.66,4.2,3.1)*sin(.068*p.x+p.z*.04+t*4.6);'}
def flex(c,i,kind):
 src=c.get_material(i);key=G+'/Mat/WB_'+kind+'_'+src.get_name()
 if E.does_asset_exist(key):m=load(key)
 else:
  m=E.duplicate_asset(src.get_path_name().split('.')[0],key)
  if not isinstance(m,u.Material):return
  p=mel.create_material_expression(m,u.MaterialExpressionWorldPosition,-710,1100)
  t=mel.create_material_expression(m,u.MaterialExpressionTime,-710,1200)
  q=mel.create_material_expression(m,u.MaterialExpressionCustom,-310,1100)
  q.set_editor_property('output_type',u.CustomMaterialOutputType.CMOT_FLOAT3)
  q.set_editor_property('code','float3 p=(float3)PositionWS;float t=Seconds;'+codes[kind])
  vs=[]
  for n in ['PositionWS','Seconds']:
   w=u.CustomInput();w.set_editor_property('input_name',n);vs.append(w)
  q.set_editor_property('inputs',vs)
  assert mel.connect_material_expressions(p,'',q,'PositionWS')
  assert mel.connect_material_expressions(t,'',q,'Seconds')
  assert mel.connect_material_property(q,'',u.MaterialProperty.MP_WORLD_POSITION_OFFSET)
  E.save_loaded_asset(m,False)
 c.set_material(i,m)
def env2(name,c):
 for i in range(c.get_num_materials()):
  k=c.get_material(i).get_name()
  if name=='PavillonK' and k in ['M_red','M_cream']:flex(c,i,'flag')
  elif name in ('Supporters2','Coiffure11','Coiffure13','SafeRed','Summer11','Summer13','FullP11','FullP12','FullP13'):flex(c,i,'fans')
  elif name=='Fanion2':flex(c,i,'pennant')
  elif k in ['M_merD','M_sea']:flex(c,i,'water')
  elif k.startswith('M_Phoenix') and k not in ['M_PhoenixLine','M_PhoenixBark']:flex(c,i,'leaf')
  elif k in ['M_palm','M_pine','M_leaf','M_forest','M_PineH','M_JulyLeaf13']:flex(c,i,'leaf')
