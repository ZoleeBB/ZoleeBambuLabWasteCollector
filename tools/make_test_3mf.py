#!/usr/bin/env python3
"""Generate a STANDARD 3MF with test pieces on one 256x256 P1S plate.
No vendor-specific slicer settings, no gcode. Slicer must set supports/material."""
import pathlib, sys, zipfile, xml.etree.ElementTree as ET
import numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tests'))
from check_models import triangles
NS='http://schemas.microsoft.com/3dmanufacturing/core/2015/02'
ET.register_namespace('',NS)
model=ET.Element('{'+NS+'}model',{'unit':'millimeter','xml:lang':'hu-HU'})
res=ET.SubElement(model,'{'+NS+'}resources')
build=ET.SubElement(model,'{'+NS+'}build')
def e(p,n,**a):return ET.SubElement(p,'{'+NS+'}'+n,{k:str(v) for k,v in a.items()})
ids={};bounds=[]
def add(name,x,y):
    if name not in ids:
        a=triangles(ROOT/'models'/f'{name}.stl')
        vertices,idx=np.unique(a.reshape(-1,3),axis=0,return_inverse=True)
        vertices-=vertices.min(0)
        dims=vertices.max(0)
        oid=len(ids)+1;ids[name]=(oid,dims)
        ob=e(res,'object',id=oid,type='model',name=name)
        mesh=e(ob,'mesh'); vv=e(mesh,'vertices'); ff=e(mesh,'triangles')
        for p in vertices:e(vv,'vertex',x=f'{p[0]:.7f}',y=f'{p[1]:.7f}',z=f'{p[2]:.7f}')
        for f in idx.reshape(-1,3):e(ff,'triangle',v1=f[0],v2=f[1],v3=f[2])
    oid,d=ids[name]
    b=(x,y,x+d[0],y+d[1])
    assert b[0]>=5 and b[1]>=5 and b[2]<=251 and b[3]<=251
    for other in bounds:
        assert b[2]+2<=other[0] or other[2]+2<=b[0] or b[3]+2<=other[1] or other[3]+2<=b[1],(name,b,other)
    bounds.append(b)
    e(build,'item',objectid=oid,transform=f'1 0 0 0 1 0 0 0 1 {x} {y} 0')
for x in [9,31,53]:add('link',x,9)
add('inlet',78,9); add('bearing_carrier',136,9)
add('sprocket',177,9);add('sprocket',205,9)
add('gear_motor',136,48);add('gear_axle',175,48)
add('motor_mount',136,89);add('shaft_collar',180,89)
for i in range(8):add('pin_cap',136+i*8,113)
add('xiao_holder',136,130)
out=ROOT/'models'/'P0_fit_test_P1S.3mf'
ct='<?xml version="1.0" encoding="UTF-8"?><Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types"><Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/><Default Extension="model" ContentType="application/vnd.ms-package.3dmanufacturing-3dmodel+xml"/></Types>'
rels='<?xml version="1.0" encoding="UTF-8"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Target="/3D/3dmodel.model" Id="rel0" Type="http://schemas.microsoft.com/3dmanufacturing/2013/01/3dmodel"/></Relationships>'
with zipfile.ZipFile(out,'w',zipfile.ZIP_DEFLATED) as z:
 z.writestr('[Content_Types].xml',ct);z.writestr('_rels/.rels',rels)
 z.writestr('3D/3dmodel.model',ET.tostring(model,encoding='utf-8',xml_declaration=True))
with zipfile.ZipFile(out) as z:
 assert z.testzip() is None
 root=ET.fromstring(z.read('3D/3dmodel.model'))
 assert len(root.findall('.//{*}item'))==len(bounds)
print(out, len(bounds),'objects, non-overlapping bounds, ZIP/XML verified')
