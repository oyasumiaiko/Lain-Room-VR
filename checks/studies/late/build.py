import bpy,sys,traceback,math,json
from pathlib import Path
from mathutils import Vector as V
R=Path(__file__).parents[3]
sys.path.insert(0,str(R/'src/studies'))
from roomstudy import Context,viewport
import late
orig=bpy.context.scene
ctx=Context('03',orig)
late.apply(ctx)
viewport(ctx.scene)
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
obs=[]
for i in range(61):
    t=i/60
    y=-2.181+2.598*t
    x=-.33+.765*min(1.,t/.617)
    for j in range(11):
        u=x+.22*(j-5)/5
        hit,p,n,idx,o,_=ctx.scene.ray_cast(dg,V((u,y,1.77)),V((0,0,-1)),distance=2.4)
        if not hit or p.z>.09:obs.append((u,y,p.z,o.name if o else None))
assert not obs,obs[:25]
for c in ctx.views:
    p=c.location
    first=ctx.scene.ray_cast(dg,p,c.rotation_euler.to_quaternion()@V((0,0,-1)),distance=30)
    print('cam',c.name,c.location,first[1],first[4].name if first[4] else 'sky')
payload=ctx.write_proof()
(Path(__file__).parent/'proof.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding='utf8')
bpy.context.preferences.filepaths.save_version=0
bpy.ops.wm.save_as_mainfile(filepath=str(Path(__file__).parent/'proof.blend'),compress=True,relative_remap=False)
print('LANDSCAPE CHECK COMPLETE')
