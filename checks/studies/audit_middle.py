"""Read-only regressions on the isolated Layer 09 prototype geometry."""
import bpy,json
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
s=bpy.data.scenes['02  /  Layer 09 · Backlit window']
bpy.context.window.scene=s
dg=bpy.context.evaluated_depsgraph_get()
watch={'L09 · window-right pressure loop','L09 · black intake loop','L09 · foreground arterial cable','Backsteel cabinet','Deep steel chassis','Deep steel chassis.001','Deep steel chassis.002','Deep steel chassis.003','Auxiliary rack / steel service gland'}
ours={o for c in s.collection.children if c.name.startswith('02  •  ') for o in c.objects}
mesh=[o for o in s.objects if o.type=='MESH' and o not in ours]+[o for o in ours if o.name in watch or o.name.startswith(('L09 · observer-side','Floor breakout','Fan-out / entry-bay','Flattened stamped distributor'))]
box={o:tuple(o.matrix_world@V(v) for v in o.bound_box) for o in mesh}
abb={o:tuple((min(v[j] for v in box[o]),max(v[j] for v in box[o])) for j in range(3)) for o in box}
def hit(a,b):return all(p<=t and q>=r for (p,q),(r,t) in zip(abb[a],abb[b]))
cache={}
def tree(o):
    if o not in cache:
        eo=o.evaluated_get(dg);m=eo.data;m.calc_loop_triangles();cache[o]=BVHTree.FromPolygons([eo.matrix_world@v.co for v in m.vertices],[t.vertices[:] for t in m.loop_triangles],all_triangles=True)
    return cache[o]
q={}
for a in mesh:
    if a not in ours: continue
    h=[]
    for b in mesh:
        if b in ours or not hit(a,b):continue
        inter=tree(a).overlap(tree(b))
        if inter:h.append((len(inter),b.name))
    q[a.name]=sorted(h,reverse=True)[:15]
for cam in [o for o in s.objects if o.type=='CAMERA']:
    v=cam.matrix_world.translation;u=cam.matrix_world.to_quaternion()
    a=[]
    for i in (-1,0,1):
        for j in (-1,0,1):
            yes,p,n,ix,o,_=s.ray_cast(dg,v,u@V((i*.28,j*.18,-1)).normalized(),distance=40)
            a.append(((p-v).length,o.name) if yes else (40.0,'none'))
    q[cam.name]=min(a)
print(json.dumps(q,ensure_ascii=False,indent=2),flush=True)

maxhit=[];n=0
for i in range(31):
    t=i/30
    y=-2.181+2.77*t
    x=-.33+.765*min(1,t/.617)
    for j in range(9):
        u=x+.22*(j-4)/4
        yes,p,nn,ix,o,_=s.ray_cast(dg,V((u,y,1.78)),V((0,0,-1)),distance=2.1)
        if yes:
            n+=1;maxhit.append((p.z,o.name))
print('AISLE',n,'points, max height/object:',max(maxhit),'above 90 mm',sum(k[0]>.09 for k in maxhit),flush=True)
