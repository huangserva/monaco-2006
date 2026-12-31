# SPDX-License-Identifier: MIT
"""Portable numeric and failure tests without packages, network or a renderer."""
from pathlib import Path
import ast
import hashlib
import json
import math
import shutil
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent


def require(ok,message):
    if not ok:
        raise RuntimeError(message)


def demo(script,out,*args,status=0):
    cmd = [sys.executable,'-I','-S','-B',str(script),str(out),*args]
    run = subprocess.run(cmd,capture_output=True,text=True,timeout=45)
    require(run.returncode==status,run.stderr or 'unexpected return code')
    return run.stderr


def inspect(folder):
    obj = (folder/'Road.obj').read_text().splitlines()
    require(sum(s.startswith('vt ') for s in obj)==4, 'UV table')
    faces = [s for s in obj if s.startswith('f ')]
    require(len(faces)==8480,'road faces')
    groups = [line[7:] for line in obj if line.startswith('usemtl ')]
    require(len(set(groups))==len(groups)==6,'demo material groups')
    faces.sort(key=lambda f:int(f.split()[1].split('/')[0]))
    for i,f in enumerate(faces):
        require(f.split()[1:]==[f'{4*i+j}/{j}' for j in range(1,5)], 'OBJ indices')
    rows = json.loads((folder/'shot04.json').read_text())
    expected = json.loads((root/"reference.json").read_text())
    for key,values in expected.items():
        require(math.dist(values,rows[key][10])<0.00003,"reference key "+key)
    require(len(rows)==68,'track count')
    for key,track in rows.items():
        require(len(track)==104,'key count')
        for row in track:
            require(len(row)==(2 if key=='Optics' else 9) and all(map(math.isfinite,row)),key)
            require(row[-1]>0,'scale or focal length')
    for i in range(104):
        for car in 'AB':
            for corner in ['FL','FR','RL','RR']:
                wheel = rows[car+'_Wheel_'+corner][i]
                hub = rows[car+'_Hub_'+corner][i]
                require(wheel[:3]==hub[:3],'hub offset')
                require(all(0.2<rows[car+'_Arm_'+corner+str(k)][i][6]<0.8 for k in range(6)),'arm')
        gap = math.dist(rows['A_Body'][i][:3],rows['B_Body'][i][:3])
        require(480<gap<550,'gap')
    require(rows['B_Wheel_FL'][83][4]<-360,'rolling')
    return {f.name:hashlib.sha256(f.read_bytes()).hexdigest() for f in folder.iterdir()}


if __name__=='__main__':
    for item in root.glob('*.py'):
        ast.parse(item.read_text(encoding='utf8'))
    results = []
    with tempfile.TemporaryDirectory() as temp:
        for label in ['plain','迁移 副本']:
            area = Path(temp)/label
            area.mkdir()
            script = area/'demo.py'
            shutil.copyfile(root/'demo.py',script)
            out = area/'new'
            demo(script,out)
            results.append(inspect(out))
            demo(script,out,status=2)
            require('scipy==' in demo(script,area/'missing','--smooth',status=2),'dependency error')
            require(not (area/'missing').exists(),'partial output')
            demo(script,area/'bad','--osm','none.osm',status=2)
        demo(script,area/"from-csv","--csv",root/"example.csv")
        # Inline, fictitious OSM fixture near the equator. No live entity IDs.
        osm = area/"fixture.osm"
        import math as geo
        nodes = [f"<node id=\"-{i+1}\" lat=\"{0.001*geo.sin(i*geo.tau/20)}\" lon=\"{0.001*geo.cos(i*geo.tau/20)}\"/>" for i in range(20)]
        refs = [f"<nd ref=\"-{i%20+1}\"/>" for i in range(21)]
        osm.write_text("<osm>"+"".join(nodes)+"<way id=\"-1\">"+"".join(refs)+"</way></osm>")
        demo(script,area/"from-osm","--osm",osm,"--way","-1")
        require(results[0]==results[1],'relocation')
    print('PASS 68 tracks x 104 keys, wheel rotation, hub alignment, 48 links and car gap')
    print('PASS deterministic relocation, no overwrite, missing dependencies and invalid input')
