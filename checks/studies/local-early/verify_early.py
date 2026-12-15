"""Read-only current room placement and early NAVI mesh/camera checks."""
import bpy,json
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
sc=next(s for s in bpy.data.scenes if s.name.startswith('01  /'))
bpy.context.window.scene=sc;dg=bpy.context.evaluated_depsgraph_get()
nav=next(o for o in sc.objects if o.name.startswith('02 / NAVI first installation'))
d=nav.matrix_world.to_3x3()@V((0,1,0))
out={}
for x in (-.163,0,.163):
    for z in (.142,.244,.394):
        hit,p,no,i,o,_=sc.ray_cast(dg,nav.matrix_world@V((x,-.095,z)),d,distance=.22)
        assert hit and ('screen' in o.name.lower() or 'logon' in o.name.lower() or 'eye /' in o.name.lower()),(x,z,o.name if hit else None)
        out[f'Glass {x}, {z}']=o.name
cables=[o for o in sc.objects if o.name.startswith('Seated early input lead')]
assert len(cables)==2
def tree(o):
    o=o.evaluated_get(dg);m=o.data;m.calc_loop_triangles()
    pts=[o.matrix_world@v.co for v in m.vertices]
    return BVHTree.FromPolygons(pts,[p.vertices[:] for p in m.loop_triangles],all_triangles=True)
hazards=[]
for o in cables:
    t=tree(o)
    for p in sc.objects:
        if p.type=='MESH' and ('Worktop' in p.name or 'Wood worktop' in p.name or 'Wedge' in p.name or 'cast plinth' in p.name or 'Keycap' in p.name):
            n=len(t.overlap(tree(p)))
            if n:hazards.append([o.name,p.name,n])
out['Unexpected cable geometry candidates']=hazards
o=next(o for o in sc.objects if o.name.startswith('NAVI stand / low cast plinth'))
floor_clear=min((o.matrix_world@V(p)).z for p in o.bound_box)-.749
assert abs(floor_clear)<.001
out['NAVI plinth clearance (mm)']=round(floor_clear*1000,4)
out['Views']=[(o.name,round(o.location.z,3)) for o in sc.objects if o.type=='CAMERA']
out['Custom graphic packed']=bool(bpy.data.images['02 / Original indigo login graphic'].packed_file)
for y,wanted in [(-.60,'Quiet glass'),(1.218,'Window embrasure')]:
    hit,p,n,_i,o,_m=sc.ray_cast(dg,V((1.4,y,1.967)),V((1,0,0)),distance=1.4)
    assert hit and wanted in o.name,(y,wanted,o.name if hit else None)
    out['East wall center ray at Y='+str(y)]=o.name
m=next(o for o in sc.objects if o.name.startswith('01 · Mattress') and o.parent and 'Low bed' in o.parent.name)
out['Mattress shell minimum (m)']=round(min((m.matrix_world@V(p)).z for p in m.bound_box),4)
assert 0<=out['Mattress shell minimum (m)']<.022
direction=nav.matrix_world.to_3x3()@V((0,-1,0))
assert direction.x<-.99
out['NAVI facings degrees / into room']=list(direction)
assert out['Custom graphic packed']
assert not any('Heated line' in o.name or 'H-02' in o.name for o in sc.objects)
print(json.dumps(out,indent=2,ensure_ascii=False))
(Path(__file__).parent/'verify_early.json').write_text(json.dumps(out,indent=2),encoding='utf8')
