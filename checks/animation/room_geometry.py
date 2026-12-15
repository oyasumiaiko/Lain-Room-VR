"""Standalone architecture QA, no writes to original Blend files."""
from pathlib import Path
import sys,bpy,json
from mathutils import Vector as V
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/'src'/'animation'))
from atelier import Studio,init_scene
import room
assert bpy.app.background
s=bpy.data.scenes.new('Animation architecture QA');init_scene(s);c=Studio(s,'architectural QA')
room.apply(c);c.update()
dg=bpy.context.evaluated_depsgraph_get()
cnt=0; violations=[]; hv=[]; lows=[]
for i in range(61):
    t=i/60;x=-.27+.55*t;y=-2.15+2.75*t
    for k in range(9):
        p=V((x+(k-4)*.055,y,1.55))
        down=s.ray_cast(dg,p,V((0,0,-1)),distance=2.2)
        up=s.ray_cast(dg,p,V((0,0,1)),distance=1.01)
        cnt+=1
        if not down[0] or down[1].z>.06:violations.append((list(p),down[4].name if down[0] else 'missing flooring'))
        if down[0]:lows.append(down[1].z)
        if up[0]:hv.append(up[1].z)
# Rays through actual empty sash; two heights and both sliding panels.
window_rays=[]
for y in (-.70,-.46,-.31,.31,.58,.97):
    for z in (1.54,1.87):
        ray=s.ray_cast(dg,V((1.66,y,z)),V((1,0,0)),distance=2.0)
        if ray[0]:window_rays.append((y,z,ray[4].name))
report={'walk_samples':cnt,'lowest_headroom_m':min(hv),'floor_bounds_m':(min(lows),max(lows)),'path_obstructions':violations,'window_ray_occlusions':window_rays,
'meshes':sum(o.type=='MESH' for o in s.objects)}
print('ROOM AUDIT',json.dumps(report))
assert not violations and not window_rays and min(hv)>2.4
(ROOT/'checks'/'animation'/'room_geometry.json').write_text(json.dumps(report,indent=2),encoding='utf8')
