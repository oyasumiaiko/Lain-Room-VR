import bpy
from mathutils import Vector as V
s=next(s for s in bpy.data.scenes if s.name.startswith("01B"))
bpy.context.window.scene=s
d=bpy.context.evaluated_depsgraph_get()
hit=[]
for i in range(47):
    t=i/46;y=-2.12+t*2.96
    x=-.32+.745*min(t/.58,1.)
    for j in range(9):
        u=x+(j/8-.5)*.44
        r=s.ray_cast(d,V((u,y,1.67)),V((0,0,-1)),distance=1.88)
        if not r[0] or r[1].z>.09: hit.append((u,y,r[1].z,r[4].name if r[0] else None))
print('Route 423 rays:',len(hit),'conflicts',hit[:10],flush=True)
assert not hit
for c in [o for o in s.objects if o.type=='CAMERA']:
    f=s.ray_cast(d,c.location,c.rotation_quaternion@V((0,0,-1)),distance=100)
    print(c.name, 'center ray', f[4].name if f[0] else 'beyond', (f[1]-c.location).length if f[0] else None)
    assert not f[0] or (f[1]-c.location).length > .1
