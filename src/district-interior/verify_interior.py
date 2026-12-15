from pathlib import Path
import bpy,sys,json,math
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).parent))
from core import ROOT,OUT,CHECK
from build_interior import assert_old,sha
s=bpy.context.scene
assert_old()
R=3.1/18;GO=.272;N=-3.994
assert set(c.name for c in s.collection.children)=={'DISTRICT_INTERIOR'}
c=s.collection.children['DISTRICT_INTERIOR']
assert len(c.children)>=7 and len(c.all_objects)>=450
assert not bpy.data.libraries and all(i.packed_file for i in bpy.data.images if i.users and i.source=='FILE')
dg=bpy.context.evaluated_depsgraph_get()
tests=[
 ('From bedroom to upper corridor',(-.31,-2.478,0),(-.31,-6.72,0)),
 ('Upper landing lateral',(-.31,-6.72,0),(.414,-6.72,0)),
 ('Upper landing approach',(.414,-6.72,0),(.414,-6.184,0)),
 ('Upper descending stairs',(.414,-6.161,.0),(.414,-4.002,-1.55)),
 ('Switchback onto landing',(.414,-3.989,-1.55),(.414,-3.613,-1.55)),
 ('Switchback to lower flight',(.414,-3.601,-1.55),(1.564,-3.601,-1.55)),
 ('Lower landing approach',(1.564,-3.613,-1.55),(1.564,-3.986,-1.55)),
 ('Lower descending stairs',(1.564,-4.006,-1.55),(1.564,-6.161,-3.10)),
 ('Ground vestibule approach',(1.564,-6.185,-3.10),(1.564,-7.151,-3.10)),
 ('Street entry threshold',(1.564,-7.151,-3.10),(2.209,-7.151,-3.10)),
 ('Private kitchen entrance',(-.42,-4.27,0),(-1.53,-4.27,0)),
 ('Private laundry entrance',(-.52,-7.365,0),(-1.56,-7.365,0)),
 ('Shared service door',(-.43,-8.01,-3.10),(-1.57,-8.01,-3.10)),
]
details={};errors=[]
for key,aa,bb in tests:
 a,b=Vector(aa),Vector(bb);d=b-a;side=Vector((-d.y,d.x,0)).normalized()
 heights=[];fops=0;minh=15; body=[]
 for j in range(32):
  w=(j+.22)/32;p=a.lerp(b,w)
  for i in [-.17,0,.17]:
   xy=p+side*i
   hit=s.ray_cast(dg,xy+Vector((0,0,.32)),Vector((0,0,-1)),distance=.55)
   if not hit[0]:
    errors.append((key,'floor',tuple(round(k,4) for k in xy)));continue
   z=hit[1].z
   if abs(z-p.z)>.194:errors.append((key,'step deviation',round(z-p.z,4),hit[4].name))
   origins=Vector((xy.x,xy.y,z+.116))
   h=s.ray_cast(dg,origins,Vector((0,0,1)),distance=3.12)
   if h[0]:
    height=h[1].z-z;minh=min(minh,height);heights.append(height)
    if height<1.98:errors.append((key,'overhead or obstruction',round(height,3),h[4].name))
   fops+=1
  if j not in list(range(2))+[31]:
   for zz in [.45,1.14,1.64]:
    h=s.ray_cast(dg,p+Vector((0,0,zz))-.16*side,side,distance=.32)
    if h[0]:
     body.append(h[4].name)
     errors.append((key,'body width',h[4].name,tuple(round(k,4) for k in p)))
 details[key]={'floor_probes':fops,'minimum_headroom_m':round(minh,4) if heights else None,'headroom_ray_depth_m':3.12,'blocking':sorted(set(body))}
r={'sha':sha(Path(bpy.data.filepath)),'route_tests':details,'errors':errors}
(CHECK/'routing.json').write_text(json.dumps(r,indent=2),encoding='utf8')
print('INTERIOR QA',len(errors),'issues',len(tests)*96,'rays',json.dumps(errors[:30]),flush=True)
assert not errors,errors[:12]
