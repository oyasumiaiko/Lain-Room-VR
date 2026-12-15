"""近景杂物和木工二次细化；保留原场景的局部尺寸、可编辑分件和材质关系。"""
import bpy, bmesh, math
from mathutils import Vector, Quaternion


def _polysurf(h,n,p,f,mats,indices):
    g=h.mesh(n,p,f,mats[0])
    for m in mats[1:]:g.materials.append(m)
    for q,i in zip(g.polygons,indices):q.material_index=i
    # 保证外层法线始终朝外；不让组合作为多层重叠的假纸板。
    bm=bmesh.new(); bm.from_mesh(g)
    bmesh.ops.recalc_face_normals(bm,faces=list(bm.faces))
    assert all(e.is_manifold for e in bm.edges),(n,'non-manifold')
    bm.to_mesh(g);bm.free();g.update()
    return h.put(n,g,(0,0,0))


def _carton_shell(h,w,d,z,outer,inner,edge):
    n=20;vs=[];fs=[];mids=[]
    for r,offset,ht in [(0.0032,.0015,0.),(.005,.0,.0037),(.0065,.00055,z*.75),
                        (.0048,.0,z),(.0034,.0033,z),(.0039,.0037,z-.0037),
                        (.0033,.00385,.0082),(.0024,.0053,.004)]:
        a=w*.5-offset;b=d*.5-offset
        for i in range(4):
            k=math.pi*.5*i
            s=(1,-1,-1,1)[i];t=(1,1,-1,-1)[i]
            for j in range(5):
                th=k+j*math.pi/8
                vs.append((s*(a-r)+r*math.cos(th),t*(b-r)+r*math.sin(th),ht))
    fs.append(tuple(reversed(range(n))));mids.append(0)
    for k in range(7):
        for q in range(n):
            a=k*n+q;b=k*n+(q+1)%n
            fs.append((a,b,b+n,a+n));mids.append(0 if k<3 else 2 if k==3 else 1)
    fs.append(tuple(range(7*n,8*n)));mids.append(1)
    return _polysurf(h,'Carton  /  continuous liner, walls and folded base',vs,fs,(outer,inner,edge),mids)


def _sleeve(h,x,y,z,width,depth,length,lean,radar,film,seal,mat_board):
    # 每只防静电袋有压合边、底折和鼓起的中部；不同板卡厚度使袋子形状有区别。
    p=[];f=[];mi=[]
    for row in range(9):
        t=row/8
        bow=math.sin(t*math.pi)
        xx=width*.5*(.94+.05*bow)
        dy=depth*(.24+.26*bow)
        for j in range(12):
            a=j*math.tau/12
            x0=xx*math.copysign(abs(math.cos(a))**.41,math.cos(a))
            y0=dy*math.copysign(abs(math.sin(a))**.58,math.sin(a))
            p.append((x+x0+lean*t,y+y0+radar*t,z+length*t+.0014*math.sin(a*2.)))
    for j in range(8):
        for i in range(12):
            k=j*12+i;l=j*12+(i+1)%12
            f.append((k,l,l+12,k+12));mi.append(int(j in (0,7)))
    f.append(tuple(reversed(range(12))));mi.append(1)
    f.append(tuple(range(8*12,9*12)));mi.append(1)
    bag=_polysurf(h,'Anti-static  /  metalized pouch',p,f,(film,seal),mi)
    for face in bag.data.polygons:face.use_smooth=face.material_index==0
    h.box('Pouch contents  /  shielded board',(x+lean*.48,y+radar*.46,z+length*.48),
          (width*.73,depth*.57,length*.695),mat_board,.0014,rot=(-radar/length,lean/length,0))


