#!/usr/bin/env python3
"""Binary STL audit: closed oriented triangular shell, 1 connected component,
finite vertices, no degenerate triangles, 245mm print bounding box. Does not
certify FDM printability, structural strength or physical fit."""
import json, struct, pathlib, sys
from collections import Counter
import numpy as np
ROOT=pathlib.Path(__file__).resolve().parents[1]
PARTS={
 "link":62,"sprocket":6,"pin_cap":62,"shaft_collar":1,"gear_motor":1,"gear_axle":1,
 "bearing_carrier":4,"motor_mount":1,"inlet":1,"shell_front":1,"shell_rear":1,"splice_key":4,
 "deck_front":1,"deck_rear":1,"skirt_left_front":1,"skirt_left_rear":1,
 "skirt_right_front":1,"skirt_right_rear":1,"bridge":1,"wiper_clamp":1,"rear_guard":1,
 "cover_drive":1,"cover_idler":1,"cover_electronics":1,"pcb_tray":1,"xiao_holder":1,
 "lid_front":1,"lid_rear":1,"pin_service_cover":1,"front_diverter":1
}
def triangles(path):
 data=path.read_bytes()
 n=struct.unpack_from('<I',data,80)[0]
 assert len(data)==84+50*n, (path,len(data),n)
 fmt=np.dtype([('normal','<f4',(3,)),('points','<f4',(3,3)),('attribute','<u2')])
 return np.frombuffer(data,dtype=fmt,offset=84,count=n)['points'].astype(float)
def audit(path):
 a=triangles(path); assert len(a)>0
 assert np.isfinite(a).all()
 # Merge exactly identical binary STL vertices; do not weld unrelated surfaces.
 q=a.reshape(-1,3)
 v,idx=np.unique(q,axis=0,return_inverse=True)
 f=idx.reshape(-1,3)
 area=np.linalg.norm(np.cross(a[:,1]-a[:,0],a[:,2]-a[:,0]),axis=1)/2
 edges=Counter(); orient=Counter(); parent=list(range(len(v)))
 def find(x):
  while parent[x]!=x:
   parent[x]=parent[parent[x]]; x=parent[x]
  return x
 def union(x,y):
  x,y=find(x),find(y)
  if x!=y:parent[y]=x
 for face in f:
  for i,j in zip(face,np.roll(face,-1)):
   i,j=int(i),int(j)
   e=tuple(sorted((i,j)));edges[e]+=1;orient[e]+=1 if i<j else -1
   union(i,j)
 volume=float(np.einsum('ij,ij->i',a[:,0],np.cross(a[:,1],a[:,2])).sum()/6)
 extent=a.reshape(-1,3).ptp(axis=0) if np.__version__.startswith('1.') else np.ptp(a.reshape(-1,3),axis=0)
 lo=a.reshape(-1,3).min(0)
 comp=len({find(i) for i in range(len(v))})
 bad=sum(c!=2 for c in edges.values())
 bad_dir=sum(c!=0 for c in orient.values())
 deg=int(np.count_nonzero(area==0))
 # rounding can collapse extremely tiny triangles, but degeneracy still flagged
 ok=bool(np.all(extent<=245.001) and lo[2]>=-0.05 and volume>0 and comp==1 and bad==bad_dir==deg==0)
 return dict(part=path.stem,faces=len(a),extent_mm=[round(float(x),3) for x in extent],
             min_z_mm=round(float(lo[2]),4),volume_cm3=round(volume/1000,3),
             components=comp,nonmanifold_edges=bad,inconsistent_edges=bad_dir,degenerate_faces=deg,min_face_area_mm2=float(area.min()),pass_mesh=ok)
if __name__=="__main__":
 rows=[audit(ROOT/'models'/f'{p}.stl') for p in PARTS]
 for r in rows:r['qty']=PARTS[r['part']]
 print(json.dumps(rows,indent=2))
 failed=[r['part'] for r in rows if not r['pass_mesh']]
 print(f"Mesh checks: {len(rows)-len(failed)}/{len(rows)} passed; failures: {failed}",file=sys.stderr)
 print(f"100% solid volume estimate: {sum(r['volume_cm3']*r['qty'] for r in rows):.1f} cm3",file=sys.stderr)
 if failed:sys.exit(1)
