import bpy
from pathlib import Path
src=bpy.context.scene
assert src.name.startswith('03')
src.cycles.device='CPU';src.cycles.samples=7;src.cycles.use_denoising=True
src.cycles.adaptive_threshold=.05;src.cycles.max_bounces=5
src.render.resolution_x=1020;src.render.resolution_y=680;src.render.resolution_percentage=100
src.render.image_settings.file_format='JPEG';src.render.image_settings.quality=90
out=Path(__file__).resolve().parent
for tag in ['Looking across','The machine']:
    cam=next(o for o in src.objects if o.type=='CAMERA' and tag in o.name)
    src.camera=cam;src.render.filepath=str(out/(tag+'.jpg'))
    bpy.ops.render.render(write_still=True)
