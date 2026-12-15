"""Re-render the packed .blend without modifying the saved cameras or preferences.
Usage: blender -b "Layer 09 - Lain.blend" -P src/render.py -- 01,02 1440 40 CPU views
"""
import bpy,sys,os,time,json,traceback
from pathlib import Path
root=Path(__file__).resolve().parents[1];args=sys.argv[sys.argv.index('--')+1:]
cams,width,samples,device,where=args[:5];width=int(width);samples=int(samples)
S=bpy.context.scene;S.render.engine='CYCLES';S.cycles.samples=samples;S.cycles.use_denoising=True;S.cycles.use_adaptive_sampling=True
S.cycles.adaptive_threshold=.026 if samples>=48 else .053
if device=='GPU':
    pref=bpy.context.preferences.addons['cycles'].preferences;pref.compute_device_type='OPTIX';pref.refresh_devices()
    for d in pref.devices:d.use=d.type=='OPTIX'
    assert any(d.use for d in pref.devices)
    S.cycles.device='GPU'
else:S.cycles.device='CPU'
S.render.resolution_x=width;S.render.resolution_y=round(width*2/3);S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='8' if where=='checks' else '16'
if where=='checks':S.cycles.max_bounces=5;S.cycles.diffuse_bounces=2;S.cycles.glossy_bounces=2
S.render.use_persistent_data=True
for C in cams.split(','):
    S.camera=next(o for o in S.objects if o.type=='CAMERA' and o.name.startswith(C+'  /'))
    start=time.time();S.render.filepath=str(root/where/(C+'.png'))
    print('RENDERING',S.camera.name,device,width,samples,flush=True)
    bpy.ops.render.render(write_still=True)
    print('SAVED',S.render.filepath,round(time.time()-start,2),flush=True)
