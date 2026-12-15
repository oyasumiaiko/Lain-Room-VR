"""在重新打开的合并工程上读实际网格，检查门槛、楼梯、步道和人眼范围。"""
import json, math, hashlib,re,sys
from pathlib import Path
import bpy
from mathutils import Vector
from mathutils.bvhtree import BVHTree
ROOT=Path(__file__).resolve().parents[2]
PLAN=ROOT/'src/district-final/route.json'
TARGET=ROOT/'Lain Room - Connected District.blend'
s=bpy.context.scene
dg=bpy.context.evaluated_depsgraph_get()
U=Vector((0,0,1));D=-U
def v(p):return Vector(p)
def pos(p):return [round(f,3) for f in p]
scene_tree=None
face_names=[]

def prepare(tests):
    global scene_tree,face_names
    # 路线局部树与实际求值几何一致；不为每一条射线重复构建整区 BVH。
    boxes=[]
    for entry in tests:
        for a,b in zip(entry['nodes'],entry['nodes'][1:]):
            boxes.append((min(a[0],b[0])-.65,max(a[0],b[0])+.65,min(a[1],b[1])-.65,max(a[1],b[1])+.65))
    for o in s.objects:
        if o.type=='CAMERA' and o.name.startswith('D'):
            x,y,z=o.matrix_world.translation;boxes.append((x-.55,x+.55,y-.55,y+.55))
    xyz=[];faces=[];face_names=[]
    for o in s.objects:
        if o.type not in {'MESH','CURVE','FONT','SURFACE'} or o.hide_render or o.hide_viewport:continue
        bb=[o.matrix_world@Vector(t) for t in o.bound_box]
        x0=min(p.x for p in bb);x1=max(p.x for p in bb);y0=min(p.y for p in bb);y1=max(p.y for p in bb)
        if not any(x0<=b and x1>=a and y0<=d and y1>=c for a,b,c,d in boxes):continue
        eo=o.evaluated_get(dg);me=eo.to_mesh();offset=len(xyz)
        try:
            xyz.extend(eo.matrix_world@p.co for p in me.vertices)
            for f in me.polygons:
                faces.append(tuple(offset+k for k in f.vertices));face_names.append(o.name)
        finally:eo.to_mesh_clear()
    scene_tree=BVHTree.FromPolygons(xyz,faces,all_triangles=False,epsilon=0.)
    print('VERIFIER_TREE',len(xyz),len(faces),flush=True)

def cast(o,d,limit):
    p,n,i,dist=scene_tree.ray_cast(v(o),v(d),limit)
    return (p,n,face_names[i]) if p is not None else None
def route(nodes,radius,step=.065):
    issues=[];depth=[];counts={}
    def issue(kind,p,extra=None):
        counts[kind]=counts.get(kind,0)+1
        issues.append([kind,pos(p),extra])
    lowest=100;maxgap=0.;count=0
    for idx in range(len(nodes)-1):
        a,b=map(v,nodes[idx:idx+2])
        delta=b-a
        n=max(2,math.ceil((delta.x**2+delta.y**2)**.5/step))
        tangent=Vector((delta.x,delta.y,0)).normalized()
        u=Vector((-tangent.y,tangent.x,0))
        for j in range(n+(idx==len(nodes)-2)):
            p=a.lerp(b,j/n);count+=1
            hit=cast(p+U*.235,D,.655)
            if not hit:
                issue('no_support',p);continue
            ground,normal,name=hit
            gap=abs(ground.z-p.z);maxgap=max(maxgap,gap)
            # 鼻口小倒角或门底毛刷是可跨过的，不把坡边单像素当作悬空。
            if normal.z<.65:
                companions=[cast(p+U*.235+w,D,.655) for w in (tangent*.018,-tangent*.018,u*.018,-u*.018)]
                stable=[q for q in companions if q and q[1].z>=.65 and abs(q[0].z-ground.z)<.047]
                if stable:ground,normal,name=min(stable,key=lambda q:abs(q[0].z-ground.z))
            if gap>.215 or normal.z<.65:issue('bad_surface',p,[round(ground.z,3),name,round(normal.z,2)])
            head=cast(ground+U*.20,U,3.4)
            if head:
                clearance=head[0].z-ground.z
                lowest=min(lowest,clearance)
                if clearance<1.93:issue('headroom',ground,[round(clearance,3),head[2]])
            for direct in (u,-u,tangent,-tangent):
                for z in (.35,.82,1.30,1.65):
                    obstruction=cast(ground+U*z,direct,radius)
                    if obstruction:issue('body_clearance',ground,[round(z,2),obstruction[2],pos(obstruction[0])])
            if j in (0,n-1):depth.append([pos(ground),name])
    return {'samples':count,'radius':radius,'min_headroom_where_covered':round(lowest,3) if lowest<99 else None,
            'max_nominal_floor_error':round(maxgap,3),'issue_counts':counts,'examples':issues[:60],'samples_at_segments':depth}
