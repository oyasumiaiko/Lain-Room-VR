import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector as V
S=bpy.context.scene
dg=bpy.context.evaluated_depsgraph_get()
def bvh(o):
    e=o.evaluated_get(dg)
    me=e.to_mesh()
    b=BVHTree.FromPolygons([e.matrix_world@v.co for v in me.vertices],[p.vertices for p in me.polygons])
    e.to_mesh_clear()
    return b
sets=[
 ('Convex phosphor glass','Bezel  /  cast frame','Inner anti-static seal'),
 ('Keyboard  /  coiled tail','Worktop','Turntable  /  plinth','Front molding','Patch block'),
 ('Phone lead','Worktop','Mouse pad'),
 ('Mouse cable','Worktop','Mouse pad','Front molding','Patch block'),
 ('CRT lead','Worktop','CRT  /  cable pass'),
 ('CRT lead.001','Worktop','CRT  /  cable pass.001'),
 ('Cable  /  return','Patch block','Jack well.002'),
 ('Cable  /  return.001','Patch block','Jack well.003'),
 ('Earcup','Worktop'),
 ('Earcup.001','Worktop'),
 ('Separation line','Bezel  /  cast frame','Rear casing')]
for x,*y in sets:
    a=bvh(S.objects[x])
    for j in y:
        b=bvh(S.objects[j])
        print('TOUCH',x,j,len(a.overlap(b)))
