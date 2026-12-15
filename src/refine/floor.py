"""各线缆保留物理端点，局部跨越有半径计算和独立 BVH 对照。"""
from collections import defaultdict
from math import sin,cos,sqrt,pi,tau,ceil,floor
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
import bpy

COLL='23  •  Floor | heavy and signal leads'
def limits(v):
    return tuple((min(p[k] for p in v),max(p[k] for p in v)) for k in range(3))

def audit():
    """和原版同样取主要地面区域；不把壳内埋入的端接算作穿模。"""
    bpy.context.view_layer.update()
    pool=[];count=0; examples=[]
    roi=((-1.24,1.44),(-1.71,1.50),(.001,.095))
    for o in bpy.data.collections[COLL].objects:
        if o.type!='MESH' or len(o.data.vertices)<60:continue
        vs=[o.matrix_world@v.co for v in o.data.vertices]
        lim=limits(vs)
        if any(hi<a or lo>b for (lo,hi),(a,b) in zip(lim,roi)):continue
        o.data.calc_loop_triangles()
        tris=[tuple(t.vertices) for t in o.data.loop_triangles
              if all(min(vs[i][k] for i in t.vertices)<b and max(vs[i][k] for i in t.vertices)>a
                     for k,(a,b) in enumerate(roi))]
        if tris:pool.append((o.name,vs,tris,BVHTree.FromPolygons(vs,tris,all_triangles=True,epsilon=0)))
    for j,(name,_,_,tree) in enumerate(pool):
        for name0,_,_,tree0 in pool[:j]:
            hits=tree.overlap(tree0)
            if hits:count+=len(hits); examples.append((len(hits),name0,name))
    return {'signal_and_heavy_meshes':len(pool),'overlapping_pairs':len(examples),
            'triangle_overlap_hits':count,'worst':sorted(examples,reverse=True)[:8]}

