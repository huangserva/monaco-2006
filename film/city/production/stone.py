# SPDX-License-Identifier: MIT
from pbr import *
scan('Honey','yellow_plaster',[194,164,136],.57,.54,.77)
scan('Chalk','white_plaster_02',[210,189,166],.58,.38,.79,dim=1024)
scan('Suite','white_plaster_02',[209,197,182],.79,.47,.78,dim=1024)
for n in ['Honey','Chalk','Suite']:
 a=np.array(Image.open(g/(n+'Base.png')),dtype=np.float32)
 tex=np.array(Image.open(src/'yellow_plaster_Diffuse.jpg').convert('L').resize((len(a),len(a))))
 from scipy.ndimage import gaussian_filter
 streak=gaussian_filter(tex.astype('float32'),[len(a)*.061,2.5],mode='wrap')
 a+=np.clip((streak-streak.mean())[:,:,None]*1.2,-11,10)
 img(a).save(g/(n+'Base.png'))
extras=json.load(open(g/'extra.json'))
extras.update(Smoke='393b39',GlassC='343636',ShadeC='534337',Drape='87725d',Sash='b0a28e',Veil='736358',BronzeC='403c37')
(g/'extra.json').write_text(json.dumps(extras))
