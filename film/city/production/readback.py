# SPDX-License-Identifier: MIT
import os,unreal as u
from pathlib import Path
D=Path(os.environ['D']);G='/Game/MC'
def load(path):
 o=u.load_asset(path);assert o,path
 return o
def log(*args):print(*args)
for name in ['RoadEG'+tag for tag in 'CHTP']:
 target=D/(name+'LOD.fbx')
 if target.exists():continue
 sm=load(G+'/Geo/'+name)
 ex=u.AssetExportTask()
 ex.object=sm;ex.filename=str(target);ex.automated=True;ex.prompt=False;ex.replace_identical=False;ex.exporter=u.StaticMeshExporterFBX()
 opt=u.FbxExportOption()
 for prop in ['ascii','force_front_x_axis','collision','export_source_mesh','level_of_detail','vertex_color']:opt.set_editor_property(prop,False)
 ex.options=opt
 assert u.Exporter.run_asset_export_task(ex),name
 log('LOD0',name,sm.get_num_triangles(0))