def apply(ctx):
    h=ctx.h
    patch=ctx.use('47  •  Refined wiring | grommets and supported terminations')
    steel=ctx.material('Steel  /  polished edge'); slate=ctx.material('Gunmetal  /  rack')
    dark=ctx.material('Recesses'); brass=ctx.material('Brass ferrules')
    rub=ctx.material('Rubber  /  feet'); pvc=ctx.material('Cable  /  black PVC')
    gray=ctx.material('Cable  /  charcoal'); raw=ctx.material('Cable  /  unbleached')
    teal=ctx.material('Vinyl  /  dark teal'); dusty=ctx.material('Ochre heat-shrink')
    red=ctx.material('Vulcanized rubber  /  cinnabar')
    before=audit()
    old=list(bpy.data.collections[COLL].objects)
    for o in old:bpy.data.objects.remove(o,do_unlink=True)
    ctx.update()
    specs=[]
    def add(name,stations,r,m):
        ns=[V(p) for p in stations]
        assert min((b-a).length for a,b in zip(ns,ns[1:]))>.001,name
        specs.append((name,ns,r,m))

    # 套管外缘留独立黑色压圈，末端伸进不可见的套管 2.5–6mm。
    def plug(origin,d,r,m=slate,hexnut=True):
        o=V(origin); d=V(d).normalized(); spare=o+d*.043
        h.rod('Harness / seated flange',o-d*.005,o+d*.009,r*1.84,m,24,.001)
        h.rod('Harness / keyed body',o+d*.008,o+d*.023,r*1.56,brass if hexnut else steel,8 if hexnut else 20,.0008)
        h.rod('Harness / molded tail',o+d*.020,spare,r*1.21,gray,14,.0018)
        for k in range(3):
            h.rod('Strain relief / flex rib',o+d*(.026+k*.0045),o+d*(.0279+k*.0045),r*1.27,rub,14,.0003)
        return spare-d*.004,d
    host=ctx.obj('H-02  /  monitor base'); pump=ctx.obj('CH-04  /  water return')
    svc=ctx.obj('H-02  /  service bus')
    desk=ctx.obj('Writing desk  /  stained oak')
    scsi=ctx.obj('Window  /  stacked SCSI peripherals')
    aft=(host.matrix_world.to_3x3()@V((0,1,0))).normalized()
    front=(svc.matrix_world.to_3x3()@V((0,-1,0))).normalized()
    rgt=pump.matrix_world.to_3x3()@V((1,0,0))
    def wp(ob,p):return ob.matrix_world@V(p)
    a=plug(wp(pump,(.191,-.075,.205)),rgt,.025)
    b=(wp(svc,(.145,-.103,.204)),front)
    add('CH-04 / primary insulated return',[a[0],a[0]+a[1]*.074,(-1.271,-1.552,.062),
        (-1.062,-1.602,.027),(-.889,-1.586,.0265),(-.657,-1.477,.0265),(-.591,-1.348,.0265),
        (-.595,-.952,.0265),(-.639,-.587,.0265),(-.652,-.273,.0265),
        (-.575,-.037,.0265),(-.532,.182,.027),
        (-.533,.366,.043),(-.554,.464,.107),b[0]+b[1]*.065+V((0,0,-.038)),b[0]+b[1]*.025,b[0]],.0255,pvc)
    a,b=V((-1.271,.589,.134)),V((-1.271,-.641,.134))
    add('West / armored bypass',[a,(-1.198,.589,.134),(-1.060,.48,.061),(-.993,.372,.020),
        (-1.052,.134,.019),(-1.096,-.091,.019),(-1.045,-.346,.019),(-1.027,-.496,.032),
        (-1.042,-.575,.095),(-1.091,-.626,.131),(-1.165,-.641,.135),(-1.222,-.641,.134),b],.0184,gray)
    a=V((-1.270,-.327,.134))
    b=plug(wp(host,(.197,-.022,.107)),front,.0106)
    add('West / cloth covered telemetry',[a,(-1.217,-.327,.134),(-1.152,-.31,.074),(-1.122,-.268,.014),
        (-1.009,-.194,.0124),(-.843,-.082,.0124),(-.749,.078,.0124),
        (-.750,.299,.013),(-.711,.465,.019),(-.687,.521,.035),b[0]+b[1]*.046+V((0,0,-.042)),b[0]+b[1]*.013+V((0,0,-.006)),b[0]],.0117,raw)

    barleft=V((.043,1.983,.470))
    h.box('Under desk / auxiliary patch body',(.043,1.983,.480),(.379,.055,.043),slate,.0038)
    h.box('Under desk / bus face',(.043,1.950,.480),(.353,.010,.038),steel,.0011)
    for x in (-.117,.198):h.screw((x,1.945,.491),.0034,'Y',steel)
    a=plug(wp(host,(.193,.659,.114)),aft,.016)
    b=plug((-.080,1.944,.476),(0,-1,0),.016)
    add('H-02 / console trunk',[a[0],a[0]+a[1]*.061,(-.546,1.486,.048),
        (-.498,1.451,.018),(-.454,1.322,.017),(-.378,1.303,.017),
        (-.365,1.391,.018),(-.253,1.408,.018),(-.213,1.497,.018),(-.168,1.670,.020),
        (-.103,1.746,.081),(-.081,1.784,.211),b[0]+b[1]*.045+V((0,0,-.034)),b[0]],.0158,pvc)
    # 前层弱电同色但不同磨光等着下一次检修；旧散圈保留在最西侧。
    # 两端阵列依原端接中心坐标生成，避免“差不多”落到面板或邻近插孔。
    live=(0,2,4,6,8,10,13)
    for i in live:
        r=.0044+.00085*(.5+.5*sin(i*2.114))
        a=V((-1.2705,-.242+.044*i,.134))
        b=wp(svc,(-.252+.01733*(13-i),-.0748,.096))
        lane=-.915-i*.0188
        y0=a.y
        z0=r+.00043
        # 由外到内在两个面板上交替编号，转弯处不绞成绳结。
        add(f'Signal / west bus coax {i+1:02d}',
            [a,a+V((.018,0,0)),(max(-1.233,lane-.10),y0,.097),
             (lane-.044,y0+.006,z0+.025),(lane-.009,y0+.032,z0),
             (lane,y0+.079,z0),(lane+.006,.383+.004*i,z0),
             (b.x+.022,b.y-.140,z0+.013),
             b+front*.047+V((0,0,-.021)),b+front*.017,b],r,[pvc,gray,pvc,gray,raw,pvc,teal][i%7])
    # 四个可拆外设接头及同一道底部走线盖之后的松弛量；电缆不靠椅脚承重。
    out=scsi.matrix_world.to_3x3()@V((0,1,0))
    h.box('SCSI / rear adapter gasket',wp(scsi,(.025,.236,.062)),(.197,.014,.055),slate,.0025,rot=scsi.rotation_euler.z)
    for j in range(4):
        r=.0051+.00045*j
        left=plug((.008+j*.036,2.010,.477),(0,1,0),r,gray,False)
        right=plug(wp(scsi,(-.035+j*.041,.242,.061)),out,r,gray,False)
        x=left[0].x
        y=2.272+.021*j
        z=r+.0011
        add(f'SCSI / seated peripheral lead {j+1:02d}',
            [left[0],(x,2.072,.405),(x+.009,2.074,.209),(x+.013,2.101,.167),(x+.011,2.199,.153),
             (x+.009,y,z+.098),(x+.16,y,z),(.781,y,z),(1.233,y,z),
             (1.440+.029*j,2.206+.016*j,z),(1.697+.026*j,1.952+.017*j,z),
             (1.665+.025*j,1.837+.015*j,z+.007),right[0]+out*.036+V((0,0,-.012)),right[0]],r,[gray,pvc,teal,raw][j])
    # Number sleeve at the H-02 patches. No components inside the actual optical opening.
    for j in range(14):
        a=wp(svc,(-.252+.01733*j,-.081,.096))
        tone=raw if j%4 else dusty
        if (13-j) in live:
            h.rod('Coax / trace sleeve',a+front*.009,a+front*.022,.0060,tone,12,.0004)
        else:
            h.rod('Coax / plugged service dust cover',a-front*.006,a+front*.007,.0072,gray,16,.001)
    for j in [i for i in range(14) if i not in live]:
        a=V((-1.271,-.242+.044*j,.134))
        h.rod('BNC / silicone parking cap',a-V((.011,0,0)),a+V((.008,0,0)),.01025,gray,16,.0014)

    ctx.use(COLL)
    cell=.024;grid=defaultdict(list)
    RMAX=max(it[2] for it in specs); gap=.00130
    peaks=[]; highest=0
    def neighbors(q,r):
        lo_x,hi_x=floor((q.x-r)/cell),floor((q.x+r)/cell)
        lo_y,hi_y=floor((q.y-r)/cell),floor((q.y+r)/cell)
        for ix in range(lo_x,hi_x+1):
            for iy in range(lo_y,hi_y+1):
                yield from grid.get((ix,iy),())
    for name,stations,r,m in specs:
        path=h.catmull(stations,18); centers=[path[0]]
        for a,b in zip(path,path[1:]):
            n=max(1,ceil((b-a).length/.005))
            centers.extend(a.lerp(b,j/n) for j in range(1,n+1))
        heights=[max(r+.0004,c.z) for c in centers]
        desired=list(heights)
        for j,a in enumerate(centers):
            for b,rb in neighbors(a,r+RMAX+gap):
                s=r+rb+gap
                d2=(a.x-b.x)**2+(a.y-b.y)**2
                if d2>=s*s: continue
                half=sqrt(s*s-d2)
                # 先有的电缆或压在底座上，或是跨线点；低于此处足够远则保留。
                if abs(heights[j]-b.z)>=half and max(heights[j],b.z)>.077:continue
                desired[j]=max(desired[j],b.z+half)
        # 最大坡度 0.62，过线回到地板；保留机械接头端部的空间位置。
        for j in range(1,len(centers)):
            ds=max(.0001,(centers[j]-centers[j-1]).length)
            desired[j]=max(desired[j],desired[j-1]-ds*.62)
        for j in range(len(centers)-2,-1,-1):
            ds=max(.0001,(centers[j]-centers[j+1]).length)
            desired[j]=max(desired[j],desired[j+1]-ds*.62)
        positions=[]
        peak=0
        for j,c in enumerate(centers):
            if j in (0,len(centers)-1):
                assert abs(desired[j]-c.z)<.0025,(name,'physical plug shifted',j,desired[j],c.z)
            z=desired[j] if j not in (0,len(centers)-1) else c.z
            peak=max(peak,z-heights[j])
            p=V((c.x,c.y,z));positions.append(p)
        for p in positions:grid[(floor(p.x/cell),floor(p.y/cell))].append((p,r))
        # 12–18 边，近景保留圆度；用平行移动沿空间曲线放置环。
        obj=h.sweep(name,positions,r,m,18 if r>.014 else 12,0)
        obj['Radius (m)']=r
        obj['Supported at']='Floor + seated bulkheads; local bends are graded over other conductors'
        obj['Measured centerline stations']=len(positions)
        obj['Engagement at glands (mm)']=4
        peaks.append([round(peak*1000,2),name])
    after=audit()
    assert after['overlapping_pairs']<max(1,before['overlapping_pairs']*.12),(before,after)
    ctx.note('Floor harness · curved and graded individual leads with seated terminals',before,
             {**after,'maximum_local_crossing_lift_mm':max(peaks)[0],
              'supported_routes':len(specs),'largest_lifts_mm':sorted(peaks,reverse=True)[:5]})
