import bpy,json,math
from mathutils import Vector
from pathlib import Path
ref=bpy.data.objects.get('H-02  /  monitor base')
M=ref.matrix_world.inverted()
out={}
def ser(o,G):
    P=[G@o.matrix_world@Vector(c) for c in o.bound_box]
    return [o.name,o.parent.name if o.parent else None,[round(x,5) for x in (G@o.matrix_world).translation], [[round(fn(x[i] for x in P),6) for i in range(3)] for fn in (min,max)],o.data.materials[0].name if o.type=='MESH' else None]
for q in [ref,bpy.data.objects.get('West  /  free-standing units'),bpy.data.objects.get('North  /  storage rack'),bpy.data.objects.get('PC  /  open chassis'),bpy.data.objects.get('Service  /  detached cover')]:
    def selected(o):
        return any(o.name.startswith(p) for p in ('Card guide','Service rail','Blower','Upper lip','Chassis cavity','Pale presswork','Main turbine','Forged cowl','Host cooler','Guard strut','Die-cast body','Fan bore','Fan recess','Pressed blade','Concentric wire','Intake','Case','Front','Drive','Access','Card','Expansion card','Bracket','ROM','Stamped','Internal loom','PSU','Power supply','Patch panel','PC fascia','Return flange','Extrusion','Tower','Cover','Removable','Return lip','Silk','House','Pin','Plug recess','Phenolic','Bus header','Edge connector','Tray'))
    out[q.name]=[ser(o,q.matrix_world.inverted()) for o in tuple(q.children_recursive) if selected(o)]
out["external H02"]=[ser(o,M) for o in bpy.context.scene.objects if o.name.startswith(('Copper  /  side drain','Inspection leads')) or o.name.startswith('Unrelated') or (o.name.startswith(('Ferrule','Cup','Seal')) and abs(o.location.x+.418)<.001 and abs(o.location.z-.418)<.001)]
out["materials"]=[x.name for x in bpy.data.materials]
Path(__file__).with_name("baseline.json").write_text(json.dumps(out,indent=1),encoding="utf8")
