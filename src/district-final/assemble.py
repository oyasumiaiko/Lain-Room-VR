"""卧室与两个独立模块的交界。旧工程只读，统一从米制世界坐标直接合并。"""
from pathlib import Path
import bpy, bmesh, sys, math, hashlib, json
from mathutils import Vector, Matrix

ROOT=Path(__file__).resolve().parents[2]
MOD=ROOT/'district-modules'
CHECK=ROOT/'checks'/'district-final'
CHECK.mkdir(exist_ok=True,parents=True)
OUTPUT=ROOT/'Lain Room - Connected District.blend'
BASE=ROOT/'Lain Room - Painted Background.blend'
PROTECTED={
 'Layer 09 - Lain.blend':'BA052735332F2C9C319BBAA74F80A9486F8106D861E241BC463936943192BD23',
 'Layer 09 - Lain - Refined.blend':'12BC9F8FB4A1C7F59B270FA24F958E55A8AB67BB216FC74317ADD8527BF10308',
 'Lain Room - Scene Studies.blend':'A5CE0C648874D6DB551E135634E8432B80721DE56589FB8663C69AB836273B8E',
 'Lain Room - Animation Art Direction.blend':'6E58095E3F43272219AD8E792DACEBF88EF17FAD8E0F24A5CA414CD3F870F06D',
 BASE.name:'BFCA9C18E65E57EA570BE8785BEFFA04C335A19FB38F369505D6979404EF9615',
}
MODULES=(
 ('District - Interior.blend','DISTRICT_INTERIOR'),
 ('District - Exterior.blend','DISTRICT_EXTERIOR'),
)
def sha(path):
    with path.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest().upper()

def coll(title,parent):
    c=bpy.data.collections.new(title);parent.children.link(c);return c

def append_file(scene,p,root):
    if not p.is_file():raise RuntimeError(f'未收到模块 {p}')
    with bpy.data.libraries.load(str(p),link=False) as (old,new):
        if root not in old.collections:raise RuntimeError(f'{p.name} 未导出约定集合 {root}')
        new.collections=[root]
    c=new.collections[0]
    if c is None or len(c.all_objects)<50: raise RuntimeError(f'{root} 集合为空或未完成')
    scene.collection.children.link(c)
    return c

def aim(p,t):return (Vector(t)-Vector(p)).to_track_quat('-Z','Y')

def camera(parent,name,p,t,lens=22):
    d=bpy.data.cameras.new(name);d.clip_start=.023;d.clip_end=240;d.lens=lens
    o=bpy.data.objects.new(name,d);parent.objects.link(o);o.location=p
    o.rotation_mode='QUATERNION';o.rotation_quaternion=aim(p,t)
    return o

def make_route(scene,c,points):
    o=camera(c,'99 / First-person route preview',points[0]['p'],points[0]['t'],21.8)
    frame=1;previous_rotation=None
    for i,q in enumerate(points):
        if i:frame+=max(10,round(24*max(.34,(Vector(q['p'])-Vector(points[i-1]['p'])).length/1.22)))
        quat=aim(q['p'],q['t'])
        if previous_rotation and previous_rotation.dot(quat)<0:quat.negate()
        o.location=q['p'];o.rotation_quaternion=quat;previous_rotation=quat
        o.keyframe_insert('location',frame=frame,group='Walk / position')
        o.keyframe_insert('rotation_quaternion',frame=frame,group='Walk / gaze')
        if q.get('marker'):
            scene.timeline_markers.new(q['marker'],frame=frame)
    # 直线段不越过折角，转身仍由已经分段的调度点控制。
    a=o.animation_data.action
    for layer in a.layers:
        for strip in layer.strips:
            bag=strip.channelbag(o.animation_data.action_slot)
            if bag:
                for fc in bag.fcurves:
                    for key in fc.keyframe_points:key.interpolation='LINEAR'
    scene.render.fps=24;scene.frame_end=frame;scene.frame_set(1)
    return o

