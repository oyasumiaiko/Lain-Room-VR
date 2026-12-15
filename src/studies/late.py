"""Layer 12 的卧室变化：依据窗口剪影、低床及实物布线路径，保留同一座可步入的房间。"""
import bpy
from math import pi,tau,sin,cos,sqrt,exp
from mathutils import Vector as V, Matrix
from mathutils.bvhtree import BVHTree

KONAKA='https://yamaki-nyx.hatenablog.com/entry/2018/07/04/004309'
WIDE='https://cdn-ak.f.st-hatena.com/images/fotolife/y/yamaki_nyx/20180703/20180703145853.png'
BOOK='https://lainarchive.com/books/visual-experiments-lain-600dpi/pages/0066.jpg'
BANDAI='https://www.b-ch.com/titles/164/012'

def lathe(h,name,x,y,section,m,N=64):
    vs=[(r*cos(i*tau/N),r*sin(i*tau/N),z) for z,r in section for i in range(N)]
    fs=[(k*N+i,k*N+(i+1)%N,(k+1)*N+(i+1)%N,(k+1)*N+i) for k in range(len(section)-1) for i in range(N)]
    fs += [tuple(reversed(range(N))),tuple(range((len(section)-1)*N,len(section)*N))]
    me=h.mesh(name,vs,fs,m,smooth=True)
    me.polygons[-1].use_smooth=False;me.polygons[-2].use_smooth=False
    return h.put(name,me,(x,y,0))

