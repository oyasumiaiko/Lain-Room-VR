import bpy
from pathlib import Path
s=bpy.data.scenes['02  /  Layer 09 · Backlit window'];bpy.context.window.scene=s
assert bpy.context.scene==s
if s.compositing_node_group:
    for n in s.compositing_node_group.nodes:
        if n.bl_idname=='CompositorNodeRLayers':n.scene=s;n.layer=s.view_layers[0].name
s.cycles.device='CPU';s.cycles.samples=9;s.cycles.use_denoising=True;s.cycles.adaptive_threshold=.065
s.render.resolution_x=720;s.render.resolution_y=480;s.render.resolution_percentage=100
s.render.image_settings.color_depth='8';s.render.use_persistent_data=True
out=Path.cwd()/'checks'/'studies'/'local-middle'
for key,name in [('Through the equipment','low-verified.png'),('From the clear strip','eye-verified.png')]:
    s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.endswith(key))
    print('CPU study preview',s.name,s.camera.name,flush=True)
    s.render.filepath=str(out/name)
    bpy.ops.render.render(write_still=True)
