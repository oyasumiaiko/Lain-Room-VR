"""Triangle BVH audit of selected duct surfaces vs static objects. Narrowphase
raw and evaluated mesh intersections are reportable physical surface crossings,
not bounding boxes. Intended interference in gasket/duct fixtures is isolated by collection.
"""
import bpy,sys,json
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from collections import defaultdict
p=Path(__file__).parent
ctx=bpy.context
D=ctx.evaluated_depsgraph_get()
D.update()
meshes={}; bounds={}
for o in ctx.scene.objects:
    if o.type!='MESH':continue
    a=[o.matrix_world@V(v) for v in o.bound_box]; bounds[o.name]=([min(v[i] for v in a) for i in range(3)],[max(v[i] for v in a) for i in range(3)])
def tree(o):
    if o.name in meshes:return meshes[o.name]
    E=o.evaluated_get(D); m=E.to_mesh(); m.calc_loop_triangles()
    v=[E.matrix_world@x.co for x in m.vertices]
    t=[tuple(q.vertices) for q in m.loop_triangles]
    F=BVHTree.FromPolygons(v,t,all_triangles=True); E.to_mesh_clear()
    meshes[o.name]=[F,v,t]; return meshes[o.name]
def overlaps(a,b,c,d):
    return all(c[i]<b[i] and a[i]<d[i] for i in range(3))
large=('Exhaust  /  west riser','Exhaust  /  processor feed','Exhaust  /  window return','Air  /  compressor','Return  /  main condenser','Heated line')
D2={}
for name in large:
    duct=bpy.data.objects[name]; T,vt,tt=tree(duct); a,b=bounds[name]; pairs=[]
    for on,(c,d) in bounds.items():
        if on==name or not overlaps(a,b,c,d):continue
        o=bpy.data.objects[on]
        if any(q.name.startswith(('20R','21R','43R')) for q in o.users_collection) and on not in large:continue
        Q,vq,tq=tree(o); hit=T.overlap(Q)
        if not hit:continue
        idx=set(i for i,j in hit)
        v=[vt[k] for i in idx for k in tt[i]]
        here=sum(v,V())/len(v)
        pairs.append((on, len(hit), tuple(round(x,3) for x in here),o.parent.name if o.parent else ''))
    D2[name]=sorted(pairs,key=lambda v:v[1],reverse=True)
    print(name,len(pairs),D2[name][:32],flush=True)
suffix='proof' if bpy.data.filepath.endswith('proof.blend') else ('original' if bpy.data.filepath.endswith('Layer 09 - Lain.blend') else 'integrated')
(p/('intersections-'+suffix+'.json')).write_text(json.dumps(D2,ensure_ascii=False,indent=1),encoding='utf-8')
