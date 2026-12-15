"""衔接旧卧室外墙与新楼体雨幕，只更改新整合版。"""
import bpy, json, sys, hashlib
from pathlib import Path
def add(scene):
    intc=scene.collection.children.get('DISTRICT_INTERIOR')
    if not intc:return 0
    if intc.children.get('D01a / Continuous siding and bedroom sash'):return 0
    pair=[next((m for m in bpy.data.materials if m.name.endswith(' / '+n)),None)
          for n in ['aluminum ochre-grey cladding','sealant / recessed cladding joints','blue grey anodized door casing']]
    if not all(pair):raise RuntimeError('缺合并模块的外墙材料：'+str(pair))
    ext,shadow,frame=pair
    c=bpy.data.collections.new('D01a / Continuous siding and bedroom sash')
    intc.children.link(c)
    def box(n,x0,x1,y0,y1,z0,z1,m):
        vs=[(x,y,z) for z in [z0,z1] for y in [y0,y1] for x in [x0,x1]]
        fs=[(0,2,3,1),(4,5,7,6),(0,1,5,4),(1,3,7,5),(3,2,6,7),(2,0,4,6)]
        cx=(x0+x1)/2;cy=(y0+y1)/2;cz=(z0+z1)/2
        me=bpy.data.meshes.new(n);me.from_pydata([(x-cx,y-cy,z-cz) for x,y,z in vs],[],fs)
        me.materials.append(m);me.update()
        o=bpy.data.objects.new(n,me);c.objects.link(o);o.location=(cx,cy,cz);return o
    Y0,Y1=-.07,2.136
    Z0,Z1=1.016,2.277
    # 轻薄板在旧墙外侧，并留出完整窗洞与滴水线。
    for n,y0,y1,z0,z1 in [('South return',-2.443,Y0,.004,2.575),('North return',Y1,2.462,.004,2.575),
                          ('Under sill',Y0,Y1,.004,Z0),('Above sash',Y0,Y1,Z1,2.575)]:
        box('East rain screen | '+n,2.2165,2.2225,y0,y1,z0,z1,ext)
    for z in [.12,.35,.58,.81,1.04,1.27,1.50,1.73,1.96,2.19,2.42]:
        ranges=[(-2.448,Y0-.004),(Y1+.004,2.456)] if Z0+.007<z<Z1-.007 else [(-2.448,2.456)]
        for a,b in ranges:
            box('East horizontal joint / continued profile',2.2227,2.2249,a,b,z-.0018,z+.0018,shadow)
    for y in (Y0,Y1):
        box('Bedroom sash rain lip / vertical',2.221,2.244,y-.015,y+.015,Z0-.022,Z1+.022,frame)
    box('Bedroom sash rain lip / header',2.222,2.258,Y0-.014,Y1+.014,Z1-.007,Z1+.024,frame)
    box('Bedroom sash rain lip / weep sill',2.224,2.257,Y0-.014,Y1+.014,Z0-.026,Z0-.001,frame)
    return len(c.objects)
def standalone():
    root=Path(__file__).resolve().parents[2]
    project=root/'Lain Room - Connected District.blend'
    assert Path(bpy.data.filepath).resolve()==project.resolve()
    count=add(bpy.context.scene)
    s=bpy.context.scene;bpy.context.view_layer.update()
    camera_changes=[]
    for dest,src in [('D04 / Shared lobby and mailboxes','D-I06 / Grounds at the entrance'),('D09 / Into the kitchen','D-I05 / At the private kitchen doorway'),('D10 / Shared service room','D-I07 / Service room transition')]:
        eye=s.objects.get(dest);anchor=s.objects.get(src)
        assert eye and anchor and anchor.matrix_world.translation.length>1.0,(dest,src)
        if eye.matrix_world!=anchor.matrix_world:camera_changes.append(dest)
        eye.matrix_world=anchor.matrix_world.copy();eye.data.lens=anchor.data.lens
    bpy.context.view_layer.update()
    assert count or camera_changes,'No stitching or camera work is pending'
    bpy.context.preferences.filepaths.save_version=0
    assert bpy.ops.wm.save_as_mainfile(filepath=str(project),compress=True,relative_remap=False)=={'FINISHED'}
    with project.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest().upper()
    (root/'checks/district-final/facade-finish.json').write_text(json.dumps({'new_hash':digest,'added_meshes':count,'updated_picture_cameras':camera_changes,'opened_from':str(project)},ensure_ascii=False,indent=2),encoding='utf-8')
    print('FACADE FINISH',count,camera_changes,digest,flush=True)
if __name__=='__main__':standalone()
