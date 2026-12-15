"""通过 Blender MCP 组装全部场景，始终保留两个父版本文件。"""
from pathlib import Path
import bpy,sys,json,math
from mathutils import Vector as V
from roomstudy import (ROOT,REFINED,REFINED_SHA,BASE_VERSION,BASE_SHA,OUTPUT,CHECKS,REGISTRY,
                       Context,load_from,hashfile,viewport,_collections,_activate)
from lightstudy import DEFS
from settei import apply as settei
def base_signature(base):
    return tuple((o.name,o.type,o.data.name if o.data else None,tuple(round(i,7) for row in o.matrix_world for i in row),
                  tuple(s.material.name if s.material else None for s in o.material_slots),o.hide_render,o.hide_viewport) for o in base.objects)
def _camera(ctx,title,o,primary=False):
    loc=o.matrix_world.translation
    target=loc+o.matrix_world.to_quaternion()@V((0,0,-10))
    f=o.data.dof
    return ctx.view(title,loc,target,o.data.lens,f.focus_distance if f.use_dof else 0,
                    f.aperture_fstop,primary=primary)
def run(out):
    assert bpy.app.background and not bpy.data.filepath
    expected=(OUTPUT.resolve(),(CHECKS/'candidate.blend').resolve())
    assert Path(out).resolve() in expected,str(out)
    actual=(hashfile(REFINED),hashfile(BASE_VERSION))
    assert actual==(REFINED_SHA,BASE_SHA),('Original file(s) changed, refusing to use a different backing scene',actual)
    modules={}
    for tag in ('01','01B','02','03'):
        slug=REGISTRY[tag][1]
        path=ROOT/'src/studies'/(slug+'.py')
        assert path.is_file(),'Missing requested reference model: '+str(path)
        modules[tag]=load_from(path,'study_model_'+slug)
    assert bpy.ops.wm.open_mainfile(filepath=str(REFINED),load_ui=True,use_scripts=False,display_file_selector=False)=={'FINISHED'}
    base=bpy.context.scene
    stable=base_signature(base)
    base.name='00  /  Refined · previous edition'
    base['Edition']='Untouched geometry and lighting from the previous refined file. The original two files are kept separately.'
    base.render.filepath='//views-studies/'
    result={}
    ctxs={}
    for tag in ('01','01B','02','03','04','05','06'):
        use_copy=tag!='04'
        c=Context(tag,base,copy_geometry=use_copy)
        ctxs[tag]=c
        if tag in modules:
            modules[tag].apply(c)
            if tag=='01B':
                early=ctxs['01']
                modules['01'].plan_window(c)
                original_toy_names=('01  •  Taro','02  •  Little bear','03  •  Mugi','04  •  Panda','05  •  Cinnamon')
                c.use('A8 / shared early louver and plush arrangement')
                import math
                for name in original_toy_names:
                    if name in c.scene.objects:c.drop(name,recursive=True)
                    root=early.scene.objects.get('01 · '+name)
                    if root:
                        for o in [root,*root.children_recursive]:c._g['C'].objects.link(o)
                c.drop_where(lambda o:o.name.startswith(('Folding wardrobe','Louver  /','Wardrobe  /','Wardrobe tenon','Knob foot','Porcelain handle','Transom','Closet lining')))
                closet=[o for o in early.scene.objects if o.name.startswith(('02 / Folding closet leaf','Above wardrobe / lintel','Above wardrobe / rounded stop'))]
                for o in closet:
                    for part in [o,*o.children_recursive]:
                        if part.name not in c.s.objects:c._g['C'].objects.link(part)
                c.note('A8/A9 settei ; Shared geometry with Layer 02',
                       '用同一早期窗洞、扶窗和百叶柜墙连接两个时段；只改变室内拆件摆放。')
            settei(c)
        elif tag=='04':
            m=ctxs['02']
            _collections(c.scene,m.scene,c.tag)
            c.drop_where(lambda o: bool(o.get('Optical backdrop',False)))
            c.update()
            nightcam=next((o for o in m.views if any(k in o.name.lower() for k in ('night','#13','blue'))),None)
            if nightcam is not None:_camera(c,'Through the phosphors',nightcam,True)
            else:c.view('Through the phosphors',(-.239,-1.923,1.55),(.011,1.837,1.105),25,primary=True)
            _camera(c,'Room at the window',m.scene.camera)
            for o in m.scene.objects:
                if o.type!='LIGHT' or 'L09 practical' not in o.name:continue
                p=c.clone(o,descendants=False,replace=False)
                if 'green' in o.name.lower(): p.data.energy=2.3
                elif 'cyan' in o.name.lower():p.data.energy*=.70
        else:
            _camera(c,'At the door',base.camera,True)
            wanted,label=('04  /','Silver at the sash') if tag=='05' else ('05  /','The warm lamp and hallway')
            o=next(o for o in base.objects if o.type=='CAMERA' and o.name.startswith(wanted))
            _camera(c,label,o)
        c.update()
        assert c.scene.camera is not None and len(c.views)>=2,('Variant missing a standing and detail view',tag)
        DEFS[tag](c);c.update()
        c.scene['Source note']='See text block 00 / Source notes and README - 场景研究版.txt.'
        result[tag]=c.write_proof()
    assert base_signature(base)==stable,'A study altered the source scene objects instead of cloning them'
    viewport(ctxs['02'].scene)
    assert bpy.context.scene==ctxs['02'].scene
    refs=ROOT/'src/studies/source_notes.txt'
    text=bpy.data.texts.new('00 / Source notes and viewing')
    text.write(refs.read_text(encoding='utf8') if refs.exists() else 'See project README for natural light references.')
    for tag,c in ctxs.items():
        t=bpy.data.texts.new(tag+' / Study measurements and sources')
        t.write(json.dumps(c.write_proof(),ensure_ascii=False,indent=2))
    for i in bpy.data.images:
        if i.users and i.source=='FILE' and not i.packed_file:
            i.pack()
    image_list=[i for i in bpy.data.images if i.users and i.source=='FILE']
    assert all(i.packed_file for i in image_list),[i.name for i in image_list if not i.packed_file]
    out=Path(out);out.parent.mkdir(exist_ok=True,parents=True)
    bpy.context.preferences.filepaths.save_version=0
    assert bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)=={'FINISHED'}
    CHECKS.mkdir(exist_ok=True,parents=True)
    r={'file':out.name,'bytes':out.stat().st_size,'previous_files_sha256':actual,'file_images':[i.name for i in image_list],
       'active_scene':bpy.context.scene.name,'original_scene':base.name,'variants':result}
    (CHECKS/'inventory.json').write_text(json.dumps(r,ensure_ascii=False,indent=2),encoding='utf8')
    assert (hashfile(REFINED),hashfile(BASE_VERSION))==actual
    print('SCENE STUDIES COMPLETE',out.name,out.stat().st_size,'bytes',len(result),len(image_list),flush=True)
