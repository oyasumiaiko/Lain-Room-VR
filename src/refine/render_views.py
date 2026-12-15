"""同机、同机位、同采样的前后对照；渲染过程不会写回 .blend。"""
from pathlib import Path
import sys, time, bpy
sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import ROOT,BASE,FINAL
from cameras import ensure
s=bpy.context.scene
args=sys.argv[sys.argv.index('--')+1:]
shots,width,samples,dest,depth=args
width,samples,depth=int(width),int(samples),str(depth)
assert Path(bpy.data.filepath).resolve() in (BASE.resolve(),FINAL.resolve()) or Path(bpy.data.filepath).parent==ROOT/'checks'/'refined'
output=ROOT/dest
output.mkdir(parents=True,exist_ok=True)
ensure()
s.render.engine='CYCLES'
pref=bpy.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX'; pref.refresh_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
assert any(d.use for d in pref.devices),'OptiX GPU unavailable'
s.cycles.device='GPU'
s.cycles.samples=samples; s.cycles.use_denoising=True; s.cycles.use_adaptive_sampling=True
s.cycles.adaptive_threshold=.026 if samples>=48 else .042
s.render.use_persistent_data=True
s.render.resolution_x=width;s.render.resolution_y=round(width*2/3);s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth=depth
for key in shots.split(','):
    matches=[o for o in s.objects if o.type=='CAMERA' and o.name.startswith(key+'  /')]
    assert len(matches)==1,key
    s.camera=matches[0]; s.render.filepath=str(output/(key+'.png'))
    t=time.monotonic()
    print('FRAME',s.camera.name,width,samples,'TO',s.render.filepath,flush=True)
    bpy.ops.render.render(write_still=True)
    target=Path(s.render.filepath)
    assert target.is_file() and target.stat().st_size>10_000
    print('SAVED',key,round(time.monotonic()-t,2),target.stat().st_size,flush=True)