def run(mode='final'):
    for f,v in PROTECTED.items():
        if sha(ROOT/f)!=v:raise RuntimeError(f'旧文件已在外部变更，不覆盖：{f}')
    project=CHECK/'join-preview.blend' if mode=='preview' else OUTPUT
    bpy.ops.wm.open_mainfile(filepath=str(BASE),load_ui=True,use_scripts=False)
    scene=bpy.context.scene;scene.name='LAYER 09 / Bedroom to the late-night street'
    scene.unit_settings.system='METRIC';scene.unit_settings.scale_length=1
    orig_cam=scene.camera
    roots=list(scene.collection.children)
    backdrops=[c for c in roots if c.name.startswith(('03  •','04  •','46  •'))]
    keep=[c for c in roots if c not in backdrops]
    removed=[]
    for c in backdrops:
        gone=list(c.all_objects); removed.extend(o.name for o in gone)
        for o in gone:bpy.data.objects.remove(o,do_unlink=True)
        bpy.data.collections.remove(c)
    bedroom=coll('01 / Lain bedroom - Painted Background',scene.collection)
    for c in keep:
        bedroom.children.link(c);scene.collection.children.unlink(c)
    for name in ['Hall  /  bounce','Hall  /  low incandescent spill','Hall  /  under door','Hall  /  soft spill','Hall  /  graze']:
        o=bpy.data.objects.get(name)
        if o:bpy.data.objects.remove(o,do_unlink=True)
    d=bpy.data.objects.get('Flush ash door')
    if not d:raise RuntimeError('卧室的原门组缺失')
    pivot=Vector((-.7065,-2.413,0))
    bpy.context.view_layer.update()
    d.matrix_world=(Matrix.Translation(pivot) @ Matrix.Rotation(math.radians(-92),4,'Z') @ Matrix.Translation(-pivot) @ d.matrix_world)
    d['District transition']='Original slab, 92 deg at its hinge. Opened only in this project.'
    sill=bpy.data.objects.get('Threshold / extruded ramp')
    if sill and sill.type=='MESH':
        # 旧门槛是闭合挤出，修正其倒置法线使漫游的支撑面一致。
        bm=bmesh.new();bm.from_mesh(sill.data)
        bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces));bm.to_mesh(sill.data);bm.free()
        sill.data.update()
    mods=[]
    for file,key in MODULES:
        path=MOD/file
        if mode=='preview' and not path.exists():
            temp=ROOT/'checks'/('district-interior' if key.endswith('INTERIOR') else 'district-exterior')
            path=next((p for p in (temp/'candidate.blend',temp/'sketch.blend') if p.is_file()),temp/'missing.blend')
            if not path.exists():continue
        mods.append(append_file(scene,path,key))
    from facade_finish import add as finish_facade
    finish_facade(scene)
    bpy.context.view_layer.update()
    cp=coll('90 / Walking route and eye-level cameras',scene.collection)
    guidance=ROOT/'src'/'district-final'/'route.json'
    route=json.loads(guidance.read_text(encoding='utf-8')) if guidance.exists() else {}
    for a in route.get('cameras',[]):
        anchor=bpy.data.objects.get(a.get('source',''))
        eye=camera(cp,a['name'],a['p'],a['t'],a.get('lens',22))
        if anchor and anchor.type=='CAMERA':
            eye.matrix_world=anchor.matrix_world.copy();eye.data.lens=anchor.data.lens
    if len(mods)==2 and route.get('points'):make_route(scene,cp,route['points'])
    scene.camera=orig_cam
    scene['district_notes']='Native Blender Walk Navigation. No runtime VR/game collision. Painted Background kept in old project.'
    scene['main_exit']='east x=2.216 at y=-7.15; z=-3.10 interior / exterior immediately outside.'
    scene.render.engine='CYCLES';scene.render.resolution_x=1920;scene.render.resolution_y=1440;scene.render.resolution_percentage=100
    scene.cycles.samples=48;scene.cycles.use_denoising=True
    for screen in bpy.data.screens:
        for area in screen.areas:
            if area.type!='VIEW_3D':continue
            sp=area.spaces.active;sp.clip_start=.023;sp.clip_end=250
            sp.region_3d.view_perspective='PERSP'
            sp.shading.type='MATERIAL';sp.shading.use_scene_world=True;sp.shading.use_scene_lights=True
    bpy.ops.file.pack_all()
    foreign=[i.name for i in bpy.data.images if i.source=='FILE' and i.users>0 and not i.packed_file]
    linked=[(i.name,i.library.filepath) for i in bpy.data.user_map() if i.library is not None and i.users>0]
    if foreign or linked:raise RuntimeError(f'工程还有外部资源 images={foreign}, IDs={linked[:20]}')
    # Append 有时留源工程的空 Library 记录；这里只清掉无实际链接的壳。
    for lib in list(bpy.data.libraries):
        bpy.data.libraries.remove(lib)
    assert bpy.ops.wm.save_as_mainfile(filepath=str(project),compress=True,relative_remap=False)=={'FINISHED'}
    inv={'scene':scene.name,'file':project.name,'mods':{c.name:len(c.all_objects) for c in mods},'removed_backdrop_objects':len(removed),
      'camera':scene.camera.name,'geometry':sum(o.type=='MESH' for o in scene.objects),
      'packed_images':sum(bool(i.packed_file) for i in bpy.data.images),'old_hashes':{f:sha(ROOT/f) for f in PROTECTED},'new_hash':sha(project)}
    (CHECK/f'assembly-{mode}.json').write_text(json.dumps(inv,ensure_ascii=False,indent=2),encoding='utf-8')
    print('DISTRICT ASSEMBLY COMPLETE',json.dumps(inv,ensure_ascii=True))
if __name__=='__main__':run(sys.argv[sys.argv.index('--')+1] if '--' in sys.argv and len(sys.argv)>sys.argv.index('--')+1 else 'final')
