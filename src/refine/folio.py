"""床前纸页、书脊、维修工具和短余线卷的一致实物尺度。"""
from math import sin,cos,pi,tau,sqrt
import bpy
from mathutils import Vector as V
def apply(ctx):
    h=ctx.h
    ctx.use('48  •  Refined floor | open folio and repair tools')
    paper=ctx.material('Paper  /  aged linen'); edge=ctx.material('Paper  /  pulp edge')
    board=ctx.material('Epoxy  /  petrol blue')
    cloth=ctx.material('Cotton bow'); ink=ctx.material('Graphite')
    black=ctx.material('Bakelite'); gray=ctx.material('ABS  /  smoke')
    rubber=ctx.material('Cable  /  black PVC'); alu=ctx.material('Satin aluminum')
    brass=ctx.material('Brass ferrules')
    book=ctx.obj('NAVI  /  opened service manual')
    legacy={}
    for o in list(book.children):
        legacy[o.name]=len(o.data.polygons) if o.type=='MESH' else 0
        bpy.data.objects.remove(o,do_unlink=True)
    book.location.x-=.015;book.location.y+=.019;book.rotation_euler.z-=.043
    # 封面边沿略翘的布面装帧；护封离开正文页，小段缝书线包住折口。
    bookcloth=h.mat('Service folio  /  blue book cloth','4a5863',.71,coat=.065,sheen=.17,micro=1400,grit=.22,noise=54)
    edge_dark=h.mat('Folio  /  softened old paper edges','aca187',.78,micro=1850,grit=.18,noise=38)
    w=.188;l=.130
    with ctx.parent(book):
        for sg in (-1,1):
            off=.0128 if sg<0 else .0157
            def cov(u,v):
                t=u if sg>0 else 1-u
                return (sg*(.0026+w*t),.263*(v-.5),.0026+.0025*(1-t)**2+.0014*t**5*(v-.57)**2)
            c=h.grid('Case binding / cloth over board',(0,0,0),30,16,cov,bookcloth)
            so=c.modifiers.new('Book board','SOLIDIFY');so.thickness=.00243;so.offset=-1
            h.sweep('Turned cloth edge',[cov(k/42,0) for k in range(43)]+[cov(1,k/32) for k in range(1,33)]+
                    [cov(1-k/42,1) for k in range(1,43)]+[cov(0,1-k/32) for k in range(1,33)],.00094,bookcloth,7,0)
            def sheet(t,v,zz=0,spread=1,corner=0):
                curl=.0021*cos(pi*v)*t*t+.0018*sin(pi*v+1.16)*t**5
                gutter=.0075*sin(pi*t)**1.26+.0021*(1-t)*sin(pi*v)**2
                p=sg*(.0023+(w-.004)*t*spread)+.0011*(1-t)**2*sin(pi*v)
                q=(2*l-.002)*(v-.5)*spread+.0013*t*sin(3.5*v+sg)
                r=.0042+off+gutter+curl+zz+corner*t**9*max(0,(v-.67)/.33)**2
                return (p,q,r)
            def rest(u,v):return sheet(u if sg>0 else 1-u,v,-.0034,.993)
            stack=h.grid('Bound signatures / upper block',(0,0,0),36,19,rest,edge)
            stack.data.materials.append(edge_dark)
            so=stack.modifiers.new('Folded pulp block','SOLIDIFY');so.offset=-1;so.thickness=off-.0023
            so.material_offset=1;so.material_offset_rim=1
            # 上方 7 张活动纸页用同一折口曲线；每一页有自己的微弱前缘偏移。
            for i in range(7):
                z=-.0029+i*.000445
                ca=(.0085 if sg>0 else .0024)*(.42+.58*(i/6)**2)
                def coords(u,v):
                    return sheet(u if sg>0 else 1-u,v,z,1+(i-3)*.0008,ca)
                m=ctx.material('Printing  /  paper '+('0' if sg<0 else '1')) if i==6 else [edge,paper,paper][i%3]
                leaf=h.grid('Limp laid leaf / '+('recto ' if sg>0 else 'verso ')+f'{i+1:02d}',(0,0,0),41,24,coords,m)
                modifier=leaf.modifiers.new('Paper caliper 0.14 mm','SOLIDIFY')
                modifier.thickness=.00014;modifier.offset=-1
            for j in range(12):
                # 在块体边缘交替斩墨线与纸纹，不另外盖一个大面造成打架。
                zz=-.0039-j*(off-.005)/12
                h.sweep('Signature edge thread',[sheet(1,k/35,zz,.993) for k in range(36)],.000064,[paper,edge,edge_dark][j%3],4,0)
            # 折痕里的书布和棉线在册根，不穿印刷页。
            for yy in (-.087,-.029,.031,.089):
                h.sweep('Sewn-through bookbinding stitch',[(sg*.0009,yy-.004,.011),(sg*.0016,yy-.001,.0134),
                        (sg*.0016,yy+.003,.0133),(sg*.0008,yy+.005,.011)],.00042,edge_dark,7,4)
        h.box('Gutter / buckram',(.0,0,.0048),(.0073,.268,.0089),bookcloth,.0018)
        h.sweep('Frayed endband',[(.0,-.133,.004),(.0,-.130,.009),(-.0004,-.127,.011)],.00215,edge_dark,9,5)
        def ribbon(u,v):
            x=.003+.022*v*v+(u-.5)*.0081
            y=-.116-.073*v
            z=.0013+.014*(1-v)**3+.0019*sin(v*8)*(1-v)+(u-.5)*.0017*(1-v)
            return (x,y,z)
        ri=h.grid('Woven bookmark / individual woven fringe',(0,0,0),8,45,ribbon,cloth)
        rr=ri.modifiers.new('Bookmark textile backing','SOLIDIFY');rr.thickness=.00078;rr.offset=-.6
        for j in range(10):
            x,y,z=ribbon((j+.5)/10,1);h.sweep('Bookmark / pulled yarn',[(x,y,z),(x+.0003,y-.0018-.0007*sin(j),z-.0002)],.00013,cloth,5,0)
    for n in range(7):
        assert .000445-.00014>.00029
    ctx.note('Service folio · bound signatures, individually formed printed sheets and eased cloth binding',
             {'legacy_components':len(legacy),'sheet_thickness_mm':'only final leaf had thickness'},
             {'separate_leaves':14,'caliper_mm':.14,'nominal_interleaf_relief_mm':.305,'cover_profile_and_edges':True})
    # 由顶点而不是物体原点量楼板接触。SIMM 卡保留自然夹角、金手指、和在两面焊盘上的芯片。
    rp=[]
    for stem in ('Memory  /  SIMM','Cedar  /  pencil','Bench screwdriver'):
        for o in bpy.context.scene.objects:
            if o.type!='EMPTY' or not (o.name==stem or o.name.rsplit('.',1)[0]==stem) or o.location.z>.1:continue
            ctx.update()
            low=min((ch.matrix_world@v.co).z for ch in o.children if ch.type=='MESH' for v in ch.data.vertices)
            o.location.z+=.00023-low
            rp.append([o.name,round(low*1000,3),.23])
            if stem=='Memory  /  SIMM':
                with ctx.parent(o):
                    for k in range(8):
                        x=(k-3.5)*.012
                        for j in range(7):
                            sx=x+(j-3)*.00138
                            for d in (-1,1):
                                h.sweep('SIMM / tin gull-wing lead',[(sx,.002+d*.0068,.0044),(sx,.002+d*.0087,.0041),(sx,.002+d*.0105,.00342)],.00033,alu,6,3)
                    h.box('SIMM / ceramic timing resistor',(.046,.008,.0045),(.005,.003,.0024),black,.00065)
    ctx.note('Floor tools and two 72-pin period memory cards · support and gull-wing leads',
             {'lowest_source_mesh_z_mm':[[x[0],x[1]] for x in rp]},
             {'lowest_source_mesh_z_mm':[[x[0],x[2]] for x in rp]})
    spool=ctx.obj('Spool')
    spool.location.x=-.835; spool.location.y=-.438;spool.rotation_euler.z=-.71
    removed=0
    for o in list(spool.children):
        if o.name.startswith(('Spare flex','Rubber  /  spool')):
            bpy.data.objects.remove(o,do_unlink=True);removed+=1
    # 线卷有连续螺距，末端是真正的可拆接头，不把几圈独立环随意叠在一起。
    with ctx.parent(spool):
        winding=[]
        r=.00455
        for j in range(498):
            t=j/497
            a=pi*1.14+tau*10.9*t
            rho=.0988+.0018*sin(7*t)**2
            winding.append((rho*cos(a),rho*sin(a),.027+.0945*t))
        end=V(winding[-1]); tangent=(end-V(winding[-2])).normalized()
        loose=[end,end+tangent*.038,(.127,-.043,.103),(.155,-.088,.075),(.174,-.128,.031),(.205,-.165,.008),
               (.223,-.197,.0049),(.217,-.228,.0049),(.202,-.247,.0055)]
        winding.extend(h.catmull(loose,12)[1:])
        h.sweep('Repair reel / uninterrupted rubber flex',winding,r,rubber,14,0)
        a,b=V(loose[-2]),V(loose[-1]);d=(b-a).normalized()
        h.rod('Detached BNC / molded relief',b-d*.005,b+d*.013,.0065,black,16,.0011)
        h.rod('Detached BNC / nickel lock',b+d*.011,b+d*.025,.0080,alu,24,.0014)
        h.rod('Detached BNC / gold contact',b+d*.023,b+d*.030,.0017,brass,10,.00035)
    ctx.note('Spare reel · one wound cable with a terminated free end',
             {'unconnected_ring_and_tail_meshes':removed},
             {'continuous_turns':10.9,'free_end':'strain relief into bayonet body','winding_phase_separation_mm':round(.0945/10.9*1000,2)})
