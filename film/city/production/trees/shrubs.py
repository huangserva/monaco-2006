# SPDX-License-Identifier: GPL-3.0-or-later
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
exec(open('show.py').read())
b.context.view_layer.update()
obs=[o for o in list(scene.objects) if o.type=='MESH' and (o.name.startswith('Branchlets') or o.data.materials[0].name.startswith(('Privet','Loropetalum')))]
assert len(obs)>100
group=b.data.collections.new("Shrubs")
for obj in obs:group.objects.link(obj)
print('SHRUBS',len(obs),len([o for o in obs if o.name.startswith('Branchlets')]))
b.data.libraries.write(os.path.abspath("groups.blend"),{group})
b.ops.wm.read_factory_settings(use_empty=True)
with b.data.libraries.load(os.path.abspath('groups.blend'),link=False) as (a,z): z.collections=['Shrubs']
b.context.scene.collection.children.link(z.collections[0])
assert len(b.context.scene.objects)==len(obs) and not b.data.libraries
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Shrubs.blend'),compress=True)
