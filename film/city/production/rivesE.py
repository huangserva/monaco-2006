# SPDX-License-Identifier: MIT
from geo import *
src=open('terracesD.py').read().split("save('CascadeD')")[0]
src=src.replace(' if k==585654707:',""" xy0=np.mean(v,axis=0)
 if xy0[1]<185 or abs(xy0[0]+226)>.414*xy0[1]+23 or xy0[1]>1150:continue
 if k==585654707:""").replace(' fl,style=near[k]',""" fl,style=near[k]
  fl=min(fl,16 if k!=94399978 else 22)
  if k in (508221117,94399506):style='gallery'
  if k==507048725:style='hip'""").replace('[-270.,-99.,0.]','[-226.,7.,3.5]').replace("if y>780 or x>610","if y>740 or x>610").replace("'wallB','cream','blush','plaster','warm','lemon','lime','wall'","'Riviera','cream','blush','Suite','warm','lemon','WallH','wall','blush'")
src=src.replace("   a1=o+up*(dy*j+.18)+out*.055","""   a1=o+up*(dy*j+.18)+out*.055
   if y<390:
    bar('Suite',a1,a1+t*length,.26,.18)
    if bal and j%3==1:
     face(rand.choice(['canopy','cream','OchreD','tile']),a1+up*2.93,a1+up*2.93+t*length,a1+up*2.44+t*length+out*1.67,a1+up*2.44+out*1.67)""").replace("    if close:", """    if y<400:
     face('Suite',p+u,q+u,q+u+.136*up+.12*out,p+u+.136*up+.12*out)
     if not bal and step%3:
      for v1,side in [(p,-1),(q,1)]:
       sh=rand.choice(['green','gun','slate','pine'])
       face(sh,v1+out*.03,v1+out*.03+t*.346*side,v1+out*.03+t*.346*side+u,v1+out*.03+u)
     if bal:
      bar('cream',p+out*depth+up*.83,q+out*depth+up*.83,.051)
      for u1 in [p,q]:bar('iron',u1+out*depth,u1+out*depth+up*.91,.038)
      if (step+j)%3:
       box('terra',p+out*.85+t*.43+up*.75,(1.01,.4,.31),atan2(t[1],t[0]))
       for z1 in [.2,.66]:bush(p+out*.93+t*z1+up*.87,.394,.46)
    if close:""")
src=src.replace(" if y<880:rooftop(b,top,style)",""" if y<880:rooftop(b,top,style)
 if style in ['gallery','terrace'] and y<430:
  step1=b.buffer(-2.86,join_style=2)
  if not step1.is_empty and step1.geom_type=='Polygon':
   prism(step1,top,top+2.3,wall,'cream')
   rooftop(step1,top+2.3,'tile' if k in (508221117,94399506,94399535) else 'terrace')""")
exec(src)
save('Bordure')
json.dump(rows,open('checks/facadesE.json','w'),ensure_ascii=False)
for name in ['SierraD','DistantD','MouillageD','GalerieD','BassinD']:
 v,f,m=pickle.load(open(geom/(name+'.pkl'),'rb'))
 for t,k in zip(f,m):
  p=v[list(t)];x,y,z=p[0]
  if name=='GalerieD' and k in ('wood','leaf','palm','pine'):continue
  if k!='marina' and (y<-25 or abs(x+226)>.5*max(0,y)+51) and name not in ['BassinD','MouillageD']:continue
  face('PineD' if k=='ridge' else 'Riviera' if k=='plaster' else k,*p)
save('Hercule')
