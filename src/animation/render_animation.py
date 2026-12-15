"""从独立工程渲染。优先产出可审的画面，再高分版；不保存渲染临时调整。"""
from pathlib import Path
import bpy,sys,time
sys.path.insert(0,str(Path(__file__).resolve().parent))
from atelier import ROOT,REFINED,FINAL,CHECKS,BOUND,sha
from direction import NIGHT,BACKLIT,activate
args=sys.argv[sys.argv.index('--')+1:]
look,choices,size,where,depth=args[:5]
s=bpy.context.scene
size=int(size)
fp=Path(bpy.data.filepath).resolve()
if look=='old':
    assert fp==REFINED.resolve() and sha(fp)==BOUND[REFINED]
    c=s.camera;assert c.name.startswith('01')
    shots=[('M0',c)]
    pref=bpy.context.preferences.addons['cycles'].preferences
    pref.compute_device_type='OPTIX';pref.refresh_devices()
    for d in pref.devices:d.use=d.type=='OPTIX'
    assert any(d.use for d in pref.devices)
    s.cycles.device='GPU';s.cycles.samples=64;s.cycles.use_denoising=True
    s.cycles.adaptive_threshold=.032
else:
    assert fp==FINAL.resolve() or CHECKS.resolve() in fp.parents,fp
    name=NIGHT if look=='night' else BACKLIT
    s=bpy.data.scenes[name];activate(s)
    assert s.render.engine=='BLENDER_EEVEE'
    cams=[o for o in s.objects if o.type=='CAMERA']
    shots=[]
    for key in choices.split(','):
        cs=[o for o in cams if o.name.startswith(key+' /')]
        assert len(cs)==1,(key,[o.name for o in cams])
        shots.append((key,cs[0]))
    if hasattr(s.eevee,'taa_render_samples'):s.eevee.taa_render_samples=128 if size>=1200 else 36
s.render.resolution_x=size;s.render.resolution_y=round(size*.75);s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth=str(depth)
directory=ROOT/where
directory.mkdir(parents=True,exist_ok=True)
for key,o in shots:
    s.camera=o
    t=time.monotonic()
    s.render.filepath=str(directory/(key+'.png'))
    if s.compositing_node_group:
        for nd in s.compositing_node_group.nodes:
            if nd.bl_idname=='CompositorNodeRLayers':nd.scene=s;nd.layer=s.view_layers[0].name
    print('ANIMATION IMAGE',s.name,key,size,flush=True)
    bpy.ops.render.render(write_still=True)
    p=Path(s.render.filepath)
    assert p.exists() and p.stat().st_size>16000,p
    print('ANIMATION FRAME SAVED',key,p.stat().st_size,round(time.monotonic()-t,2),flush=True)