def apply(ctx):
    h=ctx.h
    m=ctx.material
    ctx.use('Landscape | altered bed and softgoods')
    oldbed=ctx.obj('Low bed  /  frame')
    bed=ctx.clone(oldbed,location=(oldbed.location.x,oldbed.location.y+.253,oldbed.location.z))
    duvet=ctx.clones[ctx.obj('Duvet  /  drape')]
    ctx.drop('Portable  /  book computer')
    # 地板和纸质维修区在此前版本中经过独立验证，保留其底层支撑及细节。
    # 去掉消耗道具箱子，给明显的新设备留出容纳空间。
    for ob in list(ctx.scene.objects):
        if ob.type=='EMPTY' and ob.name.startswith('Hardware carton') and ob.location.x>1.2:
            ctx.drop(ob)
    for name in ('01  •  Taro','02  •  Little bear','04  •  Panda','05  •  Cinnamon'):
        ctx.drop(name)
    source_mat=duvet.material_slots[0].material
    u=source_mat.copy();u.name='Landscape / indigo washed cotton'
    u.diffuse_color=h.linear('374052')
    for nd in u.node_tree.nodes:
        if nd.type=='MIX_RGB' and nd.blend_type=='MULTIPLY':
            nd.inputs[1].default_value=h.linear('3e4c73')
            nd.inputs[0].default_value=.50
    for o in bed.children_recursive:
        if o.type!='MESH':continue
        for i,sl in enumerate(o.material_slots):
            if sl.material==source_mat:
                ctx.local_material(o,u,i)
    pad=m('Rubber  /  feet');oxide=m('Copper  /  heat bloom')
    gun=m('Gunmetal  /  rack');brass=m('Brass ferrules')
    steel=m('Steel  /  polished edge');black=m('Cable  /  black PVC')
    charcoal=m('Cable  /  charcoal');rubber=m('Rubber  /  feet')
    shell=h.mat('Landscape / dulled iron presswork','44404b',.48,.53,coat=.11,micro=520,grit=.2,noise=12)
    edge=h.mat('Landscape / browned machined rims','645051',.32,.72,micro=960,grit=.17,noise=23)
    violet=h.mat('Landscape / rabbit dyed violet','51405f',.83,sheen=.35,micro=550,grit=.23,noise=10)
    ctx.update()
    d=BVHTree.FromObject(duvet,bpy.context.evaluated_depsgraph_get())
    inv=duvet.matrix_world.inverted()
    def bedding(x,y):
        at=inv@V((x,y,1.2))
        p,n,fi,ds=d.ray_cast(at,V((0,0,-1)),1.35)
        return (duvet.matrix_world@p).z if p is not None else None
    xx,yy=1.505,-.335
    supporting=bedding(xx,yy)
    assert supporting and supporting>.33
    rabbit=ctx.clone('03  •  Mugi',location=(xx,yy,supporting+.102),rotation=(.16,1.32,-1.34))
    rabbit.scale*=.87
    for child in rabbit.children_recursive:
        if child.type=='MESH' and child.name.split(' · ',1)[-1].startswith(('Terry  /  torso','Appliqué  /  tummy')):
            ctx.local_material(child,violet)
    ctx.update()
    # 把洋娃娃的接触位置按实际造型和布面采样落座，而不是按原点猜高度。
    dev=[]
    for child in rabbit.children_recursive:
        if child.type!='MESH' or '  /  nap' in child.name:continue
        for vv in child.data.vertices[:][::11]:
            p=child.matrix_world@vv.co
            support=bedding(p.x,p.y)
            if support is not None:dev.append(p.z-support)
    assert dev
    rabbit.location.z+=.002-min(dev)
    ctx.note(WIDE,'从整齐的窗台陈列改为缆线压过低床，移走便携机；一只小兔挪到毯上侧躺。',
             '床沿和小兔支撑依据现有房间与同一帧构图推演，没有逐厘米的官方床位。')

    # 盛大的圆鼓部件在画中压着窗右缘；同一结构用底座、壁厚轮廓、接头和压圈实现。
    ctx.use('Landscape | stacked window-side machine')
    x,y=1.756,.858
    with h.group('Expansion stage / window cylinder',(x,y,0)) as plant:
        h.box('Pump plant / loaded cast plinth',(0,0,.056),(.411,.449,.075),gun,.010)
        for xx in (-.154,.154):
            for yy0 in (-.160,.160):
                h.box('Pump plant / elastic mount',(xx,yy0,.011),(.061,.068,.022),pad,.006)
                h.cyl('Pump plant / compression washer',(xx,yy0,.098),.015,.0071,steel,w=.0008,n=16)
        groups=[
          ([ (.089,.167),(.105,.188),(.165,.194),(.205,.173),(.515,.173),(.542,.191),(.612,.196),(.636,.178),(.708,.158)],shell),
          ([ (.717,.139),(.744,.151),(.793,.164),(.975,.162),(1.005,.180),(1.047,.181),(1.080,.142),(1.125,.125)],shell),
          ([ (1.133,.099),(1.178,.111),(1.205,.130),(1.410,.128),(1.447,.150),(1.490,.151),(1.516,.127),(1.585,.096)],shell)]
        for j,(prof,mat0) in enumerate(groups):
            lathe(h,f'Machine drum {j+1} / rolled shell',0,0,prof,mat0)
        for z,r,th in [(.121,.194,.018),(.551,.197,.021),(.605,.201,.019),(.724,.159,.026),(.989,.174,.017),(1.045,.185,.022),(1.151,.119,.024),(1.45,.155,.014),(1.487,.159,.017),(1.600,.116,.019)]:
            h.cyl('Rim / cast clamp ring',(0,0,z),r,th,edge,n=56,w=.0027)
            h.torus('Rim / dark seal line',(0,0,z-th*.5),r-.0045,.0026,black,n=56)
            if z in (.605,1.045,1.487):
                for j in range(7):
                    angle=tau*(j+.11)/7
                    h.cyl('Rim / raised captive hex',(r*.913*cos(angle),r*.913*sin(angle),z+th*.5+.0025),.0056,.005,steel,n=6,w=.0005)
        for z in (.267,.38,.808,1.27):
            h.box('Inspection luggage / bolted receiver',(-.155,-.073,z),(.036,.040,.063),gun,.0025,rot=.48)
            h.cyl('Inspection / bulkhead hex',(-.174,-.091,z),.015,.016,brass,'X',8,.0011)
        for q in range(2):
            t=.397+q*.604
            h.sweep('Machine / browning copper blend',[(.10,-.11,t+.04),(.148,-.167,t+.012),(.137,-.193,t-.032),(.086,-.202,t-.16),(.023,-.171,t-.178)],
                    .009,oxide,12,10)
            h.cyl('Machine / bottom tube seat',(.023,-.172,t-.178),.016,.014,brass,'Y',12,.0007)
        h.cyl('Top / tap seal',(0,0,1.622),.077,.041,gun,n=36,w=.0018)
        h.cyl('Top / cap ring',(0,0,1.652),.080,.026,edge,n=42,w=.003)
        h.cyl('Top / outlet union',(.018,-.018,1.693),.033,.081,brass,n=16,w=.0022)
        h.torus('Top / union line',(.018,-.018,1.719),.034,.0034,black,n=24)
        # 正面下层多针输出分开铺在金属梁上，接头处理到可近看的程度。
        h.box('Patch strip / bolted chassis',(-.018,-.197,.346),(.172,.040,.092),gun,.0036)
        for j in range(8):
            xx=-.085+.019*j
            h.rod('Patch strip / lock collar',(xx,-.211,.365),(xx,-.240,.365),.0075,brass if j%3 else steel,12,.0013)
            h.rod('Patch strip / cable boot',(xx,-.234,.365),(xx,-.265,.365),.0067,charcoal,14,.0012)
        for z in (.308,.391):
            for xx in (-.090,.058):h.screw((xx,-.217,z),.0031,'Y',steel,slotted=True)
    ctx.update()
    assert plant.location.z==0
    h.sweep('Machine / upper bellows',
            [(x+.018,y-.018,1.715),(x+.018,y-.018,1.781),(x+.004,y-.038,1.855),
             (x-.052,y-.121,1.905),(x-.094,y-.177,1.972),(x-.095,y-.215,2.104),
             (x-.078,y-.263,2.285),(x-.065,y-.365,2.431)],.032,charcoal,20,8,.026,.088)
    h.rod('Late duct / ceiling gland',(x-.065,y-.365,2.419),(x-.065,y-.365,2.53),.039,edge,18,.002)
    h.cyl('Late duct / ceiling flange',(x-.065,y-.365,2.524),.061,.025,gun,n=32,w=.002)
    ctx.note(BOOK,'按 pp.59/61 的室内概念和机械设定，新增了三段铸壳鼓仓、收口法兰、成组线端插座、上翻的风管和压圈。', '器械真实外形与拼装参考画面，工程截面与内部布置为原创设计。')

    # 落到床上的八股线从接头起布，布面相交通过每段采样控制。
    ctx.use('Landscape | layered bundles across bedding')
    max_ymin=.98
    zcache={}
    def bedroute(pts,r,mat0,i):
        center=h.catmull(pts,17)
        cooked=[];previous=None
        for j,p in enumerate(center):
            inset=bedding(p.x,p.y)
            z=p.z if inset is None else max(p.z,inset+r+.0023)
            cooked.append(V((p.x,p.y,z)))
        return h.sweep('Inventory cable %02d / seated across mattress'%i,cooked,r,mat0,12,0)
    for j in range(8):
        x0=x-.085+.019*j;y0=y-.259;rad=.0038+.0008*(j%3)
        zyg=.425+.011*(j%4)
        series=[(x0,y0,.365),(x0,y0-.071,.365),(1.769+.003*j,.391-.007*j,.454+.005*j),
                (1.72+.012*j,.246-.012*j,zyg),(1.68+.015*j,-.011-.017*j,zyg),
                (1.72+.016*j,-.194-.028*j,zyg),
                (1.77+.014*j,-.405-.022*j,zyg),
                (1.825+.009*j,-.590-.030*j,.423),
                (1.940+.007*j,-.680-.031*j,.394),(2.006+.004*j,-.725-.035*j,.271)]
        bedroute(series,rad,[black,charcoal,black,charcoal][j%4],j+1)
    # 两根较粗的独立软线松弛在床脚，末端停泊在低位插座。
    lowz=.166;x0=1.920
    h.box('Lower equipment / docking strip',(x0,.321,.153),(.349,.077,.104),gun,.004)
    for i,(stx,rad) in enumerate([(1.20,.012),(1.33,.009)]):
        z=lowz+.019*i
        sx=1.765+i*.089
        h.rod('Docking strip / shrouded jack',(sx,.269,z),(sx,.295,z),rad*1.35,edge,12,.0012)
        series=[(sx,.272,z),(sx,.223,.208),(sx-.010,.125,.371),
                (stx+.111,.065,.430+i*.018),(stx,-.168,.428+i*.021),
                (stx+.033,-.475,.433+i*.017),(stx+.181,-.569,.418+i*.020),
                (stx+.277,-.679,.416+i*.028),(1.939,-.792-.106*i,.412),
                (2.025,-.820-.106*i,.299)]
        bedroute(series,rad,charcoal,i+11)
    # 保留人工可走的中央带，线飘越的方向改到窗玻璃和床外沿。
    ctx.use('Landscape | window wire silhouette & anchors')
    def wall_fix(y,z):
        h.box('Sash rope / steel support saddle',(2.017,y,z),(.047,.028,.024),gun,.0017)
        h.rod('Sash rope / retaining pin',(1.950,y,z),(2.022,y,z),.0056,steel,10,.0007)
    # 下部汇流排连接到机座与墙，不把连接头悬在玻璃旁边。
    h.box('Lower cable rail / raised steel angle',(1.973,.672,.656),(.032,.380,.055),gun,.0028)
    h.rod('Lower cable rail / brace',(1.986,.558,.658),(1.902,.712,.081),.010,steel,12,.001)
    h.box('Wall-side decoder / mount',(2.032,1.653,.798),(.054,.219,.143),gun,.006)
    h.box('Wall-side decoder / numbered connector face',(1.997,1.653,.802),(.018,.209,.126),edge,.0017)
    for j in range(10):
        start_y=-.055+.229*j
        p=(1.976,start_y,2.266+.008*cos(j))
        wall_fix(start_y,p[2])
        if j in (0,1,2,7,8,9):
            A=(1.958,.485+.039*j,.649+.022*(j%3))
            mid=(1.997,.54+.056*j,1.584+.027*j)
            ps=[p,(1.964,start_y+.047,2.084),(1.938,start_y+.102,1.868),
               mid,(1.962,.515+.042*j,.961),A]
        else:
            A=(1.911,1.593+.041*(j-3),.758+.035*(j%2))
            ps=[p,(1.969,start_y-.081,2.085),(1.952,start_y-.209,1.906),
                (1.954,1.195+.042*j,1.789),(1.950,1.650+.045*(j-3),1.292),A]
        rad=.0034+.00106*(j%4)
        # 金属锁口沿实际末端切线落在组装板上。
        near=V(ps[-2]); dest=V(A)
        toward=(near-dest).normalized()
        h.rod('Sightline cable / termination collar',dest-toward*.007,dest+toward*.019,rad*1.47,brass if j%3==0 else steel,12,.0008)
        if j in (3,4,5,6):
            h.rod('Window decoder / elbow',dest,(1.994,dest.y,dest.z),rad*1.21,gun,12,.0008)
        h.sweep('Window / hanging active conductors %02d'%(j+1),ps,rad,[charcoal,black,black,gun][j%4],10,12)
    for i in range(3):
        # 后一层深度略异，窗线上不共面。大曲线拉向同一个墙端的锁点。
        q=.115+.073*i
        a=(1.953,-.077,2.105-.058*i)
        b=(1.950,2.146,2.132-.032*i)
        wall_fix(a[1],a[2]);wall_fix(b[1],b[2])
        ps=[a,(1.899,.218,2.001-.070*i),(1.902,.647,1.792-.139*i),
            (1.919,1.096,1.715-.116*i),(1.924,1.570,1.850-.082*i),b]
        h.sweep('Window / catenary %02d'%(i+1),ps,.0074-.00072*i,black,12,14)
    # 两束线在互不绊脚的床沿和机架边，不把场景抽样过道当成设备托盘。
    for j in range(7):
        r=.0045+.00056*(j%3);z=r+.002
        y1=-1.383+.083*j
        xx=1.062+.027*j
        route=[(1.275+.030*j,.426,.078),(1.223+.018*j,.287,z+.015),
               (xx,.114,z),(xx+.015*cos(j*1.4),-.213,z),
               (xx+.021,-.515,z),(xx+.057,-.884,z),(1.208+.017*j,y1,z),
               (1.389+.042*j,y1-.038,z)]
        h.sweep('Bedside / routed floor conductors %02d'%(j+1),route,r,[black,charcoal,gun][j%3],10,16)
    for j in range(4):
        yy=-.173-.284*j
        h.box('Bedside loom / flush cleat',(1.163,yy,.016),(.176,.024,.017),gun,.0019)
        for xx in (1.085,1.238):h.screw((xx,yy,.025),.0035,'Z',steel)
    # 动画室外也能看到缆线离开窗边；重建的是边缘引出束，不穿视野中央的玻璃。
    ctx.use('Landscape | exterior edge feed-through')
    h.box('Outside / split egress plate',(2.221,2.153,1.182),(.027,.073,.217),gun,.003)
    h.box('Inside / armored egress cover',(2.038,2.153,1.182),(.045,.069,.217),gun,.0032)
    for j in range(4):
        z=1.106+.045*j
        h.rod('Egress / weatherproof cable gland',(2.222,2.150,z),(2.265,2.150,z),.015,edge,12,.0015)
        h.rod('Egress / indoor strain relief',(1.984,2.151,z),(2.023,2.151,z),.011,black,14,.0013)
        h.sweep('Outside / bowed egress trunk %02d'%(j+1),[(2.259,2.150,z),(2.324,2.158,z),
            (2.492,2.244+.013*j,z-.130),(2.732,2.491+.052*j,z-.183),(3.085,2.688+.057*j,z-.196),
            (3.821,2.642+.059*j,z-.127),(4.524,2.753+.033*j,z-.027),
            (5.161,2.813+.025*j,1.025+.032*j)],.0064+.0011*(j%2),black,12,11)
        h.sweep('Egress / indoor wall hop %02d'%(j+1),[(1.990,2.152,z),(1.943,2.150,z-.006),(1.919,2.128,z-.091),
            (1.909,2.073,z-.194),(1.902,1.994,.838+.028*j),(1.900,1.737-.043*j,.804)],.0067,charcoal,10,9)
    for z in (1.096,1.135):
        h.torus('Outdoor / cable lasher',(5.200,2.826,z),.099,.007,steel,n=24,s=8)
    ctx.note('https://yamaki-nyx.hatenablog.com/entry/2018/07/03/225753','室外往屋里看到窗边成束引出线，增加边缘压盖和窗外喂线。','出线形式依据取景推断；可动窗扇与玻璃保留，不把线穿过可见玻璃。')
    # 床边的地面槽按实际步行带留出空间，比精修旧版不再留着一段整齐的维修桌面。
    for ob in list(ctx.scene.objects):
        if ob.type=='EMPTY' and (ob.name.startswith(('NAVI  /  opened service manual','Reference  /  network','Reference  /  controller','Memory  /  SIMM','Cedar  /  pencil')) and ob.location.z<.079):
            ctx.drop(ob)
    ctx.use('Landscape | additional drift beside clear aisle')
    mats=[black,charcoal,black,gun,black]
    for j,yc in enumerate((-.744,.316)):
        h.box('Late sidebox / cast portable bus',(.815,yc,.032),(.143,.088,.061),gun,.005)
        h.box('Late sidebox / recessed connector bar',(.815,yc+(.045 if j==0 else -.045),.031),(.127,.008,.038),shell,.0015)
        for xi in (.759,.872):h.screw((xi,yc,.063),.0031,'Z',edge)
    for j in range(5):
        rr=.0043+(j%3)*.00073;xj=.774+j*.0202
        h.rod('Late extension / front seating ring',(xj,-.697,.033),(xj,-.674,.033),rr*1.54,edge,16,.0010)
        h.rod('Late extension / rear seating ring',(xj,.270,.032),(xj,.248,.032),rr*1.54,edge,16,.0010)
        cord=[(xj,-.674,.033),(xj,-.650,.028),(xj+.003,-.620,.016)]
        for i in range(13):
            t=i/12
            cord.append((xj+.021*sin(pi*t)*sin(5.1*t+.45)+.0043*sin(pi*t)*sin(j*.9),
                        -.571+t*.721-.0028*j,rr+.00065))
        cord.extend([(xj-.003,.194,.012),(xj,.223,.028),(xj,.249,.032)])
        h.sweep('Late drift / floor patch lead %02d'%(j+1),cord,rr,mats[j],12,6)
    ctx.note(WIDE,'把中央摊开的本子和维修手工具收掉；五股短线连接床边的低位分线盒，靠右而不占通行带。',
             '画面线团形态为参考；这段可走、可检查的走线是重建时做的替代。')
    ctx.use('Landscape | window wire silhouette & anchors')
    ctx.note(KONAKA,'拆分前束、窗前下垂线和床边低位线组。窗前沿只加装夹持件和拉索，不贴绘动画参考。',
             '动画线团更拥堵；模型将阻碍通行的悬垂移向床与窗，中央仍可步行。')
    ctx.note(BANDAI,'依据第12话，设备层伸到床边而非限制于原工作台。底层机器组仍是同一个房间。')
    ctx.view('Alice at the entry',(-.342,-2.174,1.553),(.38,1.12,.94),20.9,primary=True)
    ctx.view('Looking across the low bed',(.068,-1.067,1.553),(1.67,.39,.945),27.4,1.94,8)
    ctx.view('The machine against the sash',(.54,-.272,1.514),(1.827,.885,1.134),41.7,1.73,8)
    ctx.update()
