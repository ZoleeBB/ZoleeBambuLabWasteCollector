#!/usr/bin/env python3
"""Independent archive, meshes, P1S project/plate settings, bounds & counts.
Does not invoke Bambu Studio or simulate extrusion/support structures."""
import collections,json,math,pathlib,sys,zipfile,xml.etree.ElementTree as ET
import numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tests'))
from check_models import triangles,PARTS
NS={'m':'http://schemas.microsoft.com/3dmanufacturing/core/2015/02',
    'p':'http://schemas.microsoft.com/3dmanufacturing/production/2015/06'}
PROD='{'+NS['p']+'}'
def root(z,path):return ET.fromstring(z.read(path))
def meta(node):return {e.get('key'):e.get('value') for e in node.findall('metadata') if e.get('key')}
def intersects(a,b):
    return min(a[2],b[2])-max(a[0],b[0])>1e-4 and min(a[3],b[3])-max(a[1],b[1])>1e-4
def volume(t):return np.einsum('ij,ij->i',t[:,0],np.cross(t[:,1],t[:,2])).sum()/6
def audit(path):
    rows=[]; parts=collections.Counter()
    with zipfile.ZipFile(path) as z:
        assert z.testzip() is None
        files=set(z.namelist()); assert len(files)==len(z.namelist())
        assert not any(n.lower().endswith('.gcode') for n in files)
        # OPC relationships and production extension references must resolve.
        for n in files:
            if n.endswith('.rels'):
                for r in root(z,n):
                    assert r.get('Target').lstrip('/') in files,(n,r.attrib)
        cfg=json.loads(z.read('Metadata/project_settings.config'))
        assert cfg['printer_model']=='Bambu Lab P1S' and cfg['printer_settings_id']=='Bambu Lab P1S 0.4 nozzle'
        assert cfg['nozzle_diameter']==['0.4'] and cfg['filament_type']==['PETG'] and len(cfg['filament_settings_id'])==1
        assert cfg['printable_area']==['0x0','256x0','256x256','0x256'] and cfg['enable_prime_tower']=='0'
        assert cfg['curr_bed_type']=='Textured PEI Plate' and cfg['print_sequence']=='by layer'
        assert float(cfg['filament_max_volumetric_speed'][0])<=9
        m=root(z,'3D/3dmodel.model'); cs=root(z,'Metadata/model_settings.config')
        data={}; build=collections.defaultdict(list); seen=set()
        cobj={int(o.get('id')):o for o in cs.findall('object')}
        for o in m.findall('m:resources/m:object',NS):
            oid=int(o.get('id')); comp=o.find('m:components/m:component',NS)
            assert comp is not None
            obj_path=comp.get(PROD+'path').lstrip('/')
            sid=int(comp.get('objectid')); mesh=root(z,obj_path).find(f"m:resources/m:object[@id='{sid}']/m:mesh",NS)
            assert mesh is not None
            v=np.array([[float(v.get(k)) for k in ('x','y','z')] for v in mesh.findall('m:vertices/m:vertex',NS)])
            f=np.array([[int(t.get(k)) for k in ('v1','v2','v3')] for t in mesh.findall('m:triangles/m:triangle',NS)])
            assert np.isfinite(v).all() and f.min()>=0 and f.max()<len(v)
            t=v[f]; area=np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)/2
            assert np.all(area>0)
            edges=collections.Counter(tuple(sorted((int(a),int(b)))) for face in f for a,b in zip(face,np.roll(face,-1)))
            assert all(x==2 for x in edges.values())
            ob=cobj[oid]; pm=meta(ob.find('part')); cm=meta(ob)
            n=pm['source_file'].removesuffix('.stl'); old=triangles(ROOT/'models'/f'{n}.stl')
            assert len(old)==len(t) and abs(volume(t)-volume(old))<=max(0.005,abs(volume(old))*1e-5),(n,volume(t),volume(old))
            assert cm['extruder']=='1' and int(cm['wall_loops'])>=4
            height=cm.get('layer_height',cfg['layer_height'])
            assert height in ('0.16','0.2')
            if n in ('link','pin_cap','sprocket','gear_axle','gear_motor','shaft_collar'):
                assert cm['sparse_infill_density']=='100%' and cm['enable_support']=='0'
                assert height=='0.16'
            if n=='link':assert cm['infill_direction']=='90' and int(cm['wall_loops'])==5
            if n.startswith('deck_') or n in ('inlet','motor_mount') or n.startswith('shell_'):assert cm['enable_support']=='1'
            # Data are centered, transformed into the bottom position per instance.
            data[oid]=(n,v,area,cm)
        for it in m.findall('m:build/m:item',NS):
            oid=int(it.get('objectid')); tr=np.array(list(map(float,it.get('transform').split())))
            assert oid in data and len(tr)==12 and np.allclose(tr[:9],np.eye(3).reshape(-1))
            assert it.get('printable')=='1';build[oid].append(tr[9:])
        plates=cs.findall('plate');cols=math.ceil(math.sqrt(len(plates)))
        assert len(plates)==len(cfg['wipe_tower_x'])==len(cfg['wipe_tower_y'])
        for i,p in enumerate(plates):
            d=meta(p); assert int(d['plater_id'])==i+1 and d['filament_maps']=='1'
            for key in ('thumbnail_file','thumbnail_no_light_file','top_file'):assert d[key] in files
            ox=(i%cols)*307.2;oy=-(i//cols)*307.2
            bounds=[]; pc=collections.Counter(); heights=set()
            for item in p.findall('model_instance'):
                inst=meta(item);oid=int(inst['object_id']);ii=int(inst['instance_id']);assert (oid,ii) not in seen;seen.add((oid,ii))
                n,v,area,cm=data[oid]; tr=build[oid][ii]; heights.add(cm.get('layer_height',cfg['layer_height']))
                v=v+tr-np.array([ox,oy,0]);lo=v.min(0);hi=v.max(0)
                assert abs(lo[2])<1e-4 and hi[2]<256,(n,lo,hi)
                margin=float(cm['brim_width'])
                if cm['enable_support']=='1' and not n.startswith('shell_'):margin+=4
                b=(lo[0]-margin,lo[1]-margin,hi[0]+margin,hi[1]+margin)
                assert min(b[:2])>=2-1e-4 and max(b[2:])<=254.01+1e-4,(path,n,b)
                assert not intersects(b,(0,0,18,28))
                assert not any(intersects(b,b2) for b2 in bounds)
                bounds.append(b);pc[n]+=1;parts[n]+=1
            assert len(heights)==1,(path,i,heights)
            rows.append({'plate':i+1,'name':d['plater_name'],'layer_height':next(iter(heights)),'instances':sum(pc.values()),'parts':dict(pc),'pass':True})
        assert seen=={(oid,i) for oid,ar in build.items() for i in range(len(ar))}
        return {'file':path.name,'printer':cfg['printer_model'],'nozzle':cfg['nozzle_diameter'][0],
                'material':cfg['filament_type'][0],'layer_height':cfg['layer_height'],'objects':sum(parts.values()),
                'unique_meshes':len(data),'plates':rows,'pass':True},parts
if __name__=='__main__':
    paths=sorted((ROOT/'models/bambu').glob('*.3mf'));assert len(paths)==5
    allrows=[]; total=collections.Counter(); combined=None; per_part_reference={}
    for path in paths:
        r,c=audit(path);allrows.append(r)
        if 'Teljes_gyujto' in path.name:
            assert c==collections.Counter(PARTS)
            assert len(r['plates'])==18 and r['plates'][0]['parts']=={'inlet':1,'motor_mount':1}
            assert r['plates'][-1]['parts']=={'front_diverter':1}
            combined=r
        elif '00_Proba' not in path.name:
            total.update(c)
            with zipfile.ZipFile(path) as z:
                cfg=json.loads(z.read('Metadata/project_settings.config'))
                for o in root(z,'Metadata/model_settings.config').findall('object'):
                    n=meta(o.find('part'))['source_file'].removesuffix('.stl'); opts=meta(o)
                    per_part_reference[n]={k:v for k,v in opts.items() if k not in ('name','extruder')}
                    per_part_reference[n].update({k:cfg[k] for k in ('layer_height','top_shell_layers','bottom_shell_layers','top_shell_thickness','bottom_shell_thickness')})
        print(f"PASS {path.name}: {len(r['plates'])} plates, {r['objects']} instances",file=sys.stderr)
    assert total==collections.Counter(PARTS),(total,PARTS)
    assert combined is not None
    with zipfile.ZipFile(ROOT/'models/bambu'/combined['file']) as z:
        cfg=json.loads(z.read('Metadata/project_settings.config'))
        assert cfg['layer_height']=='0.16' and len(cfg['wipe_tower_x'])==18
        for o in root(z,'Metadata/model_settings.config').findall('object'):
            n=meta(o.find('part'))['source_file'].removesuffix('.stl'); overrides=meta(o)
            assert n in per_part_reference
            for k,v in per_part_reference[n].items():
                assert overrides.get(k)==v,(n,k,overrides.get(k),v)
    print(json.dumps({'status':'PASS','projects':allrows,'production_counts':dict(total),'combined_counts':dict(total),'combined_parameters_match_split_projects':True,
        'limitations':'ZIP/XML/mesh/settings/bounds/count validation only; not a Bambu Studio slice or physical print.'},indent=2,ensure_ascii=False))
