import bpy
from mathutils import Vector as V
from bpy_extras.object_utils import world_to_camera_view
S=bpy.context.scene
C=[o for o in bpy.data.objects if o.type=='CAMERA']
O=[o for o in bpy.data.objects['Service  /  detached cover'].children if o.type=='MESH']
O += [bpy.data.objects['Repair reel / uninterrupted rubber flex']]
if (c:=bpy.data.collections.get('49  •  Refined service | removable cover cradle')):
    O+=list(c.objects)
for cam in sorted(C,key=lambda o:o.name):
    count=0
    for o in O:
        vs=[world_to_camera_view(S,cam,o.matrix_world@V(v)) for v in o.bound_box]
        if max(v.z for v in vs)>0 and min(v.x for v in vs)<1 and max(v.x for v in vs)>0 and min(v.y for v in vs)<1 and max(v.y for v in vs)>0:
            count+=1
    print(cam.name,count)
