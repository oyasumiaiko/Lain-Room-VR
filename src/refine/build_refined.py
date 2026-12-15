"""从原版读取，按区改造，并产生自包含的第二版。由 MCP 调用。"""
from common import ROOT,BASE,FINAL,AUDITS,MODULES,base_hash,SHA256,apply_modules,write_json,Context
from cameras import ensure
import bpy
from pathlib import Path
import sys,time,hashlib,json
from collections import Counter
def execute(out_scene):
    assert bpy.app.background and not bpy.data.filepath,'原版必须在刚启动的后台实例里打开'
    assert out_scene.resolve() in {FINAL.resolve(),(AUDITS/'candidate.blend').resolve()},str(out_scene)
    assert base_hash()==SHA256,'原版校验值已变化，停止自动基于旧模型精修'
    start=time.monotonic()
    assert bpy.ops.wm.open_mainfile(filepath=str(BASE),load_ui=True,use_scripts=False,display_file_selector=False)=={'FINISHED'}
    assert Path(bpy.data.filepath).resolve()==BASE.resolve()
    before=Counter(o.type for o in bpy.context.scene.objects)
    notes=apply_modules(MODULES)
    assert notes and set(n['zone'] for n in notes)==set(MODULES)
    s=bpy.context.scene
    base_camera=s.camera
    ensure()
    assert s.camera==base_camera and base_camera.name.startswith('01')
    s.name='Layer 09  |  A room in Setagaya  /  Refined'
    s['Lain scene edition']='Refined · PBR · first-person'
    s['Authoring units']='1 Blender unit = 1 meter'
    s['Parent snapshot SHA256']=SHA256
    s['Open with']='Layout / Solid • View > Navigation > Walk Navigation; Cycles Rendered for final light'
    s.render.filepath='//views-refined/Layer_09.png'
    bpy.context.preferences.filepaths.save_version=0
    for img in bpy.data.images:
        if img.users and img.source=='FILE' and not img.packed_file:img.pack()
    bpy.context.view_layer.update()
    meshes=[o for o in s.objects if o.type=='MESH']
    problems=[o.name for o in meshes if not o.data.polygons or not o.data.materials]
    maps=[im for im in bpy.data.images if im.source=='FILE' and im.users]
    assert not problems and all(m.packed_file for m in maps),problems[:50]
    after=Counter(o.type for o in s.objects)
    assert after['CAMERA']==13 and len(maps)>=41
    assert after['MESH']>9800
    # 把与场景直接相关的审查说明放进 .blend，方便移动整份工程。
    txt=bpy.data.texts.new('About the Refined edition')
    txt.write('Layer 09 | A room in Setagaya\n\n第二版：房间接合、主机与小物、散热回路、床铺和窗边。\n一单位为一米。默认的自由透视用于第一人称导航；Cycles 显示最终 PBR 和灯光。\n视点 01–08 是原有观察点；09–13 是近景检查机位。\n\n工艺与检查要点（非全场景物理碰撞）：\n'+
              '\n'.join(str(n['issue'])+' | '+str(n['after'])[:230] for n in notes)+'\n')
    out_scene.parent.mkdir(parents=True,exist_ok=True)
    assert bpy.ops.wm.save_as_mainfile(filepath=str(out_scene),compress=True,relative_remap=False)=={'FINISHED'}
    write_json(AUDITS/'patch.json',{'base_sha256':SHA256,'output':out_scene.name,'counts_before':before,'counts_after':after,'packed_images':len(maps),'measurements':notes})
    assert base_hash()==SHA256
    print('REFINEMENT COMPLETE',out_scene.name,out_scene.stat().st_size,'bytes',round(time.monotonic()-start,1),'seconds',flush=True)

def last_edit(delivered_hash):
    """只为已验证的自身快照应用一次后置修复；对用户已有编辑不写入。"""
    assert bpy.app.background and not bpy.data.filepath
    assert base_hash()==SHA256
    with FINAL.open('rb') as f:
        assert hashlib.file_digest(f,'sha256').hexdigest().upper()==delivered_hash
    assert bpy.ops.wm.open_mainfile(filepath=str(FINAL),load_ui=True,use_scripts=False,display_file_selector=False)=={'FINISHED'}
    import last_touch
    ctx=Context('room');last_touch.apply(ctx);ctx.update()
    t=bpy.data.texts['About the Refined edition']
    t.cursor_set(len(t.lines)-1)
    for n in ctx.notes:t.write(str(n['issue'])+' | '+str(n['after'])[:260]+'\n')
    bpy.context.preferences.filepaths.save_version=0
    assert bpy.ops.wm.save_as_mainfile(filepath=str(FINAL),compress=True,relative_remap=False)=={'FINISHED'}
    report=json.loads((AUDITS/'patch.json').read_text(encoding='utf8'))
    report['measurements'].extend(ctx.notes)
    report['counts_after']=Counter(o.type for o in bpy.context.scene.objects)
    write_json(AUDITS/'patch.json',report)
    print('REFINEMENT COMPLETE',FINAL.name,FINAL.stat().st_size,'bytes; final opt-in geometry correction',flush=True)
