import bpy, json
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
S=bpy.context.scene;G=bpy.context.evaluated_depsgraph_get()
w=lambda o: [[min((o.matrix_world@V(v))[j] for v in o.bound_box),max((o.matrix_world@V(v))[j] for v in o.bound_box)] for j in range(3)]
trees={}
def tree(o):
    if o in trees:return trees[o]
    e=o.evaluated_get(G); m=e.data
    m.calc_loop_triangles()
    t=BVHTree.FromPolygons([e.matrix_world@v.co for v in m.vertices],[t.vertices[:] for t in m.loop_triangles],all_triangles=True)
    trees[o]=t;return t
def collide(A,B):
    found=[]
    B=[(o,w(o)) for o in B if o.type=='MESH']
    for x in A:
        if x.type!='MESH':continue
        a=w(x)
        for y,b in B:
            if x==y or any(ah<bl or al>bh for (al,ah),(bl,bh) in zip(a,b)):continue
            k=tree(x).overlap(tree(y))
            if k:found.append([x.name,y.name,len(k)])
    return found
lookup=lambda pre:[o for o in S.objects if o.name.startswith(pre)]
bed=lookup('03 · Low bed')[0];plant=lookup('Expansion stage / window cylinder')[0]
glass=lookup('Quiet glass')
new_wires=lookup(('Window / hanging active conductors','Window / catenary','Outside / bowed egress','Egress / indoor wall hop'))
A=[];heads=[]
for i in range(61):
    t=i/60;y=-2.181+2.598*t;x=-.33+.765*min(1.,t/.617)
    for j in range(11):
        u=x+.22*(j-5)/5;p=V((u,y,1.77))
        hit=S.ray_cast(G,p,V((0,0,-1)),distance=2.4)
        if not hit[0] or hit[1].z>.09:A.append((u,y,hit[1].z,hit[4].name if hit[4] else None))
        up=S.ray_cast(G,p,V((0,0,1)),distance=2.4)
        if up[0]:heads.append(up[1].z)
M={'suffix':'measured on standalone latest state', 'Glass hits':collide(new_wires,glass),
'Bed vs new stacked unit':collide(plant.children_recursive,bed.children_recursive),
'Route above 9cm':A,'Min headroom':min(heads)}
for c in [o for o in S.objects if o.type=='CAMERA']:
    q=c.matrix_world.to_quaternion()
    vals=[]
    for a in (-1,0,1):
      for b in (-1,0,1):
        r=S.ray_cast(G,c.location,q@V((a*.34,b*.23,-1)).normalized(),distance=100)
        vals.append((round((r[1]-c.location).length,3),r[4].name) if r[0] else (100,'sky'))
    M[c.name]=vals
Path(__file__).with_name('geometry.json').write_text(json.dumps(M,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(M,ensure_ascii=True))
