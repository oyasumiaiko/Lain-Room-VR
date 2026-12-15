import bpy,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src/refine'))
from cameras import ensure
ensure()
args=sys.argv[sys.argv.index('--')+1:];suffix=args[0]
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=18;s.cycles.use_denoising=True
s.render.resolution_x=900;s.render.resolution_y=600;s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
s.render.use_persistent_data=True
for key in args[1:]:
    s.camera=next(x for x in s.objects if x.name.startswith(key+'  /'))
    s.render.filepath=str(ROOT/'checks'/'refine-desk'/(key+'-'+suffix+'.jpg'))
    bpy.ops.render.render(write_still=True)
