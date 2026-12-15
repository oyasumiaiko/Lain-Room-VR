"""在独立进程重开，检查同一几何的两套灯、首人称净空、素材、渲染引擎。"""
from pathlib import Path
import sys,bpy,json,math
from collections import Counter
from mathutils import Vector as V
sys.path.insert(0,str(Path(__file__).resolve().parent))
from atelier import FINAL,CHECKS,BOUND,sha
from direction import NIGHT,BACKLIT,activate
p=Path(bpy.data.filepath).resolve()
assert p in (FINAL.resolve(),(CHECKS/'candidate.blend').resolve())
assert bpy.app.background and {s.name for s in bpy.data.scenes}=={NIGHT,BACKLIT}
assert all(sha(q)==v for q,v in BOUND.items())
assert not bpy.data.libraries
assert all(i.packed_file for i in bpy.data.images if i.users and i.source in ('FILE','GENERATED'))
n,w=bpy.data.scenes[NIGHT],bpy.data.scenes[BACKLIT]
shared={o for o in n.objects if o.type=='MESH'}&{o for o in w.objects if o.type=='MESH'}
assert len(shared)>=1000,(len(shared),'expected substantial shared set')
assert bpy.context.scene==n
r={'file':p.name,'sha256':sha(p),'previous_files':{q.name:sha(q) for q in BOUND},'shared_mesh_objects':len(shared),
   'blender':bpy.app.version_string,'packed_images':{i.name:i.packed_file.size for i in bpy.data.images if i.packed_file and i.users},
   'scene_selection':n.name,'scenes':{},'free_viewports':[]}
for a in bpy.data.screens['Layout'].areas:
    if a.type=='VIEW_3D':
        sp=a.spaces.active;rv=sp.region_3d
        p0=rv.view_location+rv.view_rotation@V((0,0,rv.view_distance))
        assert rv.view_perspective=='PERSP' and sp.shading.type=='MATERIAL' and sp.shading.use_scene_world and sp.shading.use_scene_lights
        r['free_viewports'].append({'perspective':rv.view_perspective,'preview':sp.shading.type,'eye_m':[round(x,4) for x in p0]})
assert r['free_viewports']
for s in (n,w):
    activate(s)
    assert s.render.engine=='BLENDER_EEVEE'
    dg=bpy.context.evaluated_depsgraph_get();dg.update()
    statistics={'count_by_type':dict(Counter(o.type for o in s.objects)),'cameras':{}}
    for cam in sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda o:o.name):
        loc=cam.matrix_world.translation;rot=cam.matrix_world.to_quaternion()
        hits=[]
        for k,q in [(i,j) for i in (-1,0,1) for j in (-1,0,1)]:
            v=rot@V((k*.37,q*.263,-1.)).normalized()
            x=s.ray_cast(dg,loc,v,distance=45.)
            hits.append(((x[1]-loc).length,x[4].name) if x[0] else (45.,'open sky'))
        assert min(hits)[0]>cam.data.clip_start+.032,(cam.name,min(hits))
        statistics['cameras'][cam.name]={'z_eye':round(loc.z,4),'first_center_hit':hits[4],'closest_hit':min(hits),'lens_mm':cam.data.lens}
    floor=[];ceiling=[];obstacles=[]
    for j in range(61):
        t=j/60;y=-2.165+2.765*t;x=-.27+.55*min(t/.95,1.)
        for i in range(11):
            xx=x-.22+.044*i
            q=V((xx,y,1.74));res=s.ray_cast(dg,q,V((0,0,-1)),distance=1.89)
            if not res[0] or res[1].z>.09:obstacles.append((round(xx,3),round(y,3),res[4].name if res[0] else 'no floor'))
            else:floor.append(res[1].z)
            up=s.ray_cast(dg,q,V((0,0,1)),distance=1.3)
            if up[0]:ceiling.append(up[1].z)
    statistics['aisle']={'geometric_samples':len(floor),'width_m':.44,'highest_point_m':max(floor),'clear_height_m':min(ceiling),'issues':obstacles}
    assert not obstacles and len(floor)==671 and min(ceiling)>1.97,(s.name,obstacles[:10],min(ceiling))
    if s.compositing_node_group:
        passnodes=[o for o in s.compositing_node_group.nodes if o.bl_idname=='CompositorNodeRLayers']
        assert len(passnodes)==1 and passnodes[0].scene==s,(s.name,passnodes)
    r['scenes'][s.name]=statistics
    print('VERIFIED ANIMATION',s.name,statistics['count_by_type'],statistics['aisle'],flush=True)
activate(n)
report=CHECKS/('candidate-verification.json' if p.name=='candidate.blend' else 'verification.json')
report.write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf8')
print('REOPEN VERIFIED:',p.name,'shared mesh count',len(shared),'packed',len(r['packed_images']),r['sha256'],flush=True)
