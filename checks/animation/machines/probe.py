import bpy,sys,math
from pathlib import Path
root=Path.cwd()
sys.path.insert(0,str(root/'src'/'animation'))
import atelier,machines
s=bpy.data.scenes.new('Isolated machine response')
atelier.init_scene(s);c=atelier.Studio(s,'Machines QA');machines.apply(c)
c.use('QA area')
h=c.h
for pos,t,size,power,col in [((-.24,-1.32,1.8),(-.76,.88,.85),1.83,115,'8ebcf9'),((1.69,.14,1.39),(-.44,1.11,.65),1.1,67,'9da7dc'),((-.9,.77,1.48),(-1.72,1.3,.74),.36,21,'8bd6f5')]:
 h.area('local validation light',pos,t,size,power,col)
s.camera=h.cam('Local validation angle',(-.24,-2.20,1.55),(.11,1.39,.88),24)
s.render.resolution_x=840;s.render.resolution_y=630
s.render.image_settings.color_depth='8'
if hasattr(s.eevee,'taa_render_samples'):s.eevee.taa_render_samples=12
p=root/'checks/animation/machines';p.mkdir(parents=True,exist_ok=True)
s.render.filepath=str(p/'form.png')
c.update()
n=sum(o.type=='MESH' for o in s.objects)
print('MACHINE COUNT',n,flush=True)
assert 100<n<1000
if bpy.app.background and '--render' in sys.argv:bpy.ops.render.render(write_still=True)

from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
import json
dg=bpy.context.evaluated_depsgraph_get()
def hit(p,d,lim):
 ok,P,N,I,O,X=s.ray_cast(dg,V(p),V(d),distance=lim)
 return None if not ok else [O.name,round((P-V(p)).length,5),list(P)]
ring=[hit((-.916+dx,.308,.536+dz),(0,1,0),.53) for dx,dz in ((0,0),(.145,0),(-.145,0),(0,.11),(0,-.12))]
assert all('Intake' in x[0] for x in ring),ring
lane=[]
for j in range(46):
    y=-2.18+2.76*j/45
    middle=-.27+.55*j/45
    for d in (-.22,-.11,0,.11,.22):
        for z in (.125,.35,.75,1.13,1.553):
            result=hit((middle+d,y,z),(0,1,0),.022)
            if result:lane.append(result)
assert not lane,lane[:4]
def mesh_bvh(o):
    o1=o.evaluated_get(dg);me=o1.to_mesh()
    vs=[o1.matrix_world@v.co for v in me.vertices]
    f=[tuple(p.vertices) for p in me.polygons]
    b=BVHTree.FromPolygons(vs,f)
    o1.to_mesh_clear()
    return b
c.use('TEMP collision probe')
port=h.cyl('Worst-case straight pipe probe',(1.68,1.77,.876),.075,.441,c.m['cream'],n=32)
dg.update()
portgeo=mesh_bvh(port)
q=next(o for o in s.objects if o.name.startswith('Window return | sharply side-aimed CRT'))
overlap=[o.name for o in q.children if o.type=='MESH' and portgeo.overlap(mesh_bvh(o))]
assert not overlap,overlap
(p/'measurements.json').write_text(json.dumps({'mesh_count':n,'open_aperture_rays':ring,'lane_ray_count':46*5*5,'lane_hits':lane,'right_through_pipe_crt_hits':overlap},indent=2),encoding='utf-8')
print('QA passed: modeled hole catches 5 recessed rays; 1150 interior tube tests clear; right dock radius 75 mm stays outside CRT.',flush=True)
