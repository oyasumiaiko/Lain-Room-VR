from pathlib import Path
import bpy,sys
args=sys.argv[sys.argv.index('--')+1:]; label,siz,camera,samples,folder=args
s=bpy.context.scene
s.camera=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith(camera+'  /'))
s.render.engine='CYCLES';pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.refresh_devices()
for d in pr.devices:d.use=d.type=='OPTIX'
assert any(d.use for d in pr.devices)
s.cycles.device='GPU';s.cycles.samples=int(samples);s.cycles.use_denoising=True;s.cycles.adaptive_threshold=.023 if int(samples)>64 else .045
s.render.resolution_x=int(siz);s.render.resolution_y=round(int(siz)*.75);s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16' if int(siz)>1200 else '8'
p=Path(__file__).resolve().parents[2]/folder/(label+'.png');p.parent.mkdir(exist_ok=True,parents=True);s.render.filepath=str(p)
bpy.ops.render.render(write_still=True)
assert p.stat().st_size>10000
