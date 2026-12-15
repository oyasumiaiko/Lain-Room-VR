"""从保存后的 .blend 出图，不改变场景默认机位或偏好。"""
from pathlib import Path
import bpy,sys,time,json
sys.path.insert(0,str(Path(__file__).resolve().parent))
from roomstudy import ROOT,OUTPUT,REFINED,CHECKS,REGISTRY
args=sys.argv[sys.argv.index('--')+1:]
tags,w,samples,dest,viewset,depth=args[:6]
w=int(w);samples=int(samples);depth=str(depth)
assert viewset in ('main','details','all','second','third')
f=Path(bpy.data.filepath).resolve()
assert f in (OUTPUT.resolve(),REFINED.resolve()) or CHECKS.resolve() in f.parents,f
p=ROOT/dest;p.mkdir(parents=True,exist_ok=True)
pref=bpy.context.preferences.addons['cycles'].preferences
pref.compute_device_type='OPTIX';pref.refresh_devices()
for d in pref.devices:d.use=d.type=='OPTIX'
assert any(d.use for d in pref.devices),'OptiX GPU is unavailable'
for tag in tags.split(','):
    s=next((sc for sc in bpy.data.scenes if sc.name.startswith(tag+'  /')),None)
    assert s is not None,tag
    assert s.camera
    default=s.camera
    if bpy.context.window:bpy.context.window.scene=s
    assert bpy.context.scene==s
    if s.compositing_node_group:
        for node in s.compositing_node_group.nodes:
            if node.bl_idname=='CompositorNodeRLayers':
                node.scene=s
                node.layer=s.view_layers[0].name
                assert node.scene==s
    s.render.engine='CYCLES';s.cycles.device='GPU'
    s.cycles.samples=samples;s.cycles.use_denoising=True;s.cycles.use_adaptive_sampling=True
    s.cycles.adaptive_threshold=.025 if samples>=60 else .041
    s.render.use_persistent_data=True
    s.render.resolution_x=w;s.render.resolution_y=round(w*2/3);s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth=depth
    cs=[o for o in s.objects if o.type=='CAMERA' and o!=default]
    views={'main':[default],'details':cs,'all':[default]+cs,'second':cs[:1],'third':cs[1:2]}[viewset]
    assert views,(tag,viewset)
    for i,o in enumerate(views,1 if viewset in ('main','all') else 3 if viewset=='third' else 2):
        t=time.monotonic();s.camera=o
        target=p/(f'{tag}-{i}'+'.png')
        s.render.filepath=str(target)
        print('STUDY RENDER',tag,i,o.name,w,samples,str(target),flush=True)
        bpy.ops.render.render(write_still=True)
        assert target.is_file() and target.stat().st_size>10_000
        print('SAVED STUDY',tag,i,target.stat().st_size,round(time.monotonic()-t,2),flush=True)
    s.camera=default
    s.render.use_persistent_data=False
