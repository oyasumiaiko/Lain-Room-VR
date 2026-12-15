"""检查玩偶与金属窗轨/玻璃的相交。窗台的亚毫米压毛接触故意不统计。"""
from pathlib import Path
import bpy,sys,json
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
folder=Path(__file__).resolve().parent
bpy.context.view_layer.update()
dg=bpy.context.evaluated_depsgraph_get()
def edges(o):
    ev=o.evaluated_get(dg); me=ev.data; t=ev.matrix_world
    return BVHTree.FromPolygons([t@v.co for v in me.vertices],[list(p.vertices) for p in me.polygons])
orig=bpy.data.objects
shells=[o for o in orig if o.type=='MESH' and o.name.startswith(('Sash stile','Sash rail','Quiet glass','Track','Extruded double sash track'))]
toys=[]
for n in ('01  •  Taro','02  •  Little bear','03  •  Mugi','04  •  Panda','05  •  Cinnamon'):
    toys.append(orig[n])
out={}
for parent in toys:
    pairs=[]
    for o in parent.children_recursive:
        if o.type!='MESH' or not o.name.startswith(('Terry  /  torso','Terry  /  haunch','Terry  /  head','Terry  /  foreleg')) or o.name.endswith('/  nap'):continue
        world=[o.matrix_world@V(v) for v in o.bound_box]
        if max(v.x for v in world)<2.045:continue
        b=edges(o)
        for f in shells:
            c=edges(f);hit=b.overlap(c)
            if hit:pairs.append((o.name,f.name,len(hit)))
    out[parent.name]=pairs
p=folder/('seats-orig.json' if Path(bpy.data.filepath).name.startswith('Layer ') else 'seats-refined.json')
p.write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf8')
print(out,flush=True)
