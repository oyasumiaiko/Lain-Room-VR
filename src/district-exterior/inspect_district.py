"""Surfaces-only and collision-envelope tests. Does not edit or resave the verified file."""
import bpy,sys,json,math,collections
from mathutils import Vector
from pathlib import Path
OUT=Path(__file__).resolve().parents[2]/'checks/district-exterior'
s=bpy.context.scene;d=bpy.context.evaluated_depsgraph_get();d.update()
assert 'DISTRICT_EXTERIOR' in s.collection.children
assert all(obj.name in bpy.data.collections['DISTRICT_EXTERIOR'].all_objects for obj in s.objects)
assert all(t.packed_file for t in bpy.data.images if t.source=='FILE')
assert not len(bpy.data.libraries)
z0=-3.11
tracks={
'Gate':[(2.228,-7.15),(4.65,-7.15),(4.65,3.6),(12.10,3.6),(14.15,4.40),(31.25,4.40),(31.25,-12.96),(12.10,-12.96),(12.10,-12.08),(4.65,-12.08),(4.65,-7.15)],
'West sidewalk':[(4.65,-50),(4.65,51),(4.65,54.35)],
'East sidewalk':[(12.1,-50),(12.1,54.36)],
'Wet centerline':[(8.4,-52.5),(8.4,57.6)],
'Park':[(31.25,4.4),(31.25,16.27),(24.78,16.27),(24.78,25.39),(24.78,11.45)],
'West alley':[(-16.25,-49),(-16.25,48.28)],
'East alley':[(31.25,-49),(31.25,48.28)],
'Cross street A':[(-30.246,7.80),(44.92,7.80)],
'Cross street B':[(-30.235,-16.25),(44.94,-16.25)],
'North cut':[(-30.16,30.6),(44.8,30.6)],
'South cut':[(-30.12,-36.0),(44.81,-36.0)],
'Behind':[(-14.9,4.411),(4.65,4.411)],
'Counter':[(-14.92,-12.96),(4.65,-12.96)]
}
out={};flag=[];cnt=0
def hit(p,n,dist):
    h,v,n,idx,o,m=s.ray_cast(d,p,n,distance=dist)
    return (v,o.name) if h else (None,'')
for name,coords in tracks.items():
    points=[];fail=[];clearance=200;prev=None;length=0
    for A,B in zip(coords,coords[1:]):
        a=Vector(A);b=Vector(B);v=b-a;L=v.length
        t=v.normalized();u=Vector((-t.y,t.x))
        n=math.ceil(L/.074);length+=L
        for j in range(n+1):
            p=a+v*(j/n)
            if j==0 and prev is not None:continue
            pz,o=hit((p.x,p.y,z0+.227),(0,0,-1),.339)
            if pz is None:fail.append(('Floor',round(p.x,3),round(p.y,3),o));continue
            z=pz.z
            if prev is not None and abs(prev-z)>.031:fail.append(('Step',round(p.x,3),round(p.y,3),o,round(z-prev,4)))
            prev=z
            for dx in (-.206,0,.206):
                q=p+u*dx
                head,label=hit((q.x,q.y,z+.104),(0,0,1),6.50)
                if head is not None:
                    clearance=min(clearance,head.z-z)
                    if head.z-z<1.86:fail.append(('Body',round(q.x,3),round(q.y,3),label,round(head.z-z,3)))
            points.append([p.x,p.y,z])
    cnt+=len(points);print(name,len(points),'samples',len(fail),'fails',fail[:2],flush=True)
    out[name]={'length_m':round(length,3),'counts':len(points),'fail':len(fail),'min_headroom_m':None if clearance==200 else round(clearance,3),'hits':fail[:50]}
    if fail:flag.append(name)
# Silhouette / empty horizon inside the navigable ward.
targets=[(4.65,-7.15),(4.65,3.6),(12.1,-12.1),(31.25,4.4),(24.78,16.27),(-16.25,7.8),(8.4,30.6),(8.4,-36)]
holes=[]
for x,y in targets:
    for i in range(128):
        a=math.tau*i/128
        pt,label=hit((x,y,z0+1.6),(math.cos(a),math.sin(a),0),175)
        if pt is None:holes.append((x,y,i))
stats={'path_reports':out,'flagged_paths':flag,'checkpoints':cnt,'horizon_rays':len(targets)*128,'no_horizon_hit':len(holes),'horizon_holes':holes[:5],'packed':True,'objects':len(s.objects),'expanded_base_faces':sum(len(o.data.polygons) for o in s.objects if o.type=='MESH'),'collections':len(bpy.data.collections)}
(OUT/'walk-audit.json').write_text(json.dumps(stats,ensure_ascii=False,indent=2),encoding='utf8')
print('Walk complete',stats['horizon_rays'],'horizon rays;',len(holes),'open directions;',flag)
