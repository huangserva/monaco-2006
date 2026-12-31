# SPDX-License-Identifier: GPL-3.0-or-later
import bpy as b,os
b.ops.wm.read_factory_settings(use_empty=True)
with b.data.libraries.load(os.path.abspath('groups.blend'),link=False) as (a,z):
 print("GROUP",a.collections,len(a.objects))
 z.collections=['Shrubs']
b.context.scene.collection.children.link(z.collections[0])
b.context.view_layer.update()
print('REOPEN',len(b.context.scene.objects),len(b.data.libraries),[o.name for o in b.data.libraries])
assert len(b.context.scene.objects)==186 and all(not o.library and not o.data.library and not o.data.materials[0].library for o in b.context.scene.objects)
b.ops.wm.save_as_mainfile(filepath=os.path.abspath('Shrubs.blend'),compress=True)
