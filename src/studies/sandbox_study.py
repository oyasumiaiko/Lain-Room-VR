"""验证单个新场景；完整交付仍以 Blender MCP 的独立进程组装。"""
from pathlib import Path
import sys, bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from roomstudy import *
from lightstudy import DEFS
assert bpy.app.background and Path(bpy.data.filepath).resolve()==REFINED.resolve()
args=sys.argv[sys.argv.index('--')+1:]
tag=args[0];slug=REGISTRY[tag][1]
base=bpy.context.scene
ctx=Context(tag,base)
module=ROOT/'src/studies'/(slug+'.py')
if module.is_file():load_from(module,'model_'+slug).apply(ctx)
elif '--lighting-only' not in args and tag in ('01','01B','02','03'):
    raise RuntimeError('Missing requested reference model: '+str(module))
if ctx.s.camera is None:ctx.view('Doorway',( -.342,-2.174,1.553),(.063,1.186,.832),20.35,primary=True)
ctx.update(); DEFS[tag](ctx);ctx.update();viewport(ctx.s)
out=CHECKS/('local-'+slug);out.mkdir(parents=True,exist_ok=True)
(out/'inventory.json').write_text(json.dumps(ctx.write_proof(),ensure_ascii=False,indent=2),encoding='utf8')
if '--save' in args:
    bpy.context.preferences.filepaths.save_version=0
    assert bpy.ops.wm.save_as_mainfile(filepath=str(out/'proof.blend'),compress=True,relative_remap=False)=={'FINISHED'}
print('STUDY STANDALONE PASS:',slug,len(ctx.s.objects),len(ctx.views),flush=True)
