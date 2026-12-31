#!/usr/bin/env python3
"""Check our CAD against the USER-PROVIDED original Hulladéktartó.3mf.
Reference mesh is generated only in a temporary directory, never in the repo.
Alignment: user-measured 360 mm to the first sidewall point, desk at z=0.
The reference origin is the desk. Requires OpenSCAD and NumPy.
"""
import argparse, json, pathlib, struct, subprocess, tempfile, zipfile, xml.etree.ElementTree as ET
import numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[1]
def mesh_from_original(path):
    options=[]
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not name.startswith('3D/Objects/') or not name.endswith('.model'):continue
            r=ET.fromstring(z.read(name))
            v=np.array([[float(e.get(k)) for k in ('x','y','z')] for e in r.findall('.//{*}vertex')])
            f=np.array([[int(e.get(k)) for k in ('v1','v2','v3')] for e in r.findall('.//{*}triangle')])
            if len(v) and np.allclose(np.ptp(v,0),[226.8,71,197],atol=.02):
                options.append((v,f))
    assert len(options)==1,'Expected the exact chute mesh, not a different revision'
    v,f=options[0]
    v=np.column_stack([v[:,1]+395.5,-v[:,0]-45.9,v[:,2]+98.5])
    return v[f],v.min(0).tolist(),v.max(0).tolist()
def stl(path,t):
    with open(path,'wb') as f:
        f.write(b'Private reference. Do not distribute.'.ljust(80,b' '));f.write(struct.pack('<I',len(t)))
        for tri in t:
            n=np.cross(tri[1]-tri[0],tri[2]-tri[0]); n/=max(np.linalg.norm(n),1e-10)
            f.write(struct.pack('<12fH',*n,*tri.flatten(),0))
def run(folder,name,script):
    scad=folder/(name+'.scad');out=folder/(name+'.stl');scad.write_text(script)
    r=subprocess.run(['openscad','--hardwarnings','--export-format','binstl','-o',str(out),str(scad)],
                     stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True)
    ok='Current top level object is empty' in r.stdout and not any(x in r.stdout for x in ('ERROR:','WARNING:')) and not out.exists()
    return {'test':name,'empty_intersection':ok,'result':'PASS' if ok else 'FAIL','detail':r.stdout.strip().splitlines()[-1]}
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('original_3mf',type=pathlib.Path);args=ap.parse_args()
    tri,lo,hi=mesh_from_original(args.original_3mf)
    with tempfile.TemporaryDirectory() as d:
        tmp=pathlib.Path(d); ref=tmp/'reference.stl';stl(ref,tri)
        prefix=f'use <{ROOT}/cad/collector.scad>\n'
        rows=[run(tmp,'assembled_fit',prefix+f'intersection(){{import("{ref}");union(){{shell_all();inlet();moving_envelope();rear_guard();lid_rear();}}}}')]
        exported=ROOT/'models/inlet.stl'
        for lift,pull in [(0,0),(5,0),(15,0),(30,0),(40,0),(40,20),(40,50),(40,100)]:
            rows.append(run(tmp,f'inlet_lift_{lift}_pull_{pull}',
                f'intersection(){{import("{ref}");translate([{332-pull},0,{.65+lift}]) import("{exported}");}}'))
    print(json.dumps({'reference_bounds_mm':[lo,hi],'socket_center_mm':[408,32.5],
      'body_rear_mm':358,'chute_first_x_mm':360,'nominal_clearance_mm':2,'cases':rows,'pass':all(r['empty_intersection'] for r in rows),
      'limitations':'Nominal mesh alignment and sampled movements. No physical tolerance, airflow/waste or actual fit guarantee.'},indent=2))
    if not all(r['empty_intersection'] for r in rows):raise SystemExit(1)
