from importlib import import_module
import bpy,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'/'refine'))
from common import *
from floor import apply
ctx=Context('room')
apply(ctx)
write_json(AUDITS/'floor-proof.json',ctx.notes)
print(ctx.notes)
