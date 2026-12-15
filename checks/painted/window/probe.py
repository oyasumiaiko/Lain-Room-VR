from pathlib import Path
import sys,bpy
d=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(d/'src/painted'))
import window
s=bpy.context.scene
old={o.name:o.data for o in s.objects if o.type=='MESH'}
r=window.apply(s)
assert old=={o.name:o.data for o in s.objects if o.type=='MESH'}
assert s.camera.name.startswith('01')
s.render.resolution_percentage=43
s.cycles.samples=26
s.cycles.use_denoising=True
p=bpy.context.preferences.addons["cycles"].preferences
p.compute_device_type='OPTIX';p.refresh_devices()
for d0 in p.devices:d0.use=d0.type=='OPTIX'
s.cycles.device='GPU'
s.render.filepath=str(d/'checks/painted/window/window-preview.jpg')
s.render.image_settings.file_format='JPEG'
bpy.ops.render.render(write_still=True)