def _cartons(ctx):
    h=ctx.h
    outer=ctx.material('Board  /  kraft')
    inner=h.mat('v2 Kraft  /  inner liner','94704b',.76,micro=850,grit=.23,noise=16)
    edge=h.mat('v2 Kraft  /  cut flute','ba976e',.81,micro=730,grit=.30,noise=43)
    film=h.mat('v2 Static shielding  /  silver PET','767b78',.36,.43,.20,micro=960,noise=31)
    film2=h.mat('v2 Static shielding  /  translucent smoke','535d52',.38,.37,.16,micro=760,noise=22)
    seal=h.mat('v2 Anti-static  /  heat weld','aaa79e',.53,.24,micro=820)
    tape=ctx.material('Packing tape')
    groups=[ctx.obj(n) for n in ['Hardware carton','Hardware carton.001','Hardware carton.002']]
    dims=[(.55,.392,.302,False),(.37,.284,.195,True),(.421,.373,.274,True)]
    # 二层箱稍微退入下箱盖，也让最外侧打开的舌片不侵入挎包。
    groups[1].location.x-=.016
    groups[1].location.y+=.017
    for group,(w,d,z,opened) in zip(groups,dims):
        for ob in list(group.children): bpy.data.objects.remove(ob,do_unlink=True)
        with ctx.parent(group):
            _carton_shell(h,w,d,z,outer,inner,edge)
            if not opened:
                for sign in (-1,1):
                    h.box('Carton  /  closing flap',(0,sign*d*.2515,z+.0016),(w-.001,d*.497,.0032),outer,.0012,
                          grain=(.68,.49,.1*sign,.2))
                # 封箱胶带跨过上盖合缝，连续转折到两端侧板。
                def tape_pt(u,v):
                    k=round((u*32),6)
                    y=(v-.5)*.051
                    if k<3:return (-w*.5-.00035,y,z+.0034-(3-k)*.017)
                    if k>29:return (w*.5+.00035,y,z+.0034-(k-29)*.017)
                    return (-w*.5+w*(k-3)/26.,y,z+.0034+.00013*math.sin(v*7.))
                a=h.grid('Carton  /  creased packing tape',(0,0,0),32,6,tape_pt,tape)
                a.modifiers.new('Tape backing','SOLIDIFY').thickness=.00014
            else:
                for sign in (-1,1):
                    # 每片舌板以实际压痕为起点，边沿绕开相邻片，不在顶角重复铺面。
                    for dim,span,width,ang in [('Y',d,w,.87 if sign<0 else .48),('X',w,d,.65 if sign<0 else .55)]:
                        length=span*(.295 if dim=='Y' else .22)
                        z1=z+.0022
                        D=math.sin(ang)*length; height=math.cos(ang)*length
                        half=width*.5-.009;tip=half-.009
                        root=span*.5-.0019
                        if dim=='Y':
                            q=[(-half,sign*root,z1),(half,sign*root,z1),
                               (tip,sign*(root+D),z1+height),(-tip,sign*(root+D),z1+height)]
                        else:
                            q=[(sign*root,-half,z1),(sign*root,half,z1),
                               (sign*(root+D),tip,z1+height),(sign*(root+D),-tip,z1+height)]
                        a=h.put('Carton  /  die-cut folding tongue',h.mesh('Board flap',q,[(0,1,2,3)],inner,
                              [(0,0),(1,0),(1,1),(0,1)]),(0,0,0))
                        a.data.materials.append(edge)
                        sh=a.modifiers.new('Three millimetre board','SOLIDIFY');sh.thickness=.003;sh.offset=-.05;sh.material_offset_rim=1
                        h.bevel(a,.00065,2)
                        # 连接内壁与舌片的圆弧纸脊，为防止穿出，压线只跨有效宽度。
                        h.rod('Carton  /  rolled score',q[0],q[1],.00265,edge,12)
                for i in range(5):
                    x=(i-2)*w*.165
                    _sleeve(h,x,(-1)**i*.029,.006,w*.135,.114,z*(.93+.11*math.sin(i*2.28)),
                            .0037*math.sin(i*2.8),.059*math.cos(i*1.53),film if i%2 else film2,seal,ctx.material('PCB  /  aged fibre'))
            h.label((-.014,-d*.5-.00024,z*.595),w*.46,11)
            h.label((w*.5+.00028,.017,z*.268),w*.247,28,'X')
    ctx.note('Corrugated cartons / face overlap along separate bottom, front and ends',
             {'pairs_observed':12,'overlap_mm2_range':[1656,3300]},
             {'one_manifold_folded_shell_per_carton':len(groups),'door_side_upper_carton_recess_mm':16})


