# SPDX-License-Identifier: MIT
"""Geometry, crossfall, seam, yaw continuity, contact and rejection checks."""
import csv
import json
import math
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent


def run(tool,*args,status=0):
    result = subprocess.run([sys.executable,'-I','-S','-B',str(here/tool),*map(str,args)],
                            text=True,capture_output=True,timeout=75)
    if result.returncode!=status:
        raise RuntimeError(result.stderr or 'unexpected exit '+tool)
    if result.stdout:
        print(result.stdout.strip())


def require(test,msg):
    if not test:
        raise ValueError(msg)


def compare(folder):
    model = json.loads((folder/'surface.json').read_text())
    mats = set()
    vertices = []
    pavement = []
    active = None
    count = 0
    for raw in (folder/'Road.obj').read_text().splitlines():
        cmd,*values = raw.split()
        if cmd=='usemtl':
            active, = values
            require(active not in mats,'repeated group')
            mats.add(active)
        if cmd=='v':
            vertices.append(list(map(float,values)))
        if cmd=='f':
            ids = [list(map(int,ref.split('/'))) for ref in values]
            require(active and len(ids)==3 and all(1<=j<=4 and 1<=i<=len(vertices) for i,j in ids),'face')
            require(len({j for i,j in ids})==3,'collapsed chart')
            if active=='Paving':
                pavement.append([vertices[i-1] for i,j in ids])
            count += 1
    definitions = {line.split()[1] for line in (folder/'Road.mtl').read_text().splitlines()
                   if line.startswith('newmtl ')}
    require(definitions==mats and len(mats)<=8,'material mismatch')
    require(pavement==model['paving'],'contact triangles differ from rendered faces')
    print('GEOMETRY_OK',count,'triangles',len(mats),'groups',len(pavement),'exact contact triangles')


def solve(route,settings,out):
    run('circuit.py',route,settings,out)
    compare(out)
    keys = out/'shot04.json'
    run('motion.py',out/'surface.json',settings,keys)
    run('verify.py',keys)
    return json.loads(keys.read_text())


with tempfile.TemporaryDirectory() as tmp:
    base = Path(tmp)/'迁移 空格'
    base.mkdir()
    first = solve(here/'route.csv',here/'shot.json',base/'standard')
    require(any(abs(a[5]-b[5])>.2 for a,b in zip(first['A_Body'],first['A_Hub_FL'])),'no steering')
    run('circuit.py',here/'route.csv',here/'shot.json',base/'standard',status=2)
    # On a flat circle, even on the closing edge, all tyre centres are exactly one radius high.
    route = base/'flat.csv'
    with route.open('w',newline='') as f:
        w = csv.writer(f)
        w.writerow(['x','y','z','half_width','bank_deg'])
        for i in range(241):
            a = math.tau*(i%240)/240
            w.writerow([68*math.sin(a),68*math.cos(a),1,5,0])
    obj = json.loads((here/'shot.json').read_text())
    obj['motion']['start_m'] = 409
    obj['geometry'].update(tunnels_m=[],kerbs_m=[],gantries_m=[])
    config = base/'custom.json'
    config.write_text(json.dumps(obj))
    result = solve(route,config,base/'seam')
    for key,rows in result.items():
        if '_Wheel_' in key:
            require(all(abs(x[2]-135)<1e-6 for x in rows),'flat contact')
        if key!='Optics':
            require(all(abs(x[5]-y[5])<20 for x,y in zip(rows,rows[1:])),'heading discontinuity')
    bad = base/'bad.json'
    del result['A_Arm_FL0']
    bad.write_text(json.dumps(result))
    run('verify.py',bad,status=2)
    obj['motion']['left_m']['A'][0][1]=25
    bad.write_text(json.dumps(obj))
    run('motion.py',base/'seam'/'surface.json',bad,base/'invalid.json',status=2)
    require(not (base/'invalid.json').exists(),'partial motion')
    route.write_text(route.read_text().rsplit('\n',2)[0])
    run('circuit.py',route,config,base/'invalid',status=2)
    print('PASS mesh, steering, seam, flat contact, invalid track, missing link and off-road rejection')
