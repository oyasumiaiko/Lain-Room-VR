"""小道具抽检：以最终求值后的网格检查装订纸张和拆下盖板。"""
from pathlib import Path
import bpy,json,itertools
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
ROOT=Path(__file__).resolve().parents[2];d=bpy.context.evaluated_depsgraph_get()
def tree(o):
    e=o.evaluated_get(d)
    m=e.data
    m.calc_loop_triangles()
    vs=[e.matrix_world@v.co for v in m.vertices]
    fs=[p.vertices[:] for p in m.loop_triangles]
    return BVHTree.FromPolygons(vs,fs,all_triangles=True)
def pairs(L,R):
    trees={o:tree(o) for o in set(L+R)}
    return {f'{a.name}|{b.name}':len(hits) for a,b in itertools.product(L,R)
            if a!=b and (hits:=trees[a].overlap(trees[b]))}
b=bpy.data.objects['NAVI  /  opened service manual']
c=bpy.data.objects['PC  /  open chassis']; l=bpy.data.objects['Service  /  detached cover']
ls=[x for x in b.children if x.name.startswith('Limp laid leaf')]
a=[x for x in b.children if x.name.startswith('Bound signatures')]
both={'leaf_to_leaf':pairs(ls,ls),'leaf_to_core':pairs(ls,a),
      'detached_lid_to_open_case':pairs([x for x in l.children if x.type=='MESH'],[x for x in c.children if x.type=='MESH'])}
(ROOT/'checks/refined/small_prop_contacts.json').write_text(json.dumps(both,ensure_ascii=False,indent=2),encoding='utf8')
print(json.dumps(both))
