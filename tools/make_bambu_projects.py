#!/usr/bin/env python3
"""Original unsliced Bambu Studio 3MF projects, P1S 0.4 mm, Generic PETG.
Run from anywhere. Geometry is from the repo STL exports, not the old chute.
No generated g-code. Validate with tests/check_bambu_projects.py and Bambu Studio.
"""
import collections, io, json, math, pathlib, sys, uuid, zipfile
import xml.etree.ElementTree as ET
import numpy as np
from PIL import Image, ImageDraw
ROOT=pathlib.Path(__file__).resolve().parents[1]
OUT=ROOT/'models'/'bambu'
OUT.mkdir(exist_ok=True)
sys.path.insert(0,str(ROOT/'tests'))
from check_models import triangles, PARTS
NS='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
PROD='http://schemas.microsoft.com/3dmanufacturing/production/2015/06'
REL='http://schemas.openxmlformats.org/package/2006/relationships'
CT='http://schemas.openxmlformats.org/package/2006/content-types'
ET.register_namespace('',NS);ET.register_namespace('p',PROD)
N=lambda n:'{'+NS+'}'+n
U=lambda label:str(uuid.uuid5(uuid.NAMESPACE_URL,'ZoleeBambuWasteCollector/P0/'+label))
IDMAT='1 0 0 0 0 1 0 0 0 0 1 0 0 0 0 1'
TRANS='1 0 0 0 1 0 0 0 1'
def xml(x):return ET.tostring(x,encoding='utf-8',xml_declaration=True)
def e(p,n,**kw):return ET.SubElement(p,n,{k:str(v) for k,v in kw.items()})
def meta(p,key,value):return e(p,'metadata',key=key,value=value)
def model_root():
    return ET.Element(N('model'),{'unit':'millimeter','xml:lang':'hu-HU',
        'xmlns:BambuStudio':'http://schemas.bambulab.com/package/2021','requiredextensions':'p'})
def md(root,name,value):e(root,N('metadata'),name=name).text=value
def rx(a):
    t=math.radians(a); c,s=math.cos(t),math.sin(t)
    return np.array([[1,0,0],[0,c,-s],[0,s,c]])
def ry(a):
    t=math.radians(a); c,s=math.cos(t),math.sin(t)
    return np.array([[c,0,s],[0,1,0],[-s,0,c]])
def rz(a):
    t=math.radians(a); c,s=math.cos(t),math.sin(t)
    return np.array([[c,-s,0],[s,c,0],[0,0,1]])
def mat_for(name):
    if name in ['lid_front','lid_rear']:return rx(180)
    if name.startswith('skirt_left'):return rz(90)@rx(90) # y-min mounting face on plate
    if name.startswith('skirt_right'):return rz(90)@rx(-90) # y-max mounting face on plate
    if name=='motor_mount':return rx(-90) # motor mounting face on plate: shaft hole vertical
    if name=='rear_guard':return ry(math.degrees(math.atan2(41.8-32.45,355-331.5)))
    return np.eye(3)
LABELS={
 'link':'Lánctag – kopófelület lefelé','pin_cap':'Csapzáró dugó','sprocket':'Lánckerék',
 'shaft_collar':'Tengelygallér','gear_motor':'Motor fogaskerék','gear_axle':'Tengely fogaskerék',
 'bearing_carrier':'Csapágyhordozó','motor_mount':'Motortartó – motorlap lefelé',
 'inlet':'Csúszdacsatlakozó és szenzorfészek','shell_front':'Tartály első héj','shell_rear':'Tartály hátsó héj',
 'splice_key':'Héj illesztőkulcs','deck_front':'Szalagtámasz elöl','deck_rear':'Szalagtámasz hátul',
 'skirt_left_front':'Bal perem elöl','skirt_left_rear':'Bal perem hátul',
 'skirt_right_front':'Jobb perem elöl','skirt_right_rear':'Jobb perem hátul','bridge':'Elülső gát híd',
 'wiper_clamp':'Lehúzóél szorítóléc','rear_guard':'Hátsó védőgát','cover_drive':'Hajtásfedél',
 'cover_idler':'Hátsó szervizfedél','cover_electronics':'Elektronikai fedél','pcb_tray':'NYÁK-tartó',
 'xiao_holder':'XIAO-tartó','lid_front':'Első tető – külső oldal lefelé','lid_rear':'Hátsó tető – külső oldal lefelé',
 'pin_service_cover':'Csapszerviz-fedél','front_diverter':'OPCIONÁLIS hulladékterelő'}
