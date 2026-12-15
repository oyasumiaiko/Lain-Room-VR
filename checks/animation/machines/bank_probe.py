import bpy,sys
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
root=Path.cwd();sys.path.insert(0,str(root/'src'/'animation'))
import atelier,machines,room,loom,direction
s=bpy.data.scenes.new('Isolated combined right bay proof');atelier.init_scene(s)
c=atelier.Studio(s,'Combined bank geometry')
for mod in (room,machines,loom):mod.apply(c)
direction.rig_night(c);direction.views_night(c)
c.use('Test local green')
c.h.area('Validation green sliver',(1.55,.489,.969),(1.05,.34,.75),.20,1.6,'92c7a5',.14)
dg=bpy.context.evaluated_depsgraph_get();dg.update()
bank=next(o for o in s.objects if o.name.startswith('Inspection bank /'))
def objects_in(region):
    return [o for o in s.objects if o.type=='MESH' and all(max((o.matrix_world@V(p))[j] for p in o.bound_box)>=lo and min((o.matrix_world@V(p))[j] for p in o.bound_box)<=hi for j,(lo,hi) in enumerate(region))]
def bnd(o):
    pts=[o.matrix_world@V(p) for p in o.bound_box]
    return [(min(p[j] for p in pts),max(p[j] for p in pts)) for j in range(3)]
def overlap(a,b): return all(ahi>=blo and alo<=bhi for (alo,ahi),(blo,bhi) in zip(a,b))
targets=set(o for o in bank.children_recursive if o.type=='MESH')
looms=[o for o in s.objects if o.type=='MESH' and o.name.startswith('Inspection | individually seated umbilical')]
gather=objects_in(((1.18,2.05),(.239,1.765),(-.02,1.55)))
parts={}
def bvh(o):
    if o not in parts:
        e=o.evaluated_get(dg);m=e.to_mesh()
        parts[o]=BVHTree.FromPolygons([e.matrix_world@v.co for v in m.vertices],[tuple(p.vertices) for p in m.polygons])
        e.to_mesh_clear()
    return parts[o]
checks={}
for k,v in [('bank',targets),('harness',looms)]:
    found=[]
    for o in v:
        for u in gather:
            if u==o or u in targets or u in looms or not overlap(bnd(o),bnd(u)):continue
            if u.name.startswith(('Return stack | seated cable union','Inspection | caster-facing strain relief','Floor |')):continue
            matches=bvh(o).overlap(bvh(u))
            if matches:found.append((o.name,u.name,len(matches)))
    checks[k]=found
print('BANK_GEOM',checks,flush=True)
import json
(root/'checks/animation/machines/bank.json').write_text(json.dumps(checks,indent=2),encoding='utf-8')
if '--render' in sys.argv:
    s.render.resolution_x=940;s.render.resolution_y=705
    s.render.image_settings.color_depth='8'
    if hasattr(s.eevee,'taa_render_samples'):s.eevee.taa_render_samples=20
    s.render.filepath=str(root/'checks/animation/machines/bank.png')
    bpy.ops.render.render(write_still=True)
