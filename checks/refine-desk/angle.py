import bpy,sys,time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src/refine'))
from cameras import ensure
from common import Context
ensure()
ctx=Context('desk extra framing')
ctx.use('91  •  Detail | inspection points')
diff=[
 ('A',(.196,1.184,1.155),(.266,1.625,.856),27),
 ('B',(.273,1.142,1.131),(.278,1.565,.786),35),
 ('C',(.237,1.101,1.138),(.277,1.601,.842),32),
 ]
args=sys.argv[sys.argv.index('--')+1:]
s=bpy.context.scene
s.render.engine='CYCLES';s.cycles.device='CPU';s.cycles.samples=25;s.cycles.use_denoising=True
s.render.resolution_x=1040;s.render.resolution_y=692;s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=95
s.render.use_persistent_data=True
for label,eye,target,lens in diff:
    if label not in args:continue
    s.camera=ctx.h.cam('Desk framing '+label,eye,target,lens)
    s.camera.data.clip_start=.015
    s.render.filepath=str(ROOT/'checks'/'refine-desk'/('key-'+label+'.jpg'))
    bpy.ops.render.render(write_still=True)