def part_opts(name):
    # density, perimeters, external brim, support strategy, infill direction.
    if name=='link': return ('100%',5,3,'none',90)
    if name=='pin_cap': return ('100%',4,1.2,'none',45)
    if name in ('sprocket','gear_axle','gear_motor','shaft_collar'):return ('100%',5,2,'none',45)
    if name=='bearing_carrier':return ('65%',5,2,'none',45)
    if name=='motor_mount':return ('65%',5,3,'normal',45)
    if name=='inlet':return ('40%',4,5,'normal',45)
    if name.startswith('shell_'):return ('25%',4,5,'tree',45)
    if name.startswith('lid_'):return ('25%',4,4,'none',45)
    if name.startswith('deck_'):return ('35%',4,4,'normal',90)
    if name.startswith('skirt_'):return ('100%',4,2,'none',90)
    if name in ('splice_key','bridge','wiper_clamp','rear_guard'):return ('60%',4,2,'none',90 if name in ('bridge','wiper_clamp','rear_guard') else 0)
    if name=='front_diverter':return ('15%',4,3,'none',45)
    if name in ('xiao_holder','pcb_tray','pin_service_cover'):return ('45%',4,2,'none',45)
    return ('25%',4,2,'none',45)
G={}
for name in LABELS:
    a=triangles(ROOT/'models'/f'{name}.stl') @ mat_for(name).T
    # Round off near-zero rotation noise only; keep original float precision.
    a[np.abs(a)<1e-8]=0
    lo=a.reshape(-1,3).min(0); hi=a.reshape(-1,3).max(0)
    a-=lo
    G[name]={'a':a,'d':hi-lo}
def box(n,x,y):return (n,float(x),float(y))
def plate(name,*items):return {'name':name,'items':list(items)}
def link_plate(i,count):
    # Nine complete links & nine caps; each link is replaceable.
    return plate(f'Lánctag {i}/7 – {count} db + {count} dugó',*[box('link',22+25*j,43) for j in range(count)],
                 *[box('pin_cap',27+25*j,17) for j in range(count)])