def main():
    tail=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
    partial='interior' in tail; preview='preview' in tail
    expected=TARGET if not (partial or preview) else ROOT/'checks/district-final/join-preview.blend'
    assert Path(bpy.data.filepath).resolve()==expected.resolve()
    plan=json.loads(PLAN.read_text(encoding='utf-8'))
    tests=plan.get('verify',[])
    if partial:
        tests=[tests[0]];tests[0]['nodes'][-1]=[2.05,-7.15,-3.10]
    prepare(tests)
    rails={r['name']:route(r['nodes'],r.get('radius',.225)) for r in tests}
    cams={}
    for o in s.objects:
        if o.type=='CAMERA' and o.name.startswith('D'):
            p=o.matrix_world.translation
            down=cast(p,D,2.0)
            fw=o.matrix_world.to_quaternion() @ Vector((0,0,-1))
            clear=cast(p,fw,.39)
            cams[o.name]={'pos':pos(p),'ground':down and [pos(down[0]), down[2],round(p.z-down[0].z,3)],'immediate_blocker':clear and clear[2]}
    for n in (('DISTRICT_INTERIOR',) if partial else ('DISTRICT_INTERIOR','DISTRICT_EXTERIOR')):assert s.collection.children.get(n),n
    imgs=[i.name for i in bpy.data.images if i.source=='FILE' and i.users and not i.packed_file]
    assert not imgs,imgs
    data={'path':str(expected),'scales':(s.unit_settings.system,s.unit_settings.scale_length),'route':rails,'cameras':cams,
      'mesh_objects':sum(o.type=='MESH' for o in s.objects),'lights':sum(o.type=='LIGHT' for o in s.objects),
      'packed_images':sum(bool(i.packed_file) for i in bpy.data.images),'libraries':len(bpy.data.libraries)}
    (ROOT/'checks/district-final'/('route-interior-preview-bvh.json' if partial else ('route-preview.json' if preview else 'route-verification.json'))).write_text(json.dumps(data,ensure_ascii=False,indent=2),encoding='utf-8')
    print('DISTRICT_ROUTE='+json.dumps({k:{kk:vv for kk,vv in v.items() if kk!='samples_at_segments'} for k,v in rails.items()},ensure_ascii=True))
    print('DISTRICT_STATS='+json.dumps({k:v for k,v in data.items() if k!='route'},ensure_ascii=True))
    assert rails,'No route tests defined'
    if not (partial or preview):
        invalid=[n for n,c in cams.items() if len(n)>=3 and n[1:3].isdigit() and (not c['ground'] or not 1.34<=c['ground'][2]<=1.74 or c['immediate_blocker'])]
        assert not invalid,invalid
    if any(v['issue_counts'] for v in rails.values()):raise RuntimeError('检查失败；先查看具体位置和实际阻挡物')
if __name__=='__main__':main()
