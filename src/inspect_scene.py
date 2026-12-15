"""Read-only checks of the reopened project and its intended first-person path."""
from pathlib import Path
from collections import Counter,defaultdict
from mathutils import Vector as V
import bpy,sys,os,json,math,time
B=Path(bpy.data.filepath);root=Path(__file__).resolve().parents[1]
assert B.name=='Layer 09 - Lain.blend'
s=bpy.context.scene;dg=bpy.context.evaluated_depsgraph_get();dg.update()
stats={'file':B.name,'bytes':B.stat().st_size,'version':bpy.app.version_string,'engine':s.render.engine,'scale_m':s.unit_settings.scale_length,'authoring_meshes':len(bpy.data.meshes)}
objs=[o for o in s.objects if o.type=='MESH']
stats['mesh_objects']=len(objs);stats['lights']=len([o for o in s.objects if o.type=='LIGHT']);stats['materials']=len([m for m in bpy.data.materials if m.users and not m.is_grease_pencil])
stats['image_maps']={i.name:i.packed_file.size if i.packed_file else 0 for i in bpy.data.images if i.source=='FILE' and i.users}
stats['missing']=[i.name for i in bpy.data.images if i.source=='FILE' and i.users and (not i.packed_file or i.size[0]<1 or i.size[1]<1)]
stats['foreign_libraries']=[b.name for b in bpy.data.libraries]
stats['no_material']=[o.name for o in objs if not o.data.materials][:20]
stats['no_faces']=[o.name for o in objs if not o.data.polygons][:20]
stats['triangle_count_modifiers_applied']=sum(sum(len(p.vertices)-2 for p in o.evaluated_get(dg).data.polygons) for o in objs)
stats['by_collection']={c.name:sum(1 for o in c.objects if o.type=='MESH') for c in bpy.data.collections}
stats['first_person']={}
for cam in sorted([o for o in s.objects if o.type=='CAMERA'],key=lambda v:v.name):
    p=cam.matrix_world.translation;q=cam.matrix_world.to_quaternion();hit=[]
    for i in (-1,0,1):
        for j in (-1,0,1):
            ray=q@V((i*.41,j*.25,-1.)).normalized()
            yes,point,norm,index,obj,world=s.ray_cast(dg,p,ray,distance=120.)
            hit.append((round((point-p).length,4),obj.name) if yes else (120.,'sky'))
    stats['first_person'][cam.name]={'eye_height_m':round(p.z,3),'near_clip_m':round(cam.data.clip_start,3),'closest_of_9_rays':min(hit),'centre_ray':hit[4]}
    assert min(hit)[0]>cam.data.clip_start+.03,(cam.name,min(hit))
# A gently curving strip from the threshold past the open book and toward the chair.
# This checks scene geometry; it is not a physics collider or a walk-cycle simulation.
hits=[];hazards=[];headroom=[];min_h=10;max_h=-10;maxobj=''
for i in range(51):
    t=i/50;y=-2.181+2.414*t
    x=-.33+.765*min(1.,t/.66)
    for j in range(11):
        u=x+.22*(j-5)/5
        origin=V((u,y,1.77));yes,p,normal,idx,o,mat=s.ray_cast(dg,origin,V((0,0,-1)),distance=2.35)
        if not yes:hazards.append((u,y,'uncovered floor'));continue
        z=p.z;min_h=min(min_h,z)
        if z>max_h:max_h=z;maxobj=o.name
        if z>.09:hazards.append((round(u,3),round(y,3),round(z,3),o.name))
        hits.append((u,y,z))
        yes,p,normal,idx,o,mat=s.ray_cast(dg,origin,V((0,0,1)),distance=2)
        if yes:headroom.append(p.z)
stats['aisle']={'sample_points':len(hits),'span_across_path_m':.44,'floor_min_m':round(min_h,4),'highest_feature_m':round(max_h,4),'feature':maxobj,'overhead_m':round(min(headroom),3),'obstacles_over_90mm':hazards[:18]}
stats['viewport']=[]
for area in bpy.data.screens.get('Layout',bpy.data.screens[0]).areas:
    if area.type=='VIEW_3D':
        sp=area.spaces.active;r=sp.region_3d
        stats['viewport'].append({'perspective':r.view_perspective,'overlays':sp.overlay.show_overlays,'type':sp.shading.type,'color':sp.shading.color_type,'eye_position_m':[round(v,3) for v in r.view_location+r.view_rotation@V((0.,0.,r.view_distance))],'scene_camera':s.camera.name,'lens':sp.lens})
stats['duplicate_names']=len(s.objects)-len(set(o.name for o in s.objects))
stats['scene_surface_maps']=sum(1 for mat in bpy.data.materials if mat.node_tree and any(n.type=='NORMAL_MAP' for n in mat.node_tree.nodes))
(root/'checks/verification.json').write_text(json.dumps(stats,indent=2,ensure_ascii=False),encoding='utf-8')
print(json.dumps({k:v for k,v in stats.items() if k not in ['image_maps','by_collection']},indent=2,ensure_ascii=False))
assert not stats['missing'] and not stats['foreign_libraries'] and not stats['no_material'] and not stats['no_faces']
assert len(stats['first_person'])==8 and len(stats['image_maps'])>=41 and s.unit_settings.scale_length==1.
assert not hazards and min(headroom)>1.9 and len(hits)==561,stats['aisle']
print('REOPEN + PBR + VIEWPOINTS + AISLE VERIFIED')
