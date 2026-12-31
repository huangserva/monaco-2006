# SPDX-License-Identifier: MIT
"""Solve a 24 fps two-car shot on the triangles emitted by circuit.py."""
import argparse
import json
from math import atan2, cos, degrees, dist, hypot, radians, sin
from pathlib import Path


def mix(a,b,t):
    return a+(b-a)*t


def blend(a,b,t):
    return [mix(x,y,t) for x,y in zip(a,b)]


def rotate(p,yaw):
    x,y,z = p
    return (x*cos(yaw)-y*sin(yaw),x*sin(yaw)+y*cos(yaw),z)


def offset(origin,delta):
    return [a+b for a,b in zip(origin,delta)]


def sight(start,end):
    x,y,z = (b-a for a,b in zip(start,end))
    return [0,degrees(atan2(z,hypot(x,y))),-degrees(atan2(y,x))]


def xyz(p):
    return [100*p[0],-100*p[1],100*p[2]]


class Ribbon:
    def __init__(self,path):
        data = json.loads(path.read_text())
        self.rows = data['stations']
        self.step = data['step']
        self.loop = len(self.rows)*self.step
        self.planes = []
        for a,b,c in data['paving']:
            x,y,z = a
            u,v,h = (value-start for value,start in zip(b,a))
            r,s,k = (value-start for value,start in zip(c,a))
            area = u*s-r*v
            if area<1e-6:
                raise ValueError('invalid pavement triangle')
            self.planes.append((x,y,z,s/area,-r/area,-v/area,u/area,h,k))
        if len(self.planes)!=2*len(self.rows):
            raise ValueError('incomplete road')

    def position(self,m,lane):
        t = (m%self.loop)/self.step
        i = int(t)
        x,y,z,nx,ny,bank,width = blend(self.rows[i%len(self.rows)],self.rows[(i+1)%len(self.rows)],t-i)
        if abs(lane)>width-1.65:
            raise ValueError('lane too near edge')
        return [x+lane*nx,y+lane*ny,z+lane*bank]

    def ground(self,m,x,y):
        # Search only the current corridor, even when the road crosses itself.
        i = int((m%self.loop)/self.step)
        for delta in (0,-1,1,-2,2,-3,3,-4,4):
            j = ((i+delta)%len(self.rows))*2
            for x0,y0,z0,ax,ay,bx,by,dz1,dz2 in self.planes[j:j+2]:
                u = ax*(x-x0)+ay*(y-y0)
                v = bx*(x-x0)+by*(y-y0)
                if min(u,v,1-u-v)>=-1e-7:
                    return z0+u*dz1+v*dz2
        raise ValueError('contact outside local road near metre %.2f'%m)

    def hub(self,m,x,y,heading,rig):
        # Three tread rings, each sampled along the lowest 36 degrees.
        radius,half = rig['radius_m'],rig['tread_half_m']
        height = -float('inf')
        for deg in range(-18,19,3):
            t = radians(deg)
            for across in (-half,0,half):
                dx,dy,dz = rotate((radius*sin(t),across,-radius*cos(t)),heading)
                height = max(height,self.ground(m,x+dx,y+dy)-dz)
        return [x,y,height]


def lateral(knots,t):
    for (a,y0),(b,y1) in zip(knots,knots[1:]):
        if t<=b:
            u = max(0,(t-a)/(b-a))
            return mix(y0,y1,u*u*(3-2*u))
    return knots[-1][1]


