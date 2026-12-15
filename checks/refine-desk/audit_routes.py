import bpy,re
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from itertools import combinations
from pathlib import Path
S=bpy.context.scene
dg=bpy.context.evaluated_depsgraph_get()
def bvh(o):
    e=o.evaluated_get(dg);me=e.to_mesh()
    b=BVHTree.FromPolygons([e.matrix_world@v.co for v in me.vertices],[p.vertices for p in me.polygons])
    e.to_mesh_clear()
    return b
def rec(r):
    return [r]+[d for c in r.children for d in rec(c)]
objects=list(S.objects)
fb=[
    'Worktop','Cable tray  /  bottom','Cable tray  /  rail','Modesty panel','Drawer pedestal','Mouse pad','Octagonal coolant collar',
    'Turntable  /  plinth','Turntable  /  plinth.001','Turntable  /  plinth.002','CRT  /  rear neck cap','Patch block','Keyboard  /  lower tub',
    'NAVI  /  19-inch main','Sub monitor  /  terminal','Security CRT  /  waiting',
    'Main  /  tachibana','Network & tone generator','Three-button mouse','Headphones  /  over-ear',
    'Desktop  /  SCSI unit 00','Desktop  /  SCSI unit 01','Desktop  /  SCSI unit 02','Backup drive'
]
objects=list({c for n in fb if n in S.objects for c in rec(S.objects[n]) if c.type=='MESH'})
moving=[o for o in S.objects if o.type=='MESH' and (o.name.startswith(('CRT / dressed','Mouse / routed','Keyboard / routed','Junction / grommet','Patch / paired','Headphone / routed')))]
maps={o:bvh(o) for o in set(objects+moving)}
for c in moving:
    print(c.name)
    for o in objects+moving:
        if c==o:continue
        t=maps[c].overlap(maps[o])
        if t: print(' ',o.name,len(t))