probe=[
 plate('Próba 1 – szalag és hajtás',
       *[box('link',20+25*i,43) for i in range(3)],
       box('sprocket',103,39),box('sprocket',135,39),
       box('gear_motor',103,74),box('gear_axle',143,74),
       box('bearing_carrier',103,117),box('shaft_collar',151,117),
       box('xiao_holder',104,159),
       *[box('pin_cap',104+(i%4)*19,203+(i//4)*17) for i in range(8)]),
 plate('Próba 2 – csúszda és motortartó',box('inlet',28,69),box('motor_mount',162,91))
]
body=[
 plate('01 – Első tartályhéj',box('shell_front',25,18)),
 plate('02 – Hátsó tartályhéj',box('shell_rear',29,18)),
 plate('03 – Első tető és 4 illesztőkulcs',box('lid_front',22,60),*[box('splice_key',27+52*i,34) for i in range(4)]),
 plate('04 – Hátsó tető',box('lid_rear',27,36)),
 plate('05 – Első belső szalagtámasz',box('deck_front',41,37)),
 plate('06 – Hátsó belső szalagtámasz',box('deck_rear',41,37)),
 plate('07 – Elülső gát, oldalperemek és hátsó gát',
       box('skirt_left_front',22,36),box('skirt_left_rear',43,36),
       box('skirt_right_front',64,36),box('skirt_right_rear',85,36),
       box('bridge',107,33),box('wiper_clamp',167,37),box('rear_guard',188,45)),
 plate('08 – Szervizfedelek és elektronikai tartók',
       box('cover_electronics',20,35),box('pcb_tray',143,35),
       box('cover_drive',20,133),box('cover_idler',110,133),
       box('pin_service_cover',174,133),box('xiao_holder',208,133))
]
drive=[link_plate(i,9 if i<7 else 8) for i in range(1,8)]+[
 plate('08 – Fogaskerekek, lánckerekek, csapágyhordozók',
       *[box('sprocket',20+35*i,40) for i in range(6)],
       *[box('bearing_carrier',22+54*i,83) for i in range(4)],
       box('gear_motor',22,136),box('gear_axle',68,136),box('shaft_collar',114,136)),
 plate('09 – Csúszdacsatlakozó és motortartó',box('inlet',28,69),box('motor_mount',162,91))
]
optional=[plate('Opcionális – csak a hulladékteszt után',box('front_diverter',108,93))]
PROJECTS=[
 ('P0_00_Proba_P1S_PETG.3mf',probe,0.16,'precise'),
 ('P0_01_Tartaly_P1S_PETG.3mf',body,0.20,'body'),
 ('P0_02_Futoszalag_P1S_PETG.3mf',drive,0.16,'precise'),
 ('P0_03_Opcionalis_terelo_P1S_PETG.3mf',optional,0.20,'body')]
# The complete production project (no duplicate test pieces). Start with the
# inlet/motor mount so fit may be tested before committing to the large shells.
# Each individual plate has a uniform object layer height.
COMBINED_NAME='P0_3_Teljes_gyujto_P1S_PETG.3mf'
combined_order=[drive[-1]]+drive[:-1]+body+optional
combined=[]
for i,p in enumerate(combined_order,1):
    label=p['name']
    if label[:2].isdigit() and label[2:5]==' – ':label=label[5:]
    combined.append(plate(f'{i:02d} – {label}',*p['items']))
COMBINED=(COMBINED_NAME,combined,0.16,'mixed')
PRECISE_PARTS={n for p in drive for n,_,_ in p['items']}
def effective_layer(n,layer,group):
    return (0.16 if n in PRECISE_PARTS else 0.20) if group=='mixed' else layer
def overlaps(a,b):
    return min(a[2],b[2])-max(a[0],b[0])>1e-5 and min(a[3],b[3])-max(a[1],b[1])>1e-5
def padded(n,x,y):
    # Actual brim plus support allowance 4 mm for objects supported in multiple directions.
    d=G[n]['d']; opts=part_opts(n); margin=opts[2]+(4 if opts[3]!='none' and not n.startswith('shell_') else 0)
    return (x-margin,y-margin,x+d[0]+margin,y+d[1]+margin)
def validate_layout(plates):
    for p in plates:
        bounds=[]
        for n,x,y in p['items']:
            b=padded(n,x,y); d=G[n]['d']
            assert b[0]>=2 and b[1]>=2 and b[2]<=254.01 and b[3]<=254.01 and d[2]<=255,(p['name'],n,b)
            assert not overlaps(b,(0,0,18,28)),(p['name'],n,'P1S exclusion')
            for n2,b2 in bounds:assert not overlaps(b,b2),(p['name'],n,n2,b,b2)
            bounds.append((n,b))
def png(im):b=io.BytesIO();im.save(b,format='PNG');return b.getvalue()
def preview(p,size=512):
    im=Image.new('RGB',(size,size),'#f4f4f5'); dr=ImageDraw.Draw(im)
    sc=size/256
    for v in range(0,257,16):
        dr.line((v*sc,0,v*sc,size),fill='#e2e4e6')
        dr.line((0,size-v*sc,size,size-v*sc),fill='#e2e4e6')
    dr.rectangle((0,size-28*sc,18*sc,size),fill='#f1c6a9')
    for n,x,y in p['items']:
        a=G[n]['a']+np.array([x,y,0.0])
        # Projection directly from the oriented mesh, drawn low z to high z.
        for f in a[np.argsort(a[:,:,2].mean(1))]:
            normal=np.cross(f[1]-f[0],f[2]-f[0])
            nz=normal[2]/max(np.linalg.norm(normal),1e-12)
            if nz<=1e-7: continue
            h=int(95+65*nz); c=(h-25,h+3,h+12)
            dr.polygon([(float(q[0]*sc),float(size-q[1]*sc)) for q in f],fill=c)
    return im
def profile(layer,group,nplates):
    a=json.loads((ROOT/'tools/p1s_petg_base.json').read_text())
    # Values from Generic PETG, reduce speed to protect bond quality and accurate fits.
    # BambuStudio process has two direct-drive variant fields; keep both correctly sized.
    precise=group in ('precise','mixed')
    changes={'layer_height':str(layer),'initial_layer_print_height':'0.2',
        'wall_loops':'5' if precise else '4','top_shell_layers':'6' if precise else '5',
        'bottom_shell_layers':'6' if precise else '5','top_shell_thickness':'0.96' if precise else '1',
        'bottom_shell_thickness':'0.96' if precise else '1','sparse_infill_density':'65%' if precise else '25%',
        'sparse_infill_pattern':'gyroid','internal_solid_infill_pattern':'monotonic','top_surface_pattern':'monotonicline',
        'seam_position':'aligned','wall_generator':'arachne','elefant_foot_compensation':'0.10',
        'brim_type':'outer_only','brim_width':'2','brim_object_gap':'0.1',
        'initial_layer_speed':['22','22'],'initial_layer_infill_speed':['30','30'],
        'outer_wall_speed':['35','35'] if precise else ['45','45'],'inner_wall_speed':['55','55'] if precise else ['75','75'],
        'sparse_infill_speed':['65','65'] if precise else ['90','90'],'internal_solid_infill_speed':['55','55'] if precise else ['70','70'],
        'top_surface_speed':['35','35'] if precise else ['45','45'],'bridge_speed':['25','25'],
        'gap_infill_speed':['45','45'],'support_speed':['60','60'],'support_interface_speed':['35','35'],
        'default_acceleration':['3500','3500'],'inner_wall_acceleration':['2500','2500'],
        'outer_wall_acceleration':['1500','1500'],'top_surface_acceleration':['1500','1500'],
        'travel_acceleration':['6000','6000'],'initial_layer_acceleration':['500','500'],
        'enable_support':'0','support_type':'normal(auto)','support_on_build_plate_only':'1',
        'support_threshold_angle':'30','support_top_z_distance':'0.24' if precise else '0.2',
        'support_bottom_z_distance':'0.24' if precise else '0.2','support_object_xy_distance':'0.4',
        'support_base_pattern_spacing':'2.8','support_interface_top_layers':'2','support_interface_bottom_layers':'2',
        'support_interface_spacing':'0.5','support_remove_small_overhang':'1',
        'print_settings_id':'0.16mm Optimal @BBL X1C' if precise else '0.20mm Standard @BBL X1C',
        'enable_prime_tower':'0','timelapse_type':'0','print_sequence':'by layer',
        'wipe_tower_x':['40']*nplates,'wipe_tower_y':['200']*nplates}
    a.update(changes)
    a['different_settings_to_system']=[';'.join(sorted(k for k in changes if k not in ('print_settings_id','wipe_tower_x','wipe_tower_y'))),
        'filament_max_volumetric_speed;filament_colour', '']
    return a
def obj_options(n,layer,group):
    layer=effective_layer(n,layer,group)
    density,walls,brim,support,angle=part_opts(n)
    cfg={'name':LABELS[n],'extruder':'1','wall_loops':str(walls),'sparse_infill_density':density,
         'sparse_infill_pattern':'alignedrectilinear' if density=='100%' else 'gyroid',
         'infill_direction':str(angle),'brim_type':'outer_only','brim_width':str(brim),
         'enable_support':'0' if support=='none' else '1'}
    if group=='mixed':
        # Set the layer height on each object (Bambu Studio Object process
        # settings). Keep a conservative global 0.16 profile as fallback;
        # use 1 mm nominal solid skin on larger structural components.
        precise=layer==0.16
        cfg.update({'layer_height':str(layer),
                    'top_shell_layers':'6' if precise else '5',
                    'bottom_shell_layers':'6' if precise else '5',
                    'top_shell_thickness':'0.96' if precise else '1',
                    'bottom_shell_thickness':'0.96' if precise else '1'})
    if support!='none':
        cfg.update({'support_type':'tree(auto)' if support=='tree' else 'normal(auto)',
                    'support_on_build_plate_only':'1','support_threshold_angle':'30',
                    'support_critical_regions_only':'0','support_object_xy_distance':'0.4',
                    'support_top_z_distance':'0.24' if layer==0.16 else '0.2',
                    'support_bottom_z_distance':'0.24' if layer==0.16 else '0.2'})
    return cfg
def gen(filename,plates,layer,group):
    validate_layout(plates); counts=collections.Counter(n for p in plates for n,_,_ in p['items'])
    root=model_root(); md(root,'Application','BambuStudio-02.09.02.65')
    md(root,'BambuStudio:3mfVersion','1');md(root,'Title',filename[:-4])
    md(root,'Description','Zolee Bambu Lab Waste Collector P0.3 – 120 mm housing, 1.5 mm silicone wiper; unsliced original project; generated for P1S 0.4 mm / Generic PETG.')
    res=e(root,N('resources')); build=e(root,N('build'),**{'{'+PROD+'}UUID':U(filename+'/build')})
    config=ET.Element('config')
    relations=ET.Element('Relationships',{'xmlns':REL})
    object_ids={}
    allfiles={}
    for i,n in enumerate(counts,1):
        a=G[n]['a']; d=G[n]['d']; v,idx=np.unique(a.reshape(-1,3),axis=0,return_inverse=True)
        v-=d/2
        # Wrapper object with a native production-extension part reference.
        oid,partid=i*2,i*2-1; object_ids[n]=oid
        path=f'/3D/Objects/object_{partid}.model'
        obj=e(res,N('object'),id=oid,type='model',**{'{'+PROD+'}UUID':U(filename+f'/obj/{n}')})
        cc=e(obj,N('components'))
        e(cc,N('component'),objectid=partid,transform=TRANS+' 0 0 0',
          **{'{'+PROD+'}path':path,'{'+PROD+'}UUID':U(filename+f'/component/{n}')})
        e(relations,'Relationship',Target=path,Id=f'rel-{i}',Type='http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel')
        sub=model_root();md(sub,'BambuStudio:3mfVersion','1')
        subres=e(sub,N('resources')); ob=e(subres,N('object'),id=partid,type='model',**{'{'+PROD+'}UUID':U(filename+f'/part/{n}')})
        mesh=e(ob,N('mesh'));vv=e(mesh,N('vertices'));ff=e(mesh,N('triangles'))
        for x,y,z in v:e(vv,N('vertex'),x=f'{x:.7f}',y=f'{y:.7f}',z=f'{z:.7f}')
        for f in idx.reshape(-1,3):e(ff,N('triangle'),v1=int(f[0]),v2=int(f[1]),v3=int(f[2]))
        allfiles[path.lstrip('/')]=xml(sub)
        ob=e(config,'object',id=oid)
        for k,val in obj_options(n,layer,group).items():meta(ob,k,val)
        e(ob,'metadata',face_count=len(a))
        part=e(ob,'part',id=partid,subtype='normal_part',uuid=U(filename+f'/configpart/{n}'))
        meta(part,'name',n+'.stl');meta(part,'matrix',IDMAT)
        meta(part,'source_file',n+'.stl');meta(part,'source_object_id','0');meta(part,'source_volume_id','0')
        e(part,'mesh_stat',face_count=len(a),edges_fixed=0,degenerate_facets=0,facets_removed=0,facets_reversed=0,backwards_edges=0)
    cols=math.ceil(math.sqrt(len(plates))); stride=256*1.2; instances=collections.Counter(); ident=0
    for pi,p in enumerate(plates):
        pn=pi+1; pl=e(config,'plate')
        for k,val in {'plater_id':pn,'plater_name':p['name'],'locked':'false','filament_map_mode':'Auto For Flush',
            'filament_maps':'1','filament_volume_maps':'0','thumbnail_file':f'Metadata/plate_{pn}.png',
            'thumbnail_no_light_file':f'Metadata/plate_no_light_{pn}.png','top_file':f'Metadata/top_{pn}.png'}.items():meta(pl,k,val)
        ox=(pi%cols)*stride; oy=-(pi//cols)*stride
        for n,x,y in p['items']:
            d=G[n]['d']; oid=object_ids[n]; ii=instances[n]; instances[n]+=1; ident+=1
            translation=(x+d[0]/2+ox,y+d[1]/2+oy,d[2]/2)
            e(build,N('item'),objectid=oid,transform=TRANS+' '+' '.join(f'{v:.7f}' for v in translation),
              printable=1,**{'{'+PROD+'}UUID':U(filename+f'/inst/{n}/{ii}')})
            inst=e(pl,'model_instance')
            meta(inst,'object_id',oid);meta(inst,'instance_id',ii);meta(inst,'identify_id',ident)
        im=preview(p)
        for k in [f'plate_{pn}',f'plate_no_light_{pn}',f'top_{pn}']:allfiles[f'Metadata/{k}.png']=png(im)
        allfiles[f'Metadata/plate_{pn}_small.png']=png(im.resize((128,128)))
    allfiles['3D/3dmodel.model']=xml(root)
    allfiles['3D/_rels/3dmodel.model.rels']=xml(relations)
    allfiles['Metadata/model_settings.config']=xml(config)
    allfiles['Metadata/project_settings.config']=json.dumps(profile(layer,group,len(plates)),indent=2,ensure_ascii=False).encode()
    si=ET.Element('config');header=e(si,'header');e(header,'header_item',key='X-BBL-Client-Type',value='slicer');e(header,'header_item',key='X-BBL-Client-Version',value='02.09.02.65')
    allfiles['Metadata/slice_info.config']=xml(si)
    allfiles['Metadata/filament_sequence.json']=json.dumps({f'plate_{i+1}':{'nozzle_sequence':[],'optimal_assignment':[],'sequence':[]} for i in range(len(plates))}).encode()
    types=ET.Element('Types',{'xmlns':CT})
    for ext,typ in [('rels','application/vnd.openxmlformats-package.relationships+xml'),('model','application/vnd.ms-package.3dmanufacturing-3dmodel+xml'),('png','image/png')]:e(types,'Default',Extension=ext,ContentType=typ)
    allfiles['[Content_Types].xml']=xml(types)
    rr=ET.Element('Relationships',{'xmlns':REL})
    e(rr,'Relationship',Target='/3D/3dmodel.model',Id='rel-1',Type='http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel')
    e(rr,'Relationship',Target='/Metadata/plate_1.png',Id='rel-2',Type='http://schemas.openxmlformats.org/package/2006/relationships/metadata/thumbnail')
    allfiles['_rels/.rels']=xml(rr)
    out=OUT/filename
    with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED,compresslevel=9) as z:
        for path,data in sorted(allfiles.items()):z.writestr(path,data)
    result={'file':filename,'layer_mm':layer,'plates':[{'name':p['name'],'objects':len(p['items']),'parts':dict(collections.Counter(n for n,_,_ in p['items'])),'layer_mm':effective_layer(p['items'][0][0],layer,group)} for p in plates],'total_instances':sum(counts.values()),'unique_parts':len(counts),'bytes':out.stat().st_size}
    print(json.dumps(result,ensure_ascii=False),flush=True)
    return result
if __name__=='__main__':
    expected=collections.Counter(PARTS)
    actual=collections.Counter(n for _,ps,_,_ in PROJECTS[1:] for p in ps for n,_,_ in p['items'])
    assert actual==expected,(actual-expected,expected-actual)
    assert collections.Counter(n for p in combined for n,_,_ in p['items'])==expected
    for p in combined:assert len({effective_layer(n,0.16,'mixed') for n,_,_ in p['items']})==1
    for filename,ps,_,_ in PROJECTS+[COMBINED]:validate_layout(ps)
    manifest=OUT/'plate_manifest.json'
    if '--combined-only' in sys.argv:
        result=[p for p in json.loads(manifest.read_text()) if p['file']!=COMBINED_NAME]
        result.append(gen(*COMBINED))
    else:
        result=[gen(*p) for p in PROJECTS+[COMBINED]]
    manifest.write_text(json.dumps(result,indent=2,ensure_ascii=False)+'\n')
