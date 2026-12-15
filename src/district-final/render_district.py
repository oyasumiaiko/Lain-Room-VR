"""从整合文件依次输出真正的第一人称镜头。不会另存或改动 .blend。"""
from pathlib import Path
import bpy,sys,time,json,os
ROOT=Path(__file__).resolve().parents[2]
s=bpy.context.scene
arg=sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else []
MODE=arg[0] if arg else 'draft'
assert MODE in ('draft','final','interior')
width=960 if MODE=='draft' else 1600
s.render.engine='CYCLES'
p=bpy.context.preferences.addons['cycles'].preferences
p.compute_device_type='OPTIX';p.refresh_devices()
for d in p.devices:d.use=d.type=='OPTIX'
if not any(d.use for d in p.devices):raise RuntimeError('机器的 OptiX 模式不可用，未无声切换为 CPU')
s.cycles.device='GPU'; s.cycles.samples=16 if MODE=='draft' else 36
s.cycles.use_denoising=True;s.cycles.adaptive_threshold=.046 if MODE=='draft' else .036
s.render.resolution_x=width;s.render.resolution_y=round(width*.75);s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8' if MODE=='draft' else '16'
target=(ROOT/'views-district' if MODE=='final' else ROOT/'checks'/'district-final'/MODE);target.mkdir(parents=True,exist_ok=True)
cameras=['01  /  At the door','04  /  By the sill']+[o.name for o in sorted(s.objects,key=lambda x:x.name) if o.type=='CAMERA' and o.name.startswith('D') and o.name[1:3].isdigit()]
if len(arg)>1:
    a=set(arg[1].split(','))
    cameras=[x for x in cameras if x.split(' ')[0] in a]
elif MODE=='interior':cameras=cameras[:6]
names=['Bedroom threshold','Upper gallery','Stairwell','Ground lobby','Building entry','Night walk','Across the junction','East lane','Kitchen detail','Shared service room','Bookseller detail','Looking back at the apartment','Pocket park']
out=[]
for name in cameras:
    o=s.objects.get(name)
    if o is None:continue
    ident=name.split(' ')[0]
    title=names[int(ident[1:])-1] if ident.startswith('D') else ('Lain bedroom' if ident=='01' else 'View from the sill')
    p=target/f'{ident} {title}.png'
    s.camera=o;s.render.filepath=str(p)
    a=time.monotonic();print('RENDER',ident, width, s.cycles.samples,flush=True)
    bpy.ops.render.render(write_still=True)
    assert p.is_file() and p.stat().st_size>12000,p
    test=bpy.data.images.load(str(p),check_existing=False)
    assert tuple(test.size)==(width,round(width*.75))
    pix=test.pixels;stride=max(4,(len(pix)//193//4)*4); probes=[max(pix[i:i+3]) for i in range(0,len(pix)-4,stride)]
    assert len([c for c in probes if c>.012])>=10, f'曝光为空或机位被遮挡: {name}'
    bpy.data.images.remove(test)
    out.append({'file':p.name,'size':[width,round(width*.75)],'camera':name,'seconds':round(time.monotonic()-a,2)})
    print('SAVED',p.name,out[-1]['seconds'],flush=True)
manifest=target/'render-manifest.json'
old=json.loads(manifest.read_text(encoding='utf-8')) if manifest.exists() and len(arg)>1 else []
rows={a['file']:a for a in old+out}
manifest.write_text(json.dumps(list(rows.values()),indent=2,ensure_ascii=False),encoding='utf-8')
