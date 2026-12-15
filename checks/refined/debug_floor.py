import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'/'refine'))
from floor import audit
def B(o,dg=None):
    mesh=o.evaluated_get(dg).data if dg else o.data
    vs=[o.matrix_world@v.co for v in mesh.vertices]
    mesh.calc_loop_triangles();ts=[t.vertices[:] for t in mesh.loop_triangles]
    b=BVHTree.FromPolygons(vs,ts,all_triangles=True)
    return vs,ts,b
D=bpy.context.evaluated_depsgraph_get()
A=bpy.data.objects['CH-04 / primary insulated return'];B1=bpy.data.objects['West / cloth covered telemetry']
a,t,m=B(A);b,u,n=B(B1)
hits=m.overlap(n)
for te in hits[::9]:
    i,j=te
    print('PAIR',list(sum((a[k] for k in t[i]),V((0,0,0)))/3),list(sum((b[k] for k in u[j]),V((0,0,0)))/3))
print('measured',audit())
qa=[]
cols=['13  •  Mainframe | louvered compressor & open boards','14  •  Side bank | CRT & tower cluster','40  •  Notes | the half-finished repair','10  •  NAVI | desk, controls & chair','48  •  Refined floor | open folio and repair tools','22  •  Overhead circuits | cable ladders']
raw=[o for c in cols if c in bpy.data.collections for o in bpy.data.collections[c].objects if o.type=='MESH']
raw=[o for o in raw if o.dimensions.x*o.dimensions.y*o.dimensions.z>3e-6]
for wire in bpy.data.collections['23  •  Floor | heavy and signal leads'].objects:
    wv,wt,W=B(wire);R=[(min(p[k] for p in wv),max(p[k] for p in wv)) for k in range(3)]
    for o in raw:
        pts=[o.matrix_world@V(p) for p in o.bound_box]
        if any(min(p[k] for p in pts)>hi or max(p[k] for p in pts)<lo for k,(lo,hi) in enumerate(R)):continue
        ovs,of,OV=B(o,D)
        ov=W.overlap(OV)
        if ov:
            ib,jb=ov[len(ov)//2];cen=sum((wv[k] for k in wt[ib]),V((0,0,0)))/3
            qa.append([len(ov),wire.name,o.name,tuple(round(g,4) for g in cen)])
for q in sorted(qa,reverse=True)[:80]:print('OBSTACLE',q)
