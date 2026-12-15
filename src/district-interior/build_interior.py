from pathlib import Path
import sys,bpy,json,hashlib,math,importlib
from collections import Counter
from core import ROOT,CHECK,OUT,Kit
OLD={
 'Layer 09 - Lain.blend':'BA052735332F2C9C319BBAA74F80A9486F8106D861E241BC463936943192BD23',
 'Layer 09 - Lain - Refined.blend':'12BC9F8FB4A1C7F59B270FA24F958E55A8AB67BB216FC74317ADD8527BF10308',
 'Lain Room - Scene Studies.blend':'A5CE0C648874D6DB551E135634E8432B80721DE56589FB8663C69AB836273B8E',
 'Lain Room - Animation Art Direction.blend':'6E58095E3F43272219AD8E792DACEBF88EF17FAD8E0F24A5CA414CD3F870F06D',
 'Lain Room - Painted Background.blend':'BFCA9C18E65E57EA570BE8785BEFFA04C335A19FB38F369505D6979404EF9615'}
def sha(p):
 with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest().upper()
def assert_old():
 result={k:sha(ROOT/k) for k in OLD};assert result==OLD,result;return result
def setup(s):
 s.name='DISTRICT / Interior handoff'
 s.render.engine='CYCLES';s.cycles.samples=48;s.cycles.use_denoising=True
 s.render.resolution_x=1800;s.render.resolution_y=1350;s.render.resolution_percentage=100
 s.view_settings.view_transform='AgX';s.view_settings.look='AgX - Medium High Contrast'
 s.view_settings.exposure=.60
 w=bpy.data.worlds.new('Quiet late-night outside fill / preview only');w.use_nodes=True
 b=w.node_tree.nodes.get('Background');b.inputs[0].default_value=(.098,.142,.244,1);b.inputs[1].default_value=.25
 s.world=w
 s.render.image_settings.color_mode='RGB'
def run(mode):
 assert bpy.app.background and not bpy.data.filepath and mode in ('candidate','final')
 assert_old()
 s=bpy.context.scene
 for o in tuple(s.objects):bpy.data.objects.remove(o,do_unlink=True)
 for col in tuple(s.collection.children):bpy.data.collections.remove(col)
 setup(s);c=Kit(s);check={}
 for n in ('shell','stairs','hall','rooms','lobby'):
  if mode=='candidate' and not (ROOT/'src/district-interior'/(n+'.py')).exists():continue
  check[n]=importlib.import_module(n).apply(c)
  print('INTERIOR MODULE',n,len(c.root.all_objects),flush=True)
 c.section('D90  •  Guides | survey, route stations and first-person review cameras')
 route=[(-.29,-2.483,0),(-.29,-3.86,0),(-.31,-6.72,0),(.415,-6.70,0),(.415,-6.174,0),(.415,-3.838,-1.55),(1.565,-3.786,-1.55),(1.565,-6.22,-3.10),(1.565,-7.151,-3.10),(2.216,-7.151,-3.1)]
 for j,p in enumerate(route):
  o=c.mark('DIST_INT_ROUTE_%02d'%j,p);o['Floor marker (m)']=p[-1]
 s.camera=c.camera('D-I01 / The hall beyond Lain',(-.326,-2.515,1.553),(-.54,-6.872,1.173),23.5)
 c.camera('D-I02 / Looking down at the switchback',(.418,-6.627,1.554),(.59,-3.639,-.422),26)
 c.camera('D-I03 / Mid landing and lower exit',(1.466,-3.344,.018),(1.617,-6.89,-1.853),24)
 c.camera('D-I04 / The shared entrance at night',(1.69,-6.55,-1.547),(1.515,-8.63,-1.91),23)
 c.camera('D-I05 / At the private kitchen doorway',(-.69,-4.23,1.553),(-3.29,-4.17,1.28),23.5)
 c.camera('D-I06 / Grounds at the entrance',(2.68,-7.14,-1.547),(.68,-7.37,-1.80),23)
 c.camera('D-I07 / Service room transition',(-.34,-8.03,-1.547),(-3.56,-7.10,-2.12),22.7)
 c.finish()
 bpy.context.view_layer.update()
 q=s.camera.matrix_world.to_quaternion();p=s.camera.matrix_world.translation
 from mathutils import Vector
 for screen in bpy.data.screens:
  for a in screen.areas:
   if a.type=='VIEW_3D':
    sp=a.spaces.active;rv=sp.region_3d
    rv.view_perspective='PERSP';rv.view_rotation=q;rv.view_distance=2;rv.view_location=p+q@Vector((0,0,-2))
    sp.clip_start=.025;sp.clip_end=120;sp.lens=44.;sp.overlay.show_overlays=False
 s['Survey']='Bedroom threshold origin remains fixed; z0 upstairs / -3.10 finished public exit'
 s['Open street threshold']='(2.216, -7.15, -3.10)'
 s['Packing']='DISTRICT_INTERIOR and descendants contain all module objects.'
 bpy.ops.file.pack_all()
 assert all(o.name in c.root.all_objects for o in s.objects)
 assert all(i.packed_file for i in bpy.data.images if i.users and i.source=='FILE')
 assert not bpy.data.libraries
 out=OUT if mode=='final' else CHECK/'candidate.blend'
 out.parent.mkdir(parents=True,exist_ok=True);CHECK.mkdir(parents=True,exist_ok=True)
 bpy.context.preferences.filepaths.save_version=0
 bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)
 audit={'scope':'district interior, reference room external to this module','sha':sha(out),'old':assert_old(),'objects':dict(Counter(o.type for o in c.root.all_objects)),'route':route,'status':check}
 (CHECK/(mode+'.json')).write_text(json.dumps(audit,default=str,indent=2),encoding='utf8')
 print('DISTRICT INTERIOR BUILD COMPLETE',audit['sha'],audit['objects'],flush=True)
