# SPDX-License-Identifier: MIT
"""Validate a complete shot, including every padded sample. Standard library."""
import argparse
import json
from math import dist, isfinite, radians
from pathlib import Path


def require(value, why):
    if not value:
        raise ValueError(why)


def check(data, radius):
    names = {'Pilot','Optics'}
    for car in 'AB':
        names.add(car+'_Body')
        for side in ('FL','FR','RL','RR'):
            names.update([car+'_Wheel_'+side, car+'_Hub_'+side])
            names.update(car+'_Arm_'+side+str(i) for i in range(6))
    require(set(data)==names, 'incomplete actor set')
    count = len(data['Pilot'])
    require(count==104, 'expected 84 frames and 20 guard keys')
    for label, track in data.items():
        require(len(track)==count, label+' length')
        for row in track:
            optics = label=='Optics'
            require(len(row)==(2 if optics else 9) and all(map(isfinite,row)),label+' format')
            require(min(row if optics else row[-3:])>0,label+' transform or lens')
    travel,errors,links,steering = [],[],[],[]
    gap = [dist(a[:3],b[:3]) for a,b in zip(data['A_Body'],data['B_Body'])]
    require(min(gap)>3*100,'car centres too close')
    for car in 'AB':
        for side in ('FL','FR','RL','RR'):
            w = data[car+'_Wheel_'+side]
            h = data[car+'_Hub_'+side]
            d = sum(dist(x[:3],y[:3]) for x,y in zip(w,w[1:]))
            spin = (h[-1][4]-w[-1][4])-(h[0][4]-w[0][4])
            require(d>100 and spin>0, 'stationary or reversed wheel')
            errors.append(abs(radians(spin)*radius/d-1))
            travel.append(d/100)
            for i in range(count):
                require(dist(w[i][:3],h[i][:3])<1e-4,'hub mismatch')
                if side[0]=='F':
                    steering.append(abs((h[i][5]-data[car+'_Body'][i][5]+180)%360-180))
                for n in range(6):
                    bar = data[car+'_Arm_'+side+str(n)][i]
                    links.append(bar[6])
                    require(dist(bar[:3],h[i][:3])<150, 'detached link')
    require(max(errors)<.02,'spin vs path differs by over 2%')
    require(min(links)>.01 and max(links)<2,'link length outside test rig')
    print('MOTION_OK tracks=68 keys=104 bodies=2 wheels=8 hubs=8 links=48 camera=1 optics=1')
    print('TRAVEL_m',round(min(travel),4),round(max(travel),4),'max_roll_error',round(max(errors),7),
          'max_steer_deg',round(max(steering),4),'min_gap_m',round(min(gap)/100,4),
          'rod_range_m',round(min(links),4),round(max(links),4))


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('shot',type=Path)
    p.add_argument('--radius-cm',type=float,default=35)
    args = p.parse_args()
    try:
        check(json.loads(args.shot.read_text()),args.radius_cm)
    except (ValueError,KeyError,OSError,TypeError) as exc:
        p.error(str(exc))
