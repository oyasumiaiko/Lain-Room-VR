import bpy,json,math,re
from pathlib import Path
from mathutils import Vector
p=Path(__file__).parent
S=bpy.context.scene
def obj(o):
    a=[o.matrix_world@Vector(v) for v in o.bound_box]
    return (list(round(v,4) for v in o.matrix_world.translation),
        tuple(tuple(round(f(v[i] for v in a),4) for i in range(3)) for f in [min,max]) if o.type=='MESH' else None,
        o.parent.name if o.parent else '',
        tuple(m.name for m in o.data.materials) if o.type=='MESH' else (),
        len(o.data.vertices) if o.type=='MESH' else 0)
d={}
for c in bpy.data.collections:
    if c.name.startswith(('10','11','12','13','14','20','21','22','23','43')):
        d[c.name]={o.name:obj(o) for o in c.objects if (o.type=='EMPTY' or re.match(r'(?i)(Pale presswork|upper lip|Shield|Case|Host cabinet|Union|Coax|Water|Plinth|West feed adapter|Intake plate|Brazed|Sling|Wall  /  pipe|Exhaust  /  |Controll|Heated|Return  /  |Air  /  |Copper  /  side|Inspection leads|Loom)',o.name) or c.name.startswith(('20','21','22')))}
(p/'inspect-original.json').write_text(json.dumps(d,indent=1,ensure_ascii=False),encoding='utf-8')
for c,os in d.items():
  print(c)
  if not c.startswith(('20','21','22','23','43')):
    for n,v in os.items():
      if any(s in n for s in ('Case','Shield','Lip','Host cabinet','Disk band','Bridge','H-02','Upper lip','Water','Plinth')):print(n,v[:3])
  else:
    for n,v in os.items():
      if any(s in n for s in ('rack','Exhaust  /','Return  /','Air  /','Heated','Threaded','Crimp','Sling','Sight  /','Chiller  /','Ferrule','Copper','West feed','Intake plate')):print(n,v[:3])
