"""Read-only same camera rendering through the shared inspection presets."""
from pathlib import Path
import bpy,sys
root=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(root/'src'/'refine'))
from cameras import ensure
folder=root/'checks'/'refine-softgoods'
assert Path(bpy.data.filepath)==folder/'proof.blend'
ensure()
s=bpy.context.scene
prefs=bpy.context.preferences.addons['cycles'].preferences
prefs.compute_device_type='OPTIX';prefs.refresh_devices()
for d in prefs.devices:d.use=d.type=='OPTIX'
assert any(d.use for d in prefs.devices)
s.cycles.device='GPU';s.cycles.samples=24;s.cycles.use_denoising=True;s.cycles.adaptive_threshold=.046
s.render.use_persistent_data=True;s.render.resolution_x=1200;s.render.resolution_y=800;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8'
for key in ('11','13','04'):
    s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(key+'  /'))
    s.render.filepath=str(folder/(key+'.png'))
    print('FRAME',key,s.render.filepath,flush=True)
    bpy.ops.render.render(write_still=True)