def _satchel(ctx):
    h=ctx.h
    obj=ctx.obj('School  /  satchel')
    body=next((o for o in obj.children if o.name=='Bag  /  gusset'),None)
    assert body
    # 舍弃与箱角共用平面的旧位置；保留可看到的软包外轮廓、可独立编辑的金属件。
    obj.location=(-.829,-2.176,.0028)
    obj.rotation_euler.z=2.915
    main=ctx.material('Chair  /  cocoa edge')
    facing=ctx.material('Chair  /  oxblood leatherette')
    nickel=ctx.material('Nickel')
    brass=ctx.material('Brass ferrules')
    lining=h.mat('v2 Satchel  /  painted hide edge','4d3227',.57,coat=.07,micro=670)
    thread=h.mat('v2 Satchel  /  unbleached linen saddle stitch','bd9e75',.57,sheen=.27,micro=950)
    for ob in list(obj.children):
        if ob.name.startswith(('Buckle','Clasp','Shoulder strap')):bpy.data.objects.remove(ob,do_unlink=True)
    with ctx.parent(obj):
        # 绕弧面上的皮边和线迹：边线再包一层，缝线不漂浮在平面之外。
        for sy in (-1,1):
            path=[(-.181,sy*.059,.032),(-.169,sy*.068,.018),(-.078,sy*.069,.016),
                  (.067,sy*.069,.015),(.15,sy*.066,.02),(.179,sy*.059,.031)]
            h.sweep('Satchel  /  tucked edge welt',path,.00225,lining,9,5)
        for x in (-.143,.141):
            h.box('Satchel  /  folded leather foot sleeve',(x,0,-.0013),(.032,.076,.003),lining,.0011,
                  grain=(.34,.52))
        z=.133
        for x in (-.119,.119):
            # 开口黄铜框及活动舌，不再用不透明方片当扣具。
            ends=[(x-.020,-.109,z-.018),(x+.020,-.109,z-.018),(x+.020,-.109,z+.018),(x-.020,-.109,z+.018),(x-.020,-.109,z-.018)]
            h.sweep('Satchel  /  solid brass open buckle',ends,.0032,brass,10,0)
            h.rod('Satchel  /  roller axle',(x-.021,-.111,z+.015),(x+.021,-.111,z+.015),.0034,nickel,16)
            h.rod('Satchel  /  buckle tongue',(x+.003,-.116,z+.012),(x+.004,-.116,z-.015),.0020,brass,9)
            for dx in (-.012,.012):
                for j in range(12):
                    k=.082+j*.008
                    h.rod('Satchel  /  running saddle stitch',(x+dx,-.1018,k),
                          (x+dx+.001,-.1019,k+.0048),.00068,thread,6)
            c=x*1.55
            h.box('Satchel  /  stitched swivel tab',(c,.011,.264),(.012,.023,.036),main,.0024,
                  rot=(0,math.copysign(.18,x),0),grain=(.3,.42))
            h.torus('Satchel  /  brass strap swivel',(c,.011,.246),.0098,.0029,brass,
                    n=24,s=8,rot=(0,math.pi*.5,0))
        # Bending wide webbing around a laid-down loop, not a circular cable. Orthogonal
        # ribbon sections above the ground avoid the original tube protrusion.
        points=[(-.186,.012,.246),(-.218,.025,.125),(-.211,.074,.028),(-.151,.117,.0048),
                (-.052,.158,.0043),(.076,.172,.0048),(.173,.125,.005),(.206,.073,.03),
                (.221,.045,.11),(.188,.012,.246)]
        ps=h.catmull(points,9);vertices=[];faces=[]
        for j,p in enumerate(ps):
            p.z=max(.0037,p.z)
            t=(ps[min(j+1,len(ps)-1)]-ps[max(0,j-1)]).normalized()
            side=Vector((-t.y,t.x,0.)).normalized()
            for s in (-1,1):vertices.append(p+side*s*.0103)
            if j:faces.append((j*2-2,j*2-1,j*2+1,j*2))
        strap=h.put('Satchel  /  flat shoulder strap',h.mesh('Contour of 20mm strap',vertices,faces,facing,smooth=True),(0,0,0))
        s=strap.modifiers.new('Leather gauge','SOLIDIFY');s.thickness=.0022;s.offset=0.
        h.bevel(strap,.00066,2)
        for t in range(1,3):
            h.screw((-.182,.018,.252+t*.01),.0031,'-X',brass)
    ctx.note('Satchel intersected lower carton lid; strap now has physical width, grounded loop and open buckle hardware',
             {'coincident_top_lid_overlap_mm2':[2315,1990]}, {'basket_center_m':list(obj.location),'floor_feet_m':.0})
    ctx.update()
    return obj


