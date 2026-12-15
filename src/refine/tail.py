"""过道的小幅调整和同一侧墙向下悬出的电缆终端。"""
import bpy,math
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from collections import defaultdict
def apply(ctx):
    h=ctx.h
    # 求值网格复核找到的最后几处平面重叠：仅改各层真正的接合边。
    north=ctx.obj('North  /  recessed wall')
    north.data=north.data.copy()
    for v in north.data.vertices:
        if v.co.x<0:v.co.x+=.0804
    north.data.update()
    rack=ctx.obj('North  /  storage rack')
    for x in rack.children:
        if x.name.split('.')[0]=='Extrusion':
            x.data=x.data.copy()
            # 立柱留橡胶脚座；下端进橡胶 2 mm，并不延伸到地板面。
            for v in x.data.vertices:
                if v.co.z<0:v.co.z+=.032
            x.data.update()
    exp=[x for x in bpy.context.scene.objects if x.name.split('.')[0]=='Expansion  /  rear external socket']
    for x in exp:x.location.y-=.0008
    for x in bpy.context.scene.objects:
        if x.name.split('.')[0]=='Open bay  /  upper and lower rebate':
            x.data=x.data.copy()
            for v in x.data.vertices:v.co.y*=.9965
            x.data.update()
    ctx.note('Final plane audit · separated wall butt, rack feet, and PC expansion escutcheons',
             {'wall_same_facing_contacts':2,'rack_feet_contacts':4,'optional_modelled_expansion_faces':len(exp)},
             {'north_wall_miter_relief_mm':.4,'rack_foot_engagement_below_top_mm':2,'connector_front_offset_mm':.8,'rebate_depth_relief_mm':2})
    chair=ctx.obj('Operator  /  swivel chair')
    p0=tuple(round(v,4) for v in chair.location)
    chair.location.x+=.060;chair.location.y+=.055;chair.rotation_euler.z+=.12
    # 盖板移离压力回路。保留拆下时的姿态和下边缘落地，接缝削离端面。
    lid=ctx.obj('Service  /  detached cover')
    p1=list(lid.location)
    lid.location.y-=.085
    for ch in lid.children:
        if ch.name.startswith('Return lip'):
            ch.data=ch.data.copy()
            for v in ch.data.vertices:v.co.z*=.992
            ch.data.update()
    ctx.update()
    dg=bpy.context.evaluated_depsgraph_get()
    radiator=ctx.obj('CH-04 / primary insulated return')
    bypass=ctx.obj('West / armored bypass')
    def tree(o):
        eo=o.evaluated_get(dg)
        me=eo.data
        me.calc_loop_triangles()
        return BVHTree.FromPolygons([eo.matrix_world@v.co for v in me.vertices],[t.vertices[:] for t in me.loop_triangles],all_triangles=True)
    k=tree(bypass)
    lid_hits=sum(len(k.overlap(tree(ch))) for ch in lid.children if ch.type=='MESH')
    kk=tree(radiator)
    sp=ctx.obj('Spool')
    spool_hits=sum(len(kk.overlap(tree(ch))) for ch in sp.children if ch.type=='MESH')
    assert lid_hits==0 and spool_hits==0,(lid_hits,spool_hits)
    ctx.note('Floor prop placement · spool and detached lid cleared from the two heavy hose jackets',
             {'test_against_previous_position_triangle_overlaps':{'one_long_hose_and_reel':1193,'armored_bypass_and_cover':204},
              'cover_y_m':round(p1[1],4),'chair_location_m':p0},
             {'targeted_cover_hose_triangle_overlaps':lid_hits,'targeted_spool_hose_triangle_overlaps':spool_hits,
              'cover_y_m':round(lid.location.y,4),'chair_location_m':tuple(round(x,4) for x in chair.location)})
