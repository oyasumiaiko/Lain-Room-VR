from pathlib import Path
import sys,hashlib,bpy,array
from mathutils import Vector
sys.path.insert(0,str(Path(__file__).parent))
from build_painted import ROOT,SOURCE,OUT,orig
def digest(m):
 h=hashlib.sha256()
 for seq,prop,n,fmt in [(m.vertices,'co',len(m.vertices)*3,'f'),(m.edges,'vertices',len(m.edges)*2,'i'),(m.loops,'vertex_index',len(m.loops),'i'),(m.polygons,'loop_total',len(m.polygons),'i'),(m.polygons,'material_index',len(m.polygons),'i')]:
  a=array.array(fmt,[0])*n;seq.foreach_get(prop,a);h.update(a.tobytes())
 return h.hexdigest()
def collect():
 s=bpy.context.scene
 data={m.name:digest(m) for m in bpy.data.meshes if m.users}
 objects={o.name:(o.data.name,tuple(tuple(row) for row in o.matrix_world)) for o in s.objects if o.type=='MESH'}
 c=s.camera
 camera=(c.name,tuple(tuple(row) for row in c.matrix_world),c.data.lens,c.data.shift_x,c.data.shift_y,c.data.sensor_width)
 return data,objects,camera
assert Path(bpy.data.filepath).resolve()==SOURCE.resolve()
m,o,c=collect()
assert bpy.ops.wm.open_mainfile(filepath=str(OUT),load_ui=True,use_scripts=False)=={'FINISHED'}
dm,do,dc=collect()
assert c==dc and all(dm.get(q)==v for q,v in m.items()) and all(do.get(q)==v for q,v in o.items())
assert not bpy.data.libraries
assert all(i.packed_file for i in bpy.data.images if i.users and i.source=='FILE')
s=bpy.context.scene
deps=bpy.context.evaluated_depsgraph_get(); height=[]
for a in range(61):
 y=-2.164+a/60*2.706
 for j in range(9):
  x=-.28+.48*min(a/58,1)+(.044*(j-4))
  ray=s.ray_cast(deps,Vector((x,y,1.78)),Vector((0,0,1)),distance=1)
  if ray[0]:height.append(ray[1].z)
assert height and min(height)>2.05
assert any(a.spaces.active.region_3d.view_perspective=='PERSP' for a in bpy.data.screens['Layout'].areas if a.type=='VIEW_3D')
assert orig()
print('PAINTED REOPEN VERIFIED',len(m),len(o),len(dm)-len(m),len(do)-len(o),'mapped camera',c[:1],'headroom',round(min(height),3),'packed',sum(bool(i.packed_file) for i in bpy.data.images if i.users),flush=True)
