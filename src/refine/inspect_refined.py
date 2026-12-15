"""独立重开检查，覆盖场景引用、真实视点与地面/头部探针。"""
from pathlib import Path
import sys,json,bpy,hashlib
from mathutils import Vector as V
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import BASE,FINAL,AUDITS,write_json,base_hash,SHA256
from floor import audit
p=Path(bpy.data.filepath).resolve()
assert p in (FINAL.resolve(),(AUDITS/'candidate.blend').resolve()) and bpy.app.background
assert base_hash()==SHA256
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get()
dg.update()
cams=sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda o:o.name)
meshes=[o for o in s.objects if o.type=='MESH']
maps={im.name:(im.packed_file.size if im.packed_file else 0) for im in bpy.data.images if im.source=='FILE' and im.users}
invalid_meshes=[o.name for o in meshes if not o.data.polygons or not o.data.materials]
assert not invalid_meshes and not bpy.data.libraries and all(v>0 for v in maps.values()),invalid_meshes
assert len(maps)>=41 and s.camera.name.startswith('01') and s.unit_settings.scale_length==1 and len(cams)==13
d={'file':p.name,'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest().upper(),'base_sha256':SHA256,
   'bytes':p.stat().st_size,'blender':bpy.app.version_string,'counts':Counter(o.type for o in s.objects),'materials':len([m for m in bpy.data.materials if m.users]),
   'maps':maps,'dependent_libraries':list(bpy.data.libraries.keys()),'mesh_errors':invalid_meshes,
   'evaluated_triangles':sum(sum(len(f.vertices)-2 for f in o.evaluated_get(dg).data.polygons) for o in meshes),'viewport':[],'views':{}}
for a in bpy.data.screens['Layout'].areas:
    if a.type!='VIEW_3D':continue
    sp=a.spaces.active;rv=sp.region_3d
    eye=rv.view_location+rv.view_rotation@V((0,0,rv.view_distance))
    d['viewport'].append({'mode':rv.view_perspective,'type':sp.shading.type,'color_type':sp.shading.color_type,'eye_m':list(eye)})
    assert rv.view_perspective=='PERSP' and abs(eye.z-1.553)<.0017
for cam in cams:
    loc=cam.matrix_world.translation; quat=cam.matrix_world.to_quaternion(); hits=[]
    for i,j in [(i,j) for i in (-1,0,1) for j in (-1,0,1)]:
        hit,p0,_,_,o,_=s.ray_cast(dg,loc,quat@V((.363*i,.242*j,-1)).normalized(),distance=120)
        hits.append([(p0-loc).length,o.name] if hit else [120.,'open sky'])
    d['views'][cam.name]={'height_m':round(loc.z,4),'center_hit':hits[4],'closest':min(hits),'clip_start_m':cam.data.clip_start}
    assert min(hits)[0]>cam.data.clip_start+.035,(cam.name,min(hits))
passage=[];fail=[];headroom=[]
for i in range(61):
    t=i/60
    y=-2.181+2.598*t
    x=-.33+.765*min(1.,t/.617)
    for j in range(11):
        u=x+.22*(j-5)/5
        o0=V((u,y,1.77)); down=V((0,0,-1))
        yes,p0,normal,idx,o,mat=s.ray_cast(dg,o0,down,distance=2.4)
        if not yes:fail.append((u,y,'no floor'));continue
        if p0.z>.09:fail.append((u,y,p0.z,o.name))
        passage.append((p0.z,u,y,o.name))
        up=s.ray_cast(dg,o0,-down,distance=1.4)
        if up[0]:headroom.append(up[1].z)
d['aisle']={'width_m':.44,'samples':len(passage),'lowest_hit':min(passage),'highest_hit':max(passage),
   'min_headroom_m':round(min(headroom),3),'obstructions_over_90mm':fail[:20]}
d['floor_mesh_audit']=audit()
write_json(AUDITS/('verification-candidate.json' if p.stem=='candidate' else 'verification.json'),d)
assert not fail and len(passage)==671 and min(headroom)>1.9,d['aisle']
print('REFINED REOPEN VERIFIED',d['counts'],'Maps',len(maps),'Triangles',d['evaluated_triangles'],'clear eye cameras',len(d['views']),'floor',d['floor_mesh_audit'],'aisle',d['aisle'],flush=True)
