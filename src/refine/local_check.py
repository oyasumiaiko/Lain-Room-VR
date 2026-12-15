"""单区复核入口；从原版读取工房，仅把试做写进 checks/refine-<zone>/。"""
import sys
from pathlib import Path
import bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import *
assert bpy.app.background and Path(bpy.data.filepath).resolve()==BASE.resolve()
mods=sys.argv[sys.argv.index('--')+1].split(',')
assert mods and all(mm in MODULES for mm in mods)
dest=ROOT/'checks'/('refine-'+mods[0])
notes=apply_modules(mods)
write_json(dest/'notes.json',notes)
if '--save' in sys.argv:
    bpy.context.preferences.filepaths.save_version=0
    dest.mkdir(parents=True,exist_ok=True)
    assert bpy.ops.wm.save_as_mainfile(filepath=str(dest/'proof.blend'),compress=True,relative_remap=False)=={'FINISHED'}
print('LOCAL REFINEMENT PASS',mods,len(notes),flush=True)
