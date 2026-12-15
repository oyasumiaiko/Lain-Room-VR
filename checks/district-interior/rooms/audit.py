import bpy,sys,json,math
from pathlib import Path
from mathutils import Vector
P=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(P/'src/district-interior'))
from core import Kit
from rooms import apply
bpy.ops.wm.read_factory_settings(use_empty=True)
s=bpy.context.scene
kit=Kit(s)
d=apply(kit)
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
samples=0;low=8
for lane in d['entry_routes']:
 for ea,eb in zip(lane,lane[1:]):
  a,b=Vector((*ea,0)),Vector((*eb,0));dif=b-a
  normal=Vector((-dif.y,dif.x,0)).normalized()
  for j in range(31):
   p=a+dif*j/30
   for k in range(-3,4):
    center=p+normal*(k*.066)
    rs=s.ray_cast(dg,center+Vector((0,0,1.55)),Vector((0,0,-1)),distance=1.7)
    # Door coordinate can fall exactly on module seam: run fully inside room only.
    if center.x>-1.305:continue
    assert rs[0] and abs(rs[1].z)<.051,(p,center,rs[1],rs[-2].name if rs[0] else None)
    rs=s.ray_cast(dg,center+Vector((0,0,1.55)),Vector((0,0,1)),distance=1.5)
    if rs[0]:low=min(low,rs[1].z)
    samples+=1
assert low>2.0
d.update(objects=len(kit.root.all_objects),mesh_count=sum(o.type=='MESH' for o in kit.root.all_objects),walking_samples=samples,lowest_overhead=low)
assert not bpy.data.libraries and not [i for i in bpy.data.images if i.source=='FILE']
print('ASSIGNMENT ROOMS VERIFIED',d,flush=True)
(Path(__file__).parent/'rooms-qa.json').write_text(json.dumps(d,indent=2),encoding='utf8')
# Closing plane outside owned boundary used just as photographer's wall, never exported.
kit.section('Preview only');mat=kit.mat('temporary wall','998e79')
for y,h in [(-5.246,.97),(-3.191,1.206),(-8.426,1.048),(-6.274,1.248)]:
 kit.box('Mock corridor wall',(-1.235,y,1.285),(.08,h,2.57),mat,.0)
s.world=bpy.data.worlds.new('Preview sky');s.world.use_nodes=True
s.world.node_tree.nodes.get('Background').inputs[0].default_value=(.075,.084,.126,1)
s.world.node_tree.nodes.get('Background').inputs[1].default_value=.26
s.render.engine='BLENDER_EEVEE'
s.render.resolution_x=920;s.render.resolution_y=690;s.render.resolution_percentage=100
s.view_settings.view_transform='AgX'
for nm,p,t,l in [
 ('Kitchen entrance',(-1.285,-4.446,1.554),(-4.24,-4.57,1.02),23.0),
 ('Domestic details',(-2.564,-4.038,1.28),(-4.480,-4.444,.92),29.0),
 ('Utility entrance',(-1.476,-7.767,1.553),(-2.960,-6.546,.989),19.5),
 ('Bath room',(-3.431,-7.575,1.552),(-4.411,-8.387,.88),21.0),
]:
 s.camera=kit.camera(nm,p,t,l);s.render.filepath=str(Path(__file__).parent/(nm+'.jpg'))
 s.render.image_settings.file_format='JPEG';bpy.ops.render.render(write_still=True)
