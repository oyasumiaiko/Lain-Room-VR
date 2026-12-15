"""卧室局部：布料接触、毛绒坐姿、滑窗五金、雨水。所有零件可单独编辑。"""
import math, random, bpy
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree

def named(obj,p):
    return obj.name == p or obj.name.startswith(p+'.') and obj.name[len(p)+1:].isdigit()

def only(group,p):
    return next(o for o in group.children if named(o,p))

def direct(o, fn):
    # 只改本实例的网格；第一版中螺丝、箱体、表面共享数据。
    if o.data.users>1:o.data=o.data.copy()
    for v in o.data.vertices:v.co=fn(v.co.copy())
    o.data.update()

def profile(h,name,pts,y0,y1,m):
    n=len(pts);vs=[(x,y,z) for y in (y0,y1) for x,z in pts]
    fs=[tuple(range(n)),tuple(reversed(range(n,2*n)))]
    fs += [(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    o=h.put(name,h.mesh(name,vs,fs,m),(0,0,0)); h.bevel(o,.00036,2)
    return o

def window(ctx):
    h=ctx.h;m=ctx.material
    a=bpy.data.collections['01  •  Apartment | joinery & boards']
    olds=[o for o in a.objects if named(o,'Track') or named(o,'Track  /  lip')]
    assert len(olds)==10
    ymin,ymax=-.07,2.136
    # Record only coincident outward-facing end geometry, not intentional buried contacts.
    old_ends = sum(1 for o in olds if abs(o.location.y-o.dimensions.y*.5-ymin)<1e-5)
    assert old_ends==10
    for o in olds:bpy.data.objects.remove(o,do_unlink=True)
    ctx.use('33  •  Window | sliding hardware & weather')
    al=m('Satin aluminum'); rubber=m('Rubber  /  feet'); steel=m('Steel  /  polished edge')
    slate=m('Gunmetal  /  rack')
    felt=h.mat('Weather strip / graphite pile','373c3c',.89,sheen=.28,micro=2600,grit=.24,noise=31)
    q=[(2.056,1.03755),(2.202,1.03755),(2.202,1.067),(2.197,1.067),
       (2.196,1.045),(2.1538,1.045),(2.152,1.050),(2.148,1.050),
       (2.1462,1.045),(2.130,1.045),(2.1293,1.068),(2.1237,1.068),
       (2.123,1.045),(2.1068,1.045),(2.105,1.050),(2.101,1.050),
       (2.0992,1.045),(2.062,1.045),(2.061,1.067),(2.056,1.067)]
    p=profile(h,'Extruded double sash track / lower',q,ymin+.0012,ymax-.0012,al)
    top=[(x,2.271-(z-1.03755)*1.29) for x,z in reversed(q)]
    g=profile(h,'Extruded double sash track / head',top,ymin+.0016,ymax-.0016,al)
    for x in (2.061,2.196):
        h.box('Sash track / wool pile',(x,(ymin+ymax)*.5,2.2338),(.0029,ymax-ymin-.009,.0048),felt,.00052)
    for y,sg in ((ymin+.006,1),(ymax-.006,-1)):
        for x in (2.103,2.150):
            h.box('Compression stop / neoprene',(x,y,1.071),(.036,.013,.040),rubber,.0021)
            h.box('Head guide / nylon block',(x,y,2.239),(.036,.013,.029),rubber,.0021)
            h.screw((x,y+.0071*sg,1.079),.0024,'-Y' if sg>0 else 'Y',m=steel,slotted=True)
    rails=sorted((o for o in a.objects if named(o,'Sash rail')),key=lambda o:(round(o.location.x,4),o.location.z))
    stiles=sorted((o for o in a.objects if named(o,'Sash stile')),key=lambda o:(round(o.location.x,4),o.location.y))
    assert len(rails)==len(stiles)==4
    def miter(obj,pts):
        # 双斜接端：四条型材的可见面相连，但保留 0.4mm 接缝。
        p=V((0,sum(y for y,z in pts)/4,sum(z for y,z in pts)/4))
        # 按轮廓逆时针生成端盖及外表。
        pts=sorted(pts,key=lambda yz:math.atan2(yz[1]-p.z,yz[0]-p.y))
        vs=[(x,y-obj.location.y,z-obj.location.z) for x in (-.0215,.0215) for y,z in pts]
        fs=[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]
        obj.data=h.mesh('Sash / double-miter extrusion',vs,fs,al)
        obj.modifiers.get('Machined radii').width=.00125
    for k in (0,1):
        lo,hi=rails[k*2:k*2+2]
        left,right=stiles[k*2:k*2+2]
        y0=left.location.y-.0185;y1=right.location.y+.0185
        z0=lo.location.z-.0215;z1=hi.location.z+.0215
        w=.037;H=.043;gap=.00034
        miter(lo,((y0+gap,z0),(y1-gap,z0),(y1-w-gap,z0+H),(y0+w+gap,z0+H)))
        miter(hi,((y0+w+gap,z1-H),(y1-w-gap,z1-H),(y1-gap,z1),(y0+gap,z1)))
        miter(left,((y0,z0+gap),(y0+w,z0+H+gap),(y0+w,z1-H-gap),(y0,z1-gap)))
        miter(right,((y1-w,z0+H+gap),(y1,z0+gap),(y1,z1-gap),(y1-w,z1-H-gap)))
        # 搭进细胶条的内角；露出的 O 型密封在玻璃两侧压住而不是把玻璃画在框上。
        for z in (z0+H-.0017,z1-H+.0017):
            h.box('Glazing / horizontal rolled bead',(lo.location.x-.009,(y0+y1)*.5,z),
                  (.015,y1-y0-2*w+.0015,.008),rubber,.0018)
    ctx.note('两扇窗框横轨与竖框的可见平面相叠','直切互压','8 个角的斜接端分离；两层原片保留，新增横向胶条')
    # Wheel tread reaches the extrusion ridge; bracket overlaps only the hidden underside of the sash.
    for k in (0,1):
        x=2.103+.047*k; ya=ymin+.025+(2.206*.5-.031)*k
        yb=1.033+.007+(2.206*.5-.033)*k
        for y in (ya+.08,yb-.08):
            h.box('Sash roller / folded carriage',(x,y,1.067),(.026,.037,.012),slate,.0014)
            h.cyl('Sash roller / nylon tread',(x,y,1.061),.011,.013,rubber,'X',28,.001)
            h.cyl('Sash roller / captive pin',(x,y,1.061),.004,.032,steel,'X',16,.00065)
    # A filed keeper receives the existing crescent on the second rail rather than on a bare stile.
    y=1.033
    h.box('Sash keeper / bent plate',(2.047,y-.040,1.519),(.019,.031,.071),al,.002)
    h.box('Sash keeper / capture lip',(2.035,y-.039,1.549),(.017,.030,.009),steel,.0014)
    for z in (1.495,1.539):h.screw((2.037,y-.039,z),.0025,'-X',m=steel,slotted=True)
    # Rain sits on the outside of the actual polygon, never on the gasket. The narrow trails
    # have irregular branching widths and hull depth, but use the same water as the droplets.
    rng=random.Random(92071); water=m('Rain  /  water'); trails=0; removed=0
    for k in (0,1):
        pane=ctx.obj('Quiet glass'+('.001' if k else '')); base=pane.matrix_world.translation.x
        corners=[pane.matrix_world@v.co for v in pane.data.vertices]
        yl,yh=min(v.y for v in corners),max(v.y for v in corners)
        zl,zh=min(v.z for v in corners),max(v.z for v in corners)
        old=ctx.obj('Beads  /  rain on sash '+str(k+1)); src=old.data
        verts=[];faces=[]
        for i in range(len(src.vertices)//29):
            vs=[src.vertices[i*29+j].co.copy() for j in range(29)]
            if any(not (yl+.014<v.y<yh-.014 and zl+.027<v.z<zh-.029) for v in vs):removed+=1;continue
            o=len(verts)
            for j,v in enumerate(vs):
                v.x=base+max(0,v.x-base-.00005)
                if j<7:v.x=base
                verts.append(tuple(v))
            faces.extend(tuple(o+int(t)-29*i for t in p.vertices) for p in src.polygons[i*28:(i+1)*28])
        old.data=h.mesh('Wet glazing / seated lens droplets '+str(k),verts,faces,water,smooth=True)
        assert verts and min(v[0] for v in verts)==base
        streak_v=[];streak_f=[]
        for j in range(31):
            yc=rng.uniform(yl+.025,yh-.025); z=rng.uniform(zl+.14,zh-.04)
            length=min(rng.uniform(.018,.124),z-zl-.038); wid=rng.uniform(.00031,.00079); turn=rng.uniform(-.0037,.0042)
            n=15; o=len(streak_v)
            for i in range(n+1):
                t=i/n; y=yc+turn*(t*t-.3*t)+.00038*math.sin(14*t+j)
                w=wid*(.22+.78*math.sin(math.pi*t)**.67)*(1+.35*math.sin(33*t+j))
                for f in (-1,0,1):streak_v.append((base+.000018+(1-abs(f))*.00013*math.sin(math.pi*t),y+f*w,z-t*length))
                if i:
                    u=o+3*(i-1);streak_f.extend(((u,u+3,u+4,u+1),(u+1,u+4,u+5,u+2)))
            trails+=1
        s=h.put('Wet glazing / gravity streaks '+str(k),h.mesh('Gravity streaks',streak_v,streak_f,water,smooth=True),(0,0,0))
        s.visible_shadow=False;s.display_type='WIRE'
    assert len(p.data.polygons)==len(q)+2 and len(g.data.polygons)==len(top)+2
    new_ends = sum(1 for ob in (p,g) for poly in ob.data.polygons
        if abs(poly.normal.y)>.99 and abs(poly.center.y-ymin)<.00001)
    assert new_ends==0
    ctx.note('窗轨与滑道唇边共面的外露端面',old_ends,new_ends,'个；两个完整挤压截面，端止另装')
    ctx.note('窗框内滴水位置与玻璃表面的间隔',0.05,0.0,'毫米；另移除越过胶条的滴珠 '+str(removed)+' 个，新增重力水痕 '+str(trails)+' 条')

def plush(ctx):
    h=ctx.h;m=ctx.material
    ctx.use('34  •  Sill | seated toys & mended seams')
    floor=1.038
    # 仍保留五只玩偶；两对靠近，中间留呼吸空间，不把它们排成等间距展示。
    poses=(
        ('01  •  Taro',1.944,.120,-1.362,(-.063,.043)),
        ('02  •  Little bear',1.996,.381,-1.679,(.022,-.111)),
        ('03  •  Mugi',1.941,.906,-1.425,(-.048,.096)),
        ('04  •  Panda',1.975,1.174,-.742,(.110,-.078)),
        ('05  •  Cinnamon',1.948,1.692,-1.514,(-.054,-.082)),
    )
    # Keep original colors, add uneven seam wear through short cotton threads independent of the fur shell.
    seam_worn=h.mat('Mending / faded cotton','9e8a6e',.81,sheen=.38,micro=2150,grit=.18)
    seam_tone=h.mat('Mending / cocoa thread','6a5544',.78,sheen=.26,micro=2600,grit=.18)
    glint=[]; g_before=[]; g_after=[]; rims=[]
    ctx.update()
    for index,(name,x,y,yaw,tilt) in enumerate(poses):
        toy=ctx.obj(name)
        contacts=[o for o in toy.children if named(o,'Terry  /  torso') or named(o,'Terry  /  haunch')]
        assert len(contacts)==3,name
        def zmin():return min((o.matrix_world@v.co).z for o in contacts for v in o.data.vertices)
        g_before.append(round((zmin()-floor)*1000,3))
        toy.location.x=x;toy.location.y=y;toy.rotation_euler=(tilt[0],tilt[1],yaw)
        ctx.update();toy.location.z+=floor-.0022-zmin();ctx.update()
        for o in toy.children:
            if o.type!='MESH' or not (o in contacts or named(o,'Felt  /  sole') or '  /  nap' in o.name or named(o,'Toe')):continue
            minz=min((o.matrix_world@v.co).z for v in o.data.vertices)
            if minz>floor+.008:continue
            toW=o.matrix_world.copy(); toL=toW.inverted()
            def sit(v):
                p=toW@v
                # The lower pile compresses gradually into the support plane.
                if p.z<floor+.008:
                    t=max(0,min(1,(p.z-floor+.0022)/.0102))
                    p.z=floor-.00035+.00835*t*t*(1.4-.4*t)
                return toL@p
            direct(o,sit)
        ctx.update();g_after.append(round((zmin()-floor)*1000,3))
        for o in list(toy.children_recursive):
            if named(o,'Glass bead  /  pinpoint'):
                glint.append(o.name);bpy.data.objects.remove(o,do_unlink=True)
        o=only(toy,'Terry  /  torso')
        head=next(o for o in toy.children if o.type=='EMPTY' and named(o,'Head'))
        parts=[(toy,o,'Embroidery  /  side seam',True),(head,only(head,'Terry  /  head'),'Forehead seam',False)]
        for root,shell,old_name,is_torso in parts:
            old=only(root,old_name);bpy.data.objects.remove(old,do_unlink=True)
            d=bpy.context.evaluated_depsgraph_get()
            BVH=BVHTree.FromObject(shell,d)
            xf=root.matrix_world.inverted()@shell.matrix_world
            # Torso seam wraps one side of the body back toward the tag; skull seam follows cap.
            def line(t):
                if is_torso:
                    z=.059+.127*t
                    angle=.39+(.64 if index in (0,2) else .29)*t+.16*math.sin(4*t+index)
                    if index%2:angle=math.pi-angle
                    ray=V((math.cos(angle),math.sin(angle),0))
                    point,normal,face,dist=BVH.ray_cast(V((0,0,z-.108)),ray,.16)
                else:
                    a=.21+2.22*t
                    ray=V((.022*math.sin(9*t+index),-math.cos(a),math.sin(a))).normalized()
                    point,normal,face,dist=BVH.ray_cast(V((0,0,0)),ray,.16)
                assert point is not None,(root.name,shell.name,t)
                return xf@(point+ray*.00032)
            pts=[line(k/48) for k in range(49)]
            rmat=seam_worn if index in (0,4) and is_torso else seam_tone if index in (0,4) else shell.data.materials[0]
            with ctx.parent(root):
                h.sweep('Set-in plush seam',pts,.00059 if is_torso else .00044,rmat,7,0,cap=True)
                if index in (0,4) and is_torso:
                    for j in range(3,41,3):
                        p0=pts[j];p1=pts[j+1]; tangent=(p1-p0).normalized()
                        side=tangent.cross(V((1,0,.35))).normalized()
                        h.sweep('Paired running stitch',[p0-side*.00112,p0.lerp(p1,.48)+V((.00023,0,.00011)),p1+side*.00112],
                            .00028,rmat,5,2)
        ctx.update()
        # For every seated toy, contact vertices stay on the rectilinear face, not under the rail or hanging beyond the nosing.
        base=[o.matrix_world@v.co for o in contacts for v in o.data.vertices if (o.matrix_world@v.co).z<floor+.001]
        assert base and all(1.842<=p.x<=2.226 and -.141<=p.y<=2.207 for p in base),(name,[(p.x,p.y,p.z) for p in base if not 1.842<=p.x<=2.226][:5])
        rims.append(len(base))
    assert len(glint)==10 and all(-.39<x<.01 for x in g_after)
    ctx.note('五只玩偶最低接触点相对窗台高度',g_before,g_after,'毫米；压缩形成有限面积、轻埋毛圈，不靠单点贴合')
    ctx.note('不贴曲面的毛绒缝线、假高光球','10 条旧缝线、10 个白球','10 条贴合布体缝线；移除十个高光球，让眼珠由场景光真实反射')
    ctx.note('五只玩偶压脚的支撑顶点','未约束',rims,'顶点；五组均落在窗台可承托面内')

def bed(ctx):
    h=ctx.h;m=ctx.material
    b=ctx.obj('Low bed  /  frame'); duvet=only(b,'Duvet  /  drape')
    roll=only(b,'Blanket  /  rolled turnback'); sheet=only(b,'Fitted sheet')
    sep=duvet.modifiers.get('Batting & lining'); assert sep and sep.thickness>.01
    mat=only(b,'Mattress')
    ctx.update()
    deps=bpy.context.evaluated_depsgraph_get();bvh=BVHTree.FromObject(mat,deps)
    xf=b.matrix_world.inverted()@mat.matrix_world
    xi=xf.inverted()
    def clearance(p):
        point,normal,idx,dist=bvh.find_nearest(xi@p)
        return (dist if (xi@p-point).dot(normal)>0 else -dist), (xf.to_3x3()@normal).normalized()
    def fit_top(p):
        # 非等距的短折纹；布料在便携机四脚下保持压平，松弛区域才会产生折纹。
        if p.z<.20 or p.y<-1.012:return p
        X,Y=p.x,p.y
        hold=max(0.,abs(X-.008)-.170,abs(Y-.379)-.139)
        w=max(0,min(1,hold/.095)); w=w*w*(3-2*w)
        wrinkles=0.
        for x,y,a,L,W,A in ((.16,-.350,-.78,.179,.018,.0048),(.26,-.291,-.66,.126,.014,.0039),
                            (-.324,.447,.94,.138,.016,.0053),(-.254,.552,.73,.120,.018,.0047),
                            (.163,.701,-.31,.198,.018,.0041)):
            c,s=math.cos(a),math.sin(a);u=c*(X-x)+s*(Y-y);v=(-s*(X-x)+c*(Y-y)+u*u*.20)/W
            wrinkles+= A*(1-2*v*v)*math.exp(-v*v-(u/L)**4)
        p.z+=w*wrinkles
        d,n=clearance(p)
        target=.0108
        if d<target:
            p+=n*(target-d)
        return p
    sh_world=sheet.matrix_basis.copy(); sh_inv=sh_world.inverted()
    def shfix(v):
        p=sh_world@v; d,n=clearance(p)
        if d<.0011:p+=n*(.0011-d)
        return sh_inv@p
    direct(sheet,shfix)
    def violation(o,z,evaluated=False):
        x=o.matrix_basis
        me=o.evaluated_get(bpy.context.evaluated_depsgraph_get()).data if evaluated else o.data
        ds=[clearance(x@v.co)[0] for v in me.vertices]
        return len([d for d in ds if d<z]),round(min(ds)*1000,4)
    before=violation(duvet,0.,True)
    print('SOFTGOODS mattress / before final surfaces:',before,flush=True)
    def remap(o,fn):
        x=o.matrix_basis.copy();y=x.inverted()
        direct(o,lambda v:y@fn(x@v))
    # Thin lining offset minimizes bulk at corners; material remains separately editable.
    sep.thickness=.0081
    for o in [duvet,roll]+[a for a in b.children if named(a,'Edge  /  overlock')]:
        remap(o,fit_top)
    ctx.update()
    aft=violation(duvet,0.,True)
    assert aft[0]==0, aft
    ctx.note('羽绒被衬里及被面穿过床垫',before[0],aft[0],'求值后顶点；沿真实倒圆床垫表面让位，并按同一位移修缝边')
    ctx.note('被面到床垫的最小带符号距离',before[1],aft[1],'毫米；下层厚度 8.1mm')
    # PBR 纱线细节补在已有扫描法线之后；保留扫描颜色、粗糙度、纬向和挂布。
    for source in {duvet.data.materials[0],duvet.data.materials[1]}:
        new=source.copy();new.name=source.name+' / yarn relief'
        for o in (duvet,roll):
            for sl in o.material_slots:
                if sl.material==source:sl.material=new
        nodes=new.node_tree.nodes; lk=new.node_tree.links.new
        bs=nodes.get('Principled BSDF');norm=bs.inputs['Normal']
        normal_input=norm.links[0].from_socket
        uv=nodes.new('ShaderNodeTexCoord');uv.location=(-1000,-740)
        sep=nodes.new('ShaderNodeSeparateXYZ');sep.location=(-810,-725);lk(uv.outputs['UV'],sep.inputs['Vector'])
        def mathop(op,a,b=None,pos=(0,0)):
            n=nodes.new('ShaderNodeMath');n.operation=op;n.location=pos
            for i,v in enumerate((a,b)):
                if v is None:continue
                if isinstance(v,(int,float)):n.inputs[i].default_value=v
                else:lk(v,n.inputs[i])
            return n.outputs[0]
        yarn=mathop('SINE',mathop('MULTIPLY',sep.outputs[0],1740,(-620,-680)),pos=(-440,-680))
        fill=mathop('SINE',mathop('MULTIPLY',sep.outputs[1],1960,(-620,-810)),pos=(-440,-810))
        cross=mathop('MULTIPLY',yarn,fill,(-220,-742))
        bump=nodes.new('ShaderNodeBump');bump.name='Warp and weft / fine linen';bump.location=(10,-610)
        bump.inputs['Strength'].default_value=.23;bump.inputs['Distance'].default_value=.00019
        lk(normal_input,bump.inputs['Normal']);lk(cross,bump.inputs['Height']);lk(bump.outputs[0],norm)
    ctx.note('被面布料二次细化','扫描层大皱折','保留扫描并融合独立纬经线、小幅压力褶皱与主缝走向')
    # The signed map only addresses the mattress. Fix pillow/headboard clearance separately.
    pillow=next(o for o in b.children if named(o,'Washed pillowcase'))
    for o in pillow.children:
        if o.type!='MESH':continue
        # Shape lower pillow panel at contact. Keep broad compressed footprint—raise seam
        # edges only where the amount of actual penetration into the mattress needs it.
        p2b=b.matrix_world.inverted()@o.matrix_world;b2p=p2b.inverted()
        def press(v):
            p=p2b@v
            if p.z<.378 and abs(p.x)<.477 and p.y>-.998:
                p.z=max(p.z,.369+min(.009,abs(p.y+.76)*.030))
            if p.y<-1.011:p.y=-1.011+(p.y+1.011)*.19
            return b2p@p
        direct(o,press)
    ctx.use('35  •  Bed | mended ticking & portable support')
    tm=h.mat('Ticking / khaki thread','a29578',.76,sheen=.24,micro=1700,grit=.19)
    canvas=h.mat('Mattress tabs / fine cotton','bfbaa1',.83,sheen=.27,micro=1500,grit=.22,noise=27)
    # Real cloth turning handles sit beneath the fitted sheet; stitched tabs disappear into ticking.
    with ctx.parent(b):
        for y0 in (-.376,.598):
            pts=[(-.483-.026*math.sin(math.pi*t)**.76,y0+.151*(t-.5),.279-.008*math.sin(math.pi*t))
                for t in [j/32 for j in range(33)]]
            vs=[]
            for x,y,z in pts:vs.extend(((x,y,z-.011),(x,y,z+.011)))
            fs=[(2*i,2*i+1,2*i+3,2*i+2) for i in range(len(pts)-1)]
            o=h.put('Mattress / webbing carry loop',h.mesh('Webbing band',vs,fs,canvas,smooth=True),(0,0,0))
            sol=o.modifiers.new('Folded webbing thickness','SOLIDIFY');sol.thickness=.00135
            for sg in (-1,1):
                p=(pts[0] if sg<0 else pts[-1]); y=p[1]+sg*.009
                h.box('Mattress / stitched turn-under tab',(-.484,y,.28),(.0021,.021,.027),canvas,.0005)
                for j in range(6):
                    h.rod('Mattress / bar tack',(-.4852,y+(j-2.5)*.0023,.269),(-.4853,y+(j-2.4)*.0023,.291),.00031,tm,5)
    quilt_thread=h.mat('Duvet / olive cotton stitch','5d6850',.85,sheen=.18,micro=2100,grit=.15)
    for index,y0 in enumerate((-.10,.22,.55)):
        # The duvet inner topstitch follows precise edited surface coordinates.
        verts=duvet.data.vertices; rows=193; cols=144
        assert len(verts)==rows*cols
        j=int((y0+.70)*98)
        with ctx.parent(b):
            for i in range(15,cols-15,3):
                a=verts[j*cols+i].co.copy(); p=verts[j*cols+i+1].co.copy()
                ll=(p-a).length
                if ll<.002:continue
                h.rod('Duvet / low contrast saddle stitch',a+V((0,0,.00057)),a.lerp(p,.64)+V((0,0,.00057)),.00028,quilt_thread,5)
    # The terminal remains portable: closed rear plug shield, PC card stop and real hinge end caps.
    laptop=ctx.obj('Portable  /  book computer')
    ctx.update()
    xfl=b.matrix_world.inverted()@laptop.matrix_world
    # Seat all four original rubber pads against local surface, not the global blanket plane.
    tBVH=BVHTree.FromObject(duvet,bpy.context.evaluated_depsgraph_get())
    gaps0=[];gaps1=[]
    feet=[o for o in laptop.children if named(o,'Foot')]
    assert len(feet)==4
    for o in feet:
        centre=xfl@o.location
        pt,n,fi,ds=tBVH.ray_cast(centre+V((0,0,.16)),V((0,0,-1)),.40)
        assert pt is not None
        # Use the top evaluated surface, avoiding pad placement in the lining.
        ext=o.dimensions.z*.5
        delta=pt.z-(centre.z-ext)-.00035
        gaps0.append(round((-delta-.00035)*1000,4))
        o.location.z+=delta
        new_centre=xfl@o.location
        gaps1.append(round((new_centre.z-ext-pt.z)*1000,4))
    assert max(abs(x+.35) for x in gaps1)<.0002, gaps1
    slate=m('Gunmetal  /  rack');rubber=m('Rubber  /  feet');cream=m('ABS  /  old ivory');steel=m('Steel  /  polished edge')
    # 同一张日文图谱改用灰度遮罩，只印字，不把米色桌面键帽剪贴到深色便携机键帽。
    legends=[o for o in laptop.children if named(o,'Legend')]
    keymat=m('Keys  /  JIS legends').copy();keymat.name='Portable keys / light ink on graphite'
    nodes=keymat.node_tree.nodes;lk=keymat.node_tree.links.new
    atlas=next(n for n in nodes if n.type=='TEX_IMAGE' and n.image)
    mask=nodes.new('ShaderNodeRGBToBW');mask.location=(-570,230);lk(atlas.outputs['Color'],mask.inputs[0])
    ramp=nodes.new('ShaderNodeValToRGB');ramp.location=(-255,230)
    a,c=ramp.color_ramp.elements
    a.position=.028;a.color=h.linear('e5e1c9')
    c.position=.170;c.color=h.linear('272526')
    lk(mask.outputs[0],ramp.inputs[0])
    bs=nodes['Principled BSDF'];lk(ramp.outputs[0],bs.inputs['Base Color']);bs.inputs['Roughness'].default_value=.48
    keymat.diffuse_color=h.linear('272526')
    swatch=nodes.new('ShaderNodeTexImage');swatch.name='Solid / graphite viewport swatch';swatch.hide=True;nodes.active=swatch
    for o in legends:
        if o.data.users>1:o.data=o.data.copy()
        o.data.materials[0]=keymat
    assert len(legends)==71
    ctx.note('便携机日文键位印字','米白标签盖在黑色键帽','71 个键位改为深色键帽上的浅色印字；保留图谱、无新增纹理依赖')
    with ctx.parent(laptop):
        for s in (-1,1):
            h.cyl('Portable hinge / inset captive pin',(s*.129,.092,.062),.0084,.0037,steel,'X',20,.00072)
            h.cyl('Portable hinge / leaf washer',(s*.131,.092,.062),.0054,.0041,slate,'X',16,.0006)
            h.box('Portable hinge / base leaf',(s*.097,.089,.052),(.049,.028,.0052),slate,.0010)
        h.box('PC Card / grip cap',(.173,.001,.027),(.006,.051,.0068),cream,.0017)
        for j in range(4):
            h.box('PC Card / indented grip',(.174,.001+(j-1.5)*.010,.0304),(.0031,.0056,.00072),slate,.00032)
        h.box('Rear connector / dust shutter',(-.023,.107,.024),(.104,.009,.023),rubber,.002)
        h.box('Rear connector / pull tab',(-.022,.114,.024),(.034,.009,.008),slate,.0014)
    ctx.note('便携机各脚垫到羽绒被面的接触距',gaps0,gaps1,'毫米；优先与被面接触，轻埋软橡胶脚垫')
def apply(ctx):
    window(ctx);plush(ctx);bed(ctx)
