# SPDX-License-Identifier: MIT
def animate(binding,rows):
 sec=binding.add_track(u.MovieScene3DTransformTrack).add_section();sec.set_range(990,1008+cfg['N'])
 chs=sec.get_all_channels()
 for j,row in enumerate(rows):
  for ch,val in zip(chs,row):
   ch.add_key(u.FrameNumber(998+j),float(val),interpolation=u.MovieSceneKeyInterpolation.LINEAR)
motion=json.load(open(S.parent/'shots'/(title+'.json')))
animate(bind,motion['Pilot'])
lens=seq.add_possessable(cc);lens.set_parent(bind)
for ix,key in enumerate(['FocusSettings.ManualFocusDistance','CurrentFocalLength']):
 track=lens.add_track(u.MovieSceneFloatTrack);track.set_property_name_and_path(key.split('.')[-1],key)
 sec=track.add_section();sec.set_range(990,1008+cfg['N']);ch=sec.get_all_channels()[0]
 for j,v in enumerate(motion['Optics']):ch.add_key(u.FrameNumber(998+j),float(v[ix]),interpolation=u.MovieSceneKeyInterpolation.LINEAR)
for actor in cars:animate(seq.add_possessable(actor),motion[actor.get_actor_label()])
if tag=='P':
 for name in ['Boats2','Fanion2']:
  animate(seq.add_possessable(envActors[name]),[[.83*math.sin((j-8)*.054),.5*math.cos((j-8)*.05),1.54*math.sin((j-8)*.068),0,0,0,1,1,1] for j in range(cfg['N']+4)])

log('KEYED',title,cfg['N'])

if 'Rear' in motion:
 actor=seq.add_possessable(rear)
 animate(actor,motion["Rear"]);comp=seq.add_possessable(cap);comp.set_parent(actor)
 trk=comp.add_track(u.MovieSceneFloatTrack);trk.set_property_name_and_path('FOVAngle','FOVAngle')
 sec=trk.add_section();sec.set_range(990,1008+cfg['N']);ch=sec.get_all_channels()[0]
 for j in range(len(motion['Rear'])):
  dt=(j-10)/59.
  ch.add_key(u.FrameNumber(998+j),float(40.9-9.42*dt),interpolation=u.MovieSceneKeyInterpolation.LINEAR)
