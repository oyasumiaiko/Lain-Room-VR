from pathlib import Path
import bpy,sys,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from core import ROOT,OUT,CHECK
s=bpy.context.scene
tag,width,folder,*cams=sys.argv[sys.argv.index('--')+1:];width=int(width)
t=ROOT/folder;t.mkdir(exist_ok=True,parents=True)
s.render.resolution_x=width;s.render.resolution_y=round(width*.75);s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16' if width>=1400 else '8'
pr=bpy.context.preferences.addons['cycles'].preferences;pr.compute_device_type='OPTIX';pr.refresh_devices()
for d in pr.devices:d.use=d.type=='OPTIX'
if any(d.use for d in pr.devices):s.cycles.device='GPU'
s.cycles.samples=40 if width>1100 else 22;s.cycles.adaptive_threshold=.042;s.cycles.use_denoising=True
for n in cams:
 o=next(o for o in s.objects if o.type=='CAMERA' and o.name.startswith('D-I'+n+' /'))
 s.camera=o;s.render.filepath=str(t/(tag+n+'.png'))
 bpy.ops.render.render(write_still=True)
 print('INTERIOR SHOT',n,Path(s.render.filepath).stat().st_size,flush=True)
