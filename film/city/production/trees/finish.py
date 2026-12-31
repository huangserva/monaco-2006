# SPDX-License-Identifier: GPL-3.0-or-later
from pathlib import Path
exec(open('plane.py').read().split('class Mesh:')[0])
for k in range(1,5):
 filename=os.path.abspath("A%d.blend"%k)
 with b.data.libraries.load(filename,link=False) as (src,dst):dst.collections=src.collections
 group=dst.collections[0]
 for o in group.objects:
  if o.name.startswith('01'):o.data.materials[0]=wood
  if o.name.startswith('07'):
   m=o.data.materials[0]
   for n in m.node_tree.nodes:
    if n.type=='VALTORGB':
     for e,c in zip(n.color_ramp.elements,['494334','70695b','9c9277']):e.color=rgb(c)
  if o.name.startswith('02'):
   m=o.data.materials[0];nt=m.node_tree;bs=next(n for n in nt.nodes if n.type=='BSDF_PRINCIPLED')
   data=o.data.color_attributes.new("Wound","BYTE_COLOR","POINT").data
   for i,v in enumerate(data):v.color=rgb(['594531','8d7454','493324','382718','493325','372519','493329','302220'][i//46%8])
   c=node('VertexColor',layer_name='Wound').outputs[0]
   feed(bs,0,mix(c,bs.inputs[0].links[0].from_socket,.34))
 b.data.libraries.write(filename,{group},fake_user=True,compress=True)
 print('Refreshed',k,flush=True)
