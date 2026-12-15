import bpy,json
from pathlib import Path
from mathutils import Vector as V
from itertools import combinations
S=bpy.context.scene
ROOT=Path(__file__).resolve().parents[2]
bpy.context.view_layer.update()
def mytree(o):
    return [o]+[d for c in o.children for d in mytree(c)]
def mm(vv):
    return [[round(min(x[i] for x in vv),7),round(max(x[i] for x in vv),7)] for i in range(3)]
def boxes(o,m):
    return mm([m @ V(x) for x in o.bound_box]) if o.type=='MESH' else None
roots=['NAVI  /  19-inch main','Japanese JIS  /  keyboard','Three-button mouse','Writing desk  /  stained oak','Main  /  tachibana','Sub monitor  /  terminal','Security CRT  /  waiting','Desk  /  patch block','Headphones  /  over-ear']
with open(ROOT/'checks/refine-desk/inventory.json','w',encoding='utf8') as f:
    inv={}
    for n in roots:
        r=S.objects[n];inv[n]=[dict(n=o.name,p=o.parent.name if o.parent else None,l=[round(v,7) for v in o.location],rot=[round(v,7) for v in o.rotation_euler],lbox=boxes(o,o.matrix_local),bbox=boxes(o,o.matrix_world),m=o.data.materials[0].name if o.type=='MESH' else None) for o in mytree(r)]
    json.dump(inv,f,indent=1,ensure_ascii=False)
k=[o for o in mytree(S.objects[roots[1]]) if o.type=='MESH' and o.name.startswith('Key  /  ')]
for a,b in combinations(k,2):
    A=boxes(a,a.matrix_local);B=boxes(b,b.matrix_local)
    O=[min(x[1],y[1])-max(x[0],y[0]) for x,y in zip(A,B)]
    if min(O)>1e-6:print('KEY_COLLISION', a.name,b.name, O)
for n in ['Three-button mouse','Writing desk  /  stained oak','Main  /  tachibana','Desk  /  patch block','Headphones  /  over-ear']:
    print(n)
    for row in inv[n]:
        if row['p']==n or any(s in row['n'] for s in ['Relief','plug','relief','Pass','pass','Screw','lead']):
            print(row['n'],row['l'],row['bbox'])
