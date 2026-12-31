# SPDX-License-Identifier: MIT
rear=spawn(u.SceneCapture2D);rear.set_actor_label('Rear')
cap=rear.capture_component2d;cap.texture_target=load(F+'/Tex/RT_RearView');cap.fov_angle=32.;cap.capture_every_frame=True;cap.capture_on_movement=True
cap.set_editor_property('capture_source',u.SceneCaptureSource.SCS_SCENE_COLOR_HDR)
for a in cars[:33]+[cars[66]]:a.static_mesh_component.set_hidden_in_scene_capture(True)
path=G+'/Mat/M_A2Neutral'
if not E.does_asset_exist(path):
 m=A.create_asset('M_A2Neutral',G+'/Mat',u.Material,u.MaterialFactoryNew());m.set_editor_property('two_sided',True);m.set_editor_property('shading_model',u.MaterialShadingModel.MSM_UNLIT)
 uv=mel.create_material_expression(m,u.MaterialExpressionTextureCoordinate,-820,0)
 tx=mel.create_material_expression(m,u.MaterialExpressionTextureSample,0,0);tx.texture=cap.texture_target;tx.sampler_type=u.MaterialSamplerType.SAMPLERTYPE_LINEAR_COLOR
 assert mel.connect_material_expressions(uv,'',tx,'UVs')
 q=mel.create_material_expression(m,u.MaterialExpressionCustom,355,0)
 q.set_editor_property('output_type',u.CustomMaterialOutputType.CMOT_FLOAT3)
 q.set_editor_property('code','return pow(max((float3)RT,float3(.0001,.0001,.0001)),.84)*float3(.966,.905,.755)+float3(.009,.008,.006);')
 w=u.CustomInput();w.set_editor_property('input_name','RT');q.set_editor_property('inputs',[w])
 assert mel.connect_material_expressions(tx,'RGB',q,'RT')
 assert mel.connect_material_property(q,'',u.MaterialProperty.MP_EMISSIVE_COLOR)
 E.save_loaded_asset(m,False)
mc=cars[0].static_mesh_component
slot,=[ix for ix,sl in enumerate(mc.static_mesh.get_editor_property('static_materials')) if str(sl.material_slot_name)=='MirrorPane']
mc.set_material(slot,load(path))
log('REAR',cap.fov_angle)
