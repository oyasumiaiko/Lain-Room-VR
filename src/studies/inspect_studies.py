"""独立重开。校验每个场景实际关联的模型、相机、合成引用和步行净空。"""
from pathlib import Path
import bpy,sys,math,json
from mathutils import Vector as V
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parent))
from roomstudy import ROOT,REFINED,BASE_VERSION,REFINED_SHA,BASE_SHA,REGISTRY,CHECKS,OUTPUT,hashfile
F=Path(bpy.data.filepath).resolve()
assert F in (OUTPUT.resolve(),(CHECKS/'candidate.blend').resolve())
assert bpy.app.background and len(bpy.data.scenes)==len(REGISTRY)+1
assert (hashfile(REFINED),hashfile(BASE_VERSION))==(REFINED_SHA,BASE_SHA)
active=bpy.context.scene
assert active.name.startswith('02  /')
free_views=[]
for a in bpy.data.screens['Layout'].areas:
    if a.type=='VIEW_3D':
        q=a.spaces.active
        free_views.append({'mode':q.region_3d.view_perspective,'display':q.shading.type,'texture':q.shading.color_type})
assert free_views and all(q['mode']=='PERSP' for q in free_views)
res={'file':F.name,'sha256':hashfile(F),'active':active.name,'viewport':free_views,'scenes':{},'images':{},'foreign_libraries':list(bpy.data.libraries.keys())}
for i in bpy.data.images:
    if i.users and i.source=='FILE':
        assert i.packed_file and i.size[0]>0,(i.name,i.filepath)
        res['images'][i.name]=i.packed_file.size
assert not res['foreign_libraries']
for s in sorted(bpy.data.scenes,key=lambda z:z.name):
    bpy.context.window.scene=s
    dg=bpy.context.evaluated_depsgraph_get();dg.update()
    cam=s.camera
    assert cam is not None and cam.name in s.objects
    views={}
    cams=sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda x:x.name)
    assert cams and len(cams)>=2
    for c in cams:
        p=c.matrix_world.translation
        q=c.matrix_world.to_quaternion()
        hits=[]
        for i in (-1,0,1):
            for j in (-1,0,1):
                out=s.ray_cast(dg,p,q@V((.33*i,.22*j,-1)).normalized(),distance=70)
                hits.append([(out[1]-p).length,out[4].name] if out[0] else [70.,'sky'])
        views[c.name]={'center':hits[4],'nearest':min(hits),'height_m':round(p.z,3)}
        assert min(hits)[0]>c.data.clip_start+.029,('camera clipping in observation frustum',s.name,c.name,min(hits))
    tree=s.compositing_node_group
    comp=[n.scene.name if n.scene else None for n in tree.nodes if n.bl_idname=='CompositorNodeRLayers'] if tree else []
    assert all(n in (None,s.name) for n in comp),(s.name,comp)
    failures=[];hits0=[];head=[]
    for k in range(51):
        t=k/50.; x=-.33+.765*min(1.,t/.66); y=-2.181+2.414*t
        for i in range(11):
            u=x+.22*(i-5)/5.
            p0=V((u,y,1.77));u0=V((0,0,1));ray=s.ray_cast(dg,p0,-u0,distance=2.35)
            if not ray[0]:failures.append(('missing floor',u,y))
            else:
                z=ray[1].z;hits0.append(z)
                if z>.09:failures.append((ray[4].name,round(z,4),round(u,4),round(y,4)))
            r=s.ray_cast(dg,p0,u0,distance=2)
            if r[0]:head.append(r[1].z)
    candidates={c.name:len(c.objects) for c in s.collection.children
                if 'Derived from' not in c and not (not c.objects and not c.children)}
    tag=s.name.split()[0]
    types=Counter(o.type for o in s.objects)
    res['scenes'][tag]={'scene':s.name,'objects':types,'views':views,'active_camera':cam.name,'compositor':comp,
      'source_collections':sum('Derived from' in c for c in s.collection.children),'new_collections':candidates,
      'walk':{'width_m':.44,'samples':len(hits0),'highest_m':round(max(hits0),4),'lowest_headroom_m':round(min(head),4) if head else None,'issues':failures[:15]}}
    print('STUDY INSPECT',tag,types,len(cams),'eye',round(cam.matrix_world.translation.z,3),'path issues',len(failures),failures[:2],flush=True)
bpy.context.window.scene=active
report=CHECKS/('verified-candidate.json' if F.name=='candidate.blend' else 'verification.json')
report.write_text(json.dumps(res,ensure_ascii=False,indent=2),encoding='utf8')
assert all(not v['walk']['issues'] and v['walk']['samples']==561 for v in res['scenes'].values()), [(k,v['walk']['issues'][:4]) for k,v in res['scenes'].items()]
print('REOPEN + VARIANT COMPOSITOR + ASSETS + CAMERAS + ROUTES VERIFIED',F.name,len(res['images']), flush=True)
