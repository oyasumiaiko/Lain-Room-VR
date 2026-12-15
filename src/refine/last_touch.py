"""复核后的最后两点：拆机盖用独立的支架落座，软线卷保留匝间间隙。"""
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
import bpy
def apply(ctx):
    h=ctx.h
    ctx.use('49  •  Refined service | removable cover cradle')
    lid=ctx.obj('Service  /  detached cover')
    assert 'Service cradle / frame shoe' not in bpy.data.objects
    before=(tuple(lid.location),tuple(lid.rotation_euler))
    lid.location=(-1.08,-.742,.2285181216+.0087)
    lid.rotation_euler=(0,.25,1.37)
    ctx.update()
    A=lid.matrix_world.copy()
    steel=ctx.material('Steel  /  polished edge')
    slate=ctx.material('Gunmetal  /  rack')
    rubber=ctx.material('Rubber  /  feet')
    pad=ctx.material('Nylon  /  cable tie')
    side=V((A[0][0],A[1][0],0)).normalized()
    for y in (-.128,.128):
        foot=A@V((0,y,-.229))
        pos=V((foot.x,foot.y,0))
        end=pos+side*.092
        pos.z=.005;end.z=.007
        h.box('Service cradle / frame shoe',pos,(.065,.034,.010),rubber,.003,rot=1.37)
        h.box('Service cradle / rear foot',end,(.049,.032,.014),rubber,.003,rot=1.37)
        railmid=.5*(pos+end)+V((0,0,.009))
        h.box('Service cradle / folded base',railmid,(.138,.021,.0083),slate,.0015,rot=1.37)
        h.box('Service cradle / nylon seat',foot+V((0,0,-.0025)),(.027,.029,.0065),pad,.0012,rot=1.37)
        p=A@V((.007,y,.094))
        h.rod('Service cradle / lean stay',pos+side*.084+V((0,0,.011)),p,.007,slate,16,.001)
        h.rod('Service cradle / welded triangular brace',pos+side*.011+V((0,0,.016)),p*.39+pos*.61+side*.037,.0052,steel,12,.0008)
        h.box('Service cradle / rubber-back rest',p,(.016,.030,.033),rubber,.0029,lid.rotation_euler)
        h.screw((end.x,end.y,end.z+.010),.0037,'Z',steel,True)
    # 轮卷是一根连续网格；按其真实圆截面径向收细，不重排端部。
    reel=ctx.obj('Repair reel / uninterrupted rubber flex')
    reel.data=reel.data.copy()
    vs=reel.data.vertices;n=14
    assert len(vs)%n==0
    for k in range(0,len(vs),n):
        verts=[vs[k+j] for j in range(n)]
        mid=sum((v.co for v in verts),V((0,0,0)))/n
        for v in verts:v.co=mid+(v.co-mid)*(.00413/.00455)
    reel.data.update()
    ctx.update()
    dg=bpy.context.evaluated_depsgraph_get()
    def tree(o):
        e=o.evaluated_get(dg);m=e.data;m.calc_loop_triangles()
        return BVHTree.FromPolygons([e.matrix_world@v.co for v in m.vertices],[t.vertices[:] for t in m.loop_triangles],all_triangles=True)
    l=[(o,tree(o)) for o in lid.children if o.type=='MESH']
    case=ctx.obj('PC  /  open chassis')
    w=[x for x in case.children_recursive if x.type=='MESH']
    w.extend([ctx.obj('West / armored bypass'),ctx.obj('CH-04 / primary insulated return')])
    seats=[o for o in ctx.obj('West  /  free-standing units').children_recursive if o.type=='MESH']
    w.extend(seats)
    def bb(o):
        q=[o.matrix_world@V(v) for v in o.bound_box]
        return [(min(p[k] for p in q),max(p[k] for p in q)) for k in range(3)]
    hits=[]
    for o,lo in l:
        a=bb(o)
        for other in w:
            b=bb(other)
            if any(a_hi<b_lo or b_hi<a_lo for (a_lo,a_hi),(b_lo,b_hi) in zip(a,b)):continue
            k=lo.overlap(tree(other))
            if k:hits.append((o.name,other.name,len(k)))
    assert not hits,hits
    ctx.note('Late prop inspection · isolated stand and deliberate helical spacing',
        {'cover_open_case_overlap_triangle_pairs':211,'old_pose':[list(x) for x in before],
         'reel_nominal_turn_gap_mm':round((.0945/10.9-2*.00455)*1000,3)},
        {'cover_vs_case_cables_fans_overlap_triangle_pairs':len(hits),'floor_supported_cradle':True,
         'reel_nominal_turn_gap_mm':round((.0945/10.9-2*.00413)*1000,3)})
