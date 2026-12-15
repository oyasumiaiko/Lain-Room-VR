import sys,pathlib,json
root=pathlib.Path(__file__).resolve().parents[3];sys.path.insert(0,str(root/'src/district-interior'))
import bpy
from mathutils import Vector
from collections import Counter
from core import Kit
import lobby
s=bpy.context.scene
for o in list(s.objects):bpy.data.objects.remove(o,do_unlink=True)
c=Kit(s); result=lobby.apply(c)
import shell
shell.apply(c)
c.section('QA lights')
c.area('QA exterior light',(2.81,-6.67,-1.16),(.34,-7.65,-2.21),1.1,18,'9bb8df')
dg=bpy.context.evaluated_depsgraph_get()
routes={'straight exit':[(x,-7.15,-1.548) for x in (-1.16,-.72,0,.52,1.02,1.5,1.92,2.20)],'side room entry':[(x,-8.03,-1.548) for x in (-.40,-1.05,-1.40,-1.8,-2.3,-2.7,-3.15)]}
for name,pp in routes.items():
 for p,q in zip(pp,pp[1:]):
  d=Vector(q)-Vector(p)
  for z in (-.58,0,.34):
   for w in (-.24,0,.24):
    hit=s.ray_cast(dg,Vector(p)+Vector((0,w,z)),d.normalized(),distance=d.length)
    assert not hit[0],(name,p,q,w,z,hit[4].name)
print('LOBBY QA:',Counter(o.type for o in c.root.all_objects),len([o for o in c.root.all_objects if o.type=='MESH']),result,flush=True)
s.render.engine='BLENDER_EEVEE'
s.render.resolution_x=1100;s.render.resolution_y=740;s.render.resolution_percentage=100
s.view_settings.view_transform='AgX';s.view_settings.exposure=.6
for name,pos,look,lens in [('Entry foyer',(-.87,-6.78,-1.548),(.75,-8.4,-1.85),22),('Utility side room',(-1.98,-7.98,-1.548),(-4.26,-6.69,-2.11),21)]:
 s.camera=c.camera(name,pos,look,lens)
 s.render.filepath=str(pathlib.Path(__file__).parent/(name+'.png'))
 bpy.ops.render.render(write_still=True)