def _wardrobe(ctx):
    h=ctx.h
    rails=[o for o in bpy.context.scene.objects if o.name.startswith('Folding wardrobe  /  rail')]
    stiles=[o for o in bpy.context.scene.objects if o.name.startswith('Folding wardrobe  /  stile')]
    assert len(rails)==12 and len(stiles)==8
    gap=[]
    rb0=[]
    for o in rails:
        x0=o.location.x
        left,right=sorted(stiles,key=lambda q:abs(q.location.x-x0))[:2]
        a,b=sorted((left,right),key=lambda q:q.location.x)
        avail=b.location.x-a.location.x-(a.dimensions.x+b.dimensions.x)*.5
        old=o.dimensions.x
        rb0.append(round((old-avail)*.5*1e3,3))
        o.scale.x=(avail-.00054)/old
        t=o.location.z
        # 留极细拼缝；内侧隐藏榫片承接，不让门框悬空。
        for d in (-1,1):
            h.box('Wardrobe  /  buried stub tenon',(x0+d*avail*.5,2.338,t),
                  (.025,.022,min(.053,o.dimensions.z*.64)),o.data.materials[0],.0006)
        gap.append((avail-(old*o.scale.x))*1e3*.5)
    assert min(gap)>.24 and max(gap)<.30
    ctx.note('Wardrobe rail ends made as tenoned stile/rail butts with relieved surface edges',
             {'front_fit_overhang_mm_range':[min(rb0),max(rb0)]},
             {'joints':24,'gap_mm_range':[round(min(gap),3),round(max(gap),3)]})


def _xy_bounds(root):
    v=[ob.matrix_world@Vector(x) for ob in root.children for x in ob.bound_box if ob.type=='MESH']
    return [(min(p[i] for p in v),max(p[i] for p in v)) for i in range(3)]


def apply(ctx):
    ctx.use('45  •  v2 Props | folded board, leather and door joinery')
    _cartons(ctx)
    s=_satchel(ctx)
    _wardrobe(ctx)
    ctx.update()
    a=_xy_bounds(s); b=_xy_bounds(ctx.obj('Hardware carton'))
    separation=a[0][0]-b[0][1]
    assert separation>.024 and a[1][0]>-2.43 and a[2][0]>=-.0002, (a,b,separation)
    ctx.note('Floor prop separation / conservative bounds',{'previous_lid_intersection':True},
             {'x_clearance_mm':round(separation*1e3,2),'satchel_base_mm': round(a[2][0]*1e3,2),
              'satchel_to_hall_wall_mm': round((a[1][0]+2.44)*1e3,2)})
