"""通过实际 Blender MCP 在后台生成全新的动画美术场景。"""
from pathlib import Path
from collections import Counter
import bpy,sys,json
from atelier import ROOT,REFINED,BOUND,FINAL,CHECKS,Studio,init_scene,module,sha,activate
from direction import NIGHT,BACKLIT,views_night,views_warm,rig_night,rig_warm,viewport
from paintlines import projection,reflection,louver_grouping
def run(out,rough=False):
    assert bpy.app.background and not bpy.data.filepath
    allowed={FINAL.resolve(),(CHECKS/'candidate.blend').resolve(),(CHECKS/'value-sketch.blend').resolve()}
    out=Path(out);assert out.resolve() in allowed
    assert bool(rough)==(out.name=='value-sketch.blend')
    original={p.name:sha(p) for p,v in BOUND.items()}
    assert all(original[p.name]==v for p,v in BOUND.items()),original
    assert bpy.ops.wm.open_mainfile(filepath=str(REFINED),load_ui=True,use_scripts=False,display_file_selector=False)=={'FINISHED'}
    prior=bpy.context.scene
    source=prior.camera;assert source.name.startswith('01')
    match=(source.matrix_world.translation.copy(),source.matrix_world.to_quaternion().copy(),source.data.lens,source.name)
    night=bpy.data.scenes.new(NIGHT); init_scene(night)
    c=Studio(night,'protocol')
    # 房间、机械与线束在此重新造型；不把旧房间套一层后效。
    if rough:
        names=[name for name in ['room','machines','loom'] if (ROOT/'src/animation'/(name+'.py')).exists()]
        for name in names:module(name,ROOT/'src/animation'/(name+'.py')).apply(c)
        if 'machines' not in names:module('blocking',CHECKS/'value_sketch.py').apply(c)
    else:
        for name in ('room','machines','loom'):
            f=ROOT/'src/animation'/(name+'.py')
            assert f.is_file(),f
            module('anime_'+name,f).apply(c);c.update()
            print('ASSET GROUP',name,len(night.objects),flush=True)
    louver_grouping(c)
    reflection(c)
    base_geo=list(night.collection.children)
    projection(c)
    views_night(c,match)
    rig_night(c)
    warm=None
    if not rough:
        warm=bpy.data.scenes.new(BACKLIT)
        for coll in base_geo:warm.collection.children.link(coll)
        init_scene(warm)
        activate(warm)
        c.s=c.scene=warm;c.g['S']=warm
        views_warm(c);rig_warm(c)
        assert warm.objects.get(warm.camera.name)==warm.camera and len([o for o in warm.objects if o.type=='CAMERA'])==2
        assert night.objects.get(night.camera.name)==night.camera and len([o for o in night.objects if o.type=='CAMERA'])==4
    for s in list(bpy.data.scenes):
        if s not in {night,warm}:bpy.data.scenes.remove(s)
    c.s=c.scene=night; c.g['S']=night
    activate(night);c.update()
    viewport(night)
    # 可交付的文件只包括这两套灯和共享的新网格。原件文件从未被保存写回。
    bpy.data.orphans_purge(do_local_ids=True,do_linked_ids=True,do_recursive=True)
    for s,label in [(night,'第 09 话夜间色指定'),(warm,'第 09 话黄赭窗光')]:
        if s is None:continue
        s['Edition']=label
        s['Scale']='1 Blender unit = 1 m'
        s['Viewing']='Scene selector, then View > Navigation > Walk Navigation. Material Preview with scene lights & world; Rendered for the final effect.'
    d={
      'filename':out.name,
      'protected_original_hashes':original,
      'reference_camera':match[3],
      'packed_images':{i.name:i.packed_file.size for i in bpy.data.images if i.packed_file and i.users},
      'scenes':{s.name:dict(Counter(o.type for o in s.objects)) for s in bpy.data.scenes},
      'notes':c.notes,
    }
    text=bpy.data.texts.new('Art direction | materials and sources')
    f=ROOT/'src/animation/source_notes.txt'
    if f.is_file():text.write(f.read_text(encoding='utf8')+'\n\n')
    text.write(json.dumps(d,ensure_ascii=False,indent=2))
    assert not bpy.data.libraries
    assert all(i.packed_file for i in bpy.data.images if i.users and i.source=='FILE')
    assert (rough or len(night.objects)>250) and len(bpy.data.scenes)==(1 if rough else 2)
    out.parent.mkdir(exist_ok=True,parents=True)
    bpy.context.preferences.filepaths.save_version=0
    assert bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)=={'FINISHED'}
    assert all(sha(p)==v for p,v in BOUND.items())
    (CHECKS/(out.stem+'-inventory.json')).write_text(json.dumps(d,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('ANIMATION BUILD COMPLETE',out.name,out.stat().st_size,d['scenes'],flush=True)
