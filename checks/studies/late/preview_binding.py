import bpy
from pathlib import Path
src=bpy.context.scene
assert src.name.startswith('03')
for n in src.compositing_node_group.nodes:
    if n.type=='R_LAYERS':n.scene=src
src.cycles.device='CPU';src.cycles.samples=3;src.cycles.use_denoising=True
src.cycles.max_bounces=4
src.render.resolution_x=640;src.render.resolution_y=426;src.render.resolution_percentage=100
src.render.image_settings.file_format='JPEG';src.render.image_settings.quality=90
src.camera=next(o for o in src.objects if o.type=='CAMERA' and 'Looking across' in o.name)
src.render.filepath=str(Path(__file__).with_name('Verified variant.jpg'))
bpy.ops.render.render(write_still=True,scene=src.name)