def solve(road,settings):
    script,rig,lens = (settings[k] for k in ['motion','rig','camera'])
    front,rear = rig['axles_m']
    half,radius = rig['half_track_m'],rig['radius_m']
    if not (0<front<=1.6 and -1.6<=rear<0 and .4<=half<=1.15 and
            .2<=radius<=.55 and .04<=rig['tread_half_m']<=.2 and len(rig['anchors_m'])==6):
        raise ValueError('invalid rig')
    if any(len(p)!=6 for p in rig['anchors_m']):
        raise ValueError('need two anchors per link')
    v0,v1 = script['speed_mps']
    if not 1<=min(v0,v1)<=max(v0,v1)<=80 or min(script['gap_m'])<4.5:
        raise ValueError('speed or separation outside supported range')
    if not 0<=lens['focus_a']<=1 or min(lens['focal_mm'])<5:
        raise ValueError('invalid lens')
    for car in 'AB':
        path = script['left_m'][car]
        if path[0][0]!=0 or path[-1][0]!=1 or any(x[0]>=y[0] for x,y in zip(path,path[1:])):
            raise ValueError('lane times must strictly increase from 0 to 1')
    results,odometer,previous = {},{},{}
    def emit(key,pos,angles,stretch=1):
        history = results.setdefault(key,[])
        row = xyz(pos)+angles+[stretch,1,1]
        if history:
            row[5] += 360*round((history[-1][5]-row[5])/360)
        history.append(row)
    def metre(t):
        return script['start_m']+(83/24)*(v0*t+.5*(v1-v0)*t*t)
    for frame in range(-10,94):
        t = frame/83
        poses = []
        phase = max(0,min(t,1))
        for car in 'AB':
            def centre(at):
                gap = mix(*script['gap_m'],max(0,min(at,1))) if car=='B' else 0
                return road.position(metre(at)-gap,lateral(script['left_m'][car],at))
            s = metre(t)-(mix(*script['gap_m'],phase) if car=='B' else 0)
            here = centre(t)
            delta = 1.7/((83/24)*max(1,mix(v0,v1,t)))
            a,b = centre(t-delta),centre(t+delta)
            heading = atan2(b[1]-a[1],b[0]-a[0])
            twice_area = 2*((here[0]-a[0])*(b[1]-a[1])-(here[1]-a[1])*(b[0]-a[0]))
            curvature = twice_area/(dist(a,here)*dist(here,b)*dist(a,b))
            corners = {}
            for corner in ('FL','FR','RL','RR'):
                axle = front if corner[0]=='F' else rear
                side = 1 if corner[1]=='L' else -1
                turn = atan2((axle-rear)*curvature,1-side*half*curvature)
                x,y,_ = offset(here,rotate((axle,side*half,0),heading))
                hub = road.hub(s+axle,x,y,heading+turn,rig)
                wheel = car+'_Wheel_'+corner
                odometer[wheel] = odometer.get(wheel,0)+dist(hub,previous.get(wheel,hub))
                previous[wheel] = hub
                yaw = -degrees(heading+turn)
                emit(wheel,hub,[0,-degrees(odometer[wheel]/radius),yaw])
                emit(car+'_Hub_'+corner,hub,[0,0,yaw])
                corners[corner] = hub,axle,side,turn
            fl,fr,rl,rr = (item[0][2] for item in corners.values())
            grade = atan2((fl+fr-rl-rr)/2,front-rear)
            lean = atan2((fl+rl-fr-rr)/2,half*2)
            z = mix((rl+rr)/2,(fl+fr)/2,-rear/(front-rear))-radius
            body = [here[0],here[1],z]
            emit(car+'_Body',body,[degrees(lean),degrees(grade),-degrees(heading)])
            poses.append((body,heading))
            for corner,(hub,axle,side,turn) in corners.items():
                for k,(x,y,z,u,v,w) in enumerate(rig['anchors_m']):
                    # Apply roll then pitch in the physical, left-positive vehicle basis.
                    y,z = side*y*cos(lean)-z*sin(lean),side*y*sin(lean)+z*cos(lean)
                    x,z = (x+axle)*cos(grade)-z*sin(grade),(x+axle)*sin(grade)+z*cos(grade)
                    p = offset(body,rotate((x,y,z),heading))
                    q = offset(hub,rotate((u,side*v,w),heading+turn))
                    emit(car+'_Arm_'+corner+str(k),p,sight(p,q),dist(p,q))
        camera = offset(poses[1][0],rotate(blend(*lens['offset_m'],phase),poses[1][1]))
        look = blend(poses[1][0],poses[0][0],lens['focus_a'])
        look[2] += .48
        emit('Pilot',camera,sight(camera,look))
        results.setdefault('Optics',[]).append([100*dist(camera,look),mix(*lens['focal_mm'],phase)])
    return results


if __name__=='__main__':
    p = argparse.ArgumentParser(description=__doc__)
    for name in ('surface','shot','output'):
        p.add_argument(name,type=Path)
    args = p.parse_args()
    try:
        tracks = solve(Ribbon(args.surface),json.loads(args.shot.read_text()))
        raw = json.dumps(tracks,allow_nan=False)
        with args.output.open('x') as f:
            f.write(raw)
        print('SOLVE_OK',len(tracks),'tracks',len(tracks['Pilot']),'keys')
    except (OSError,ValueError,KeyError,TypeError,IndexError,ArithmeticError) as exc:
        p.error(str(exc))
