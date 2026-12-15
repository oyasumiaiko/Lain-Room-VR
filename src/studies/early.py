"""Layer 02 初装 NAVI：独立布置和原创自发光图形。"""
import math,bpy
from mathutils import Vector as V, Matrix
import numpy as np
EP='https://serial-experiments-lain.com/layer/layer_2.php'
SRC='https://lainru.org/storage/gallery/Screenshots/'
WIDE=SRC+'layer_02_00055.jpg'
NAVI=SRC+'layer_02_00059.jpg'
LOGIN=SRC+'layer_02_00060.jpg'
CLOSE=SRC+'layer_03_00041.jpg'
TOYS=SRC+'layer_02_00051.jpg'
BOOK='https://www.fukkan.com/fk/CartSearchDetail?i_no=68321439'
A8='https://lainarchive.com/books/inside-restore/pages/0223.jpg'
A9='https://lainarchive.com/books/inside-restore/pages/0224.jpg'
WINDOW_DY=-1.322
def plan_window(ctx):
    # 将原可开窗组件整体移动到 A9 的床边；重新计算窗洞两侧墙段而不是拿窗盖住墙。
    ctx.use('Layer 02 • positioned A9 window assembly')
    C=ctx.base.collection.children
    for o in C['01  •  Apartment | joinery & boards'].objects:
        n=o.name
        if n.startswith('Window embrasure'):
            k=int(n.rsplit(' ',1)[-1]); p=ctx.clone(o,descendants=False)
            if k<2:
                lo,hi=(-2.44,-.07) if k==0 else (2.136,2.44)
                zl,zh=(lo,hi+WINDOW_DY) if k==0 else (lo+WINDOW_DY,hi)
                p.location.y=(zl+zh)*.5;p.scale.y*=((zh-zl)/(hi-lo))
            else:p.location.y+=WINDOW_DY
        elif o.location.x>1.8 and .85<o.location.z<2.5 and -.20 < o.location.y < 2.27 and not n.startswith(('Folding wardrobe','Closet lining')):
            ctx.clone(o,descendants=False).location.y+=WINDOW_DY
    for o in C['33  •  Window | sliding hardware & weather'].objects:
        if not o.name.startswith(('Wet glazing','Glazing streak')):
            ctx.clone(o,descendants=False).location.y+=WINDOW_DY
    ctx.update()
def art(h):
    y,x=np.mgrid[-1.:1:576j,-1.:1:768j].astype(np.float32)
    r=np.hypot(x-.23,y+.17); ga=np.exp(-((x-.15)**2*2.64+(y+.14)**2*3.54))
    im=np.ones((576,768,4),dtype=np.float32)
    im[:,:,0]=.005+.009*ga; im[:,:,1]=.011+.030*ga; im[:,:,2]=.027+.133*ga
    t=(np.maximum(0,1-abs(r-.43)*60)+np.maximum(0,1-abs(r-.53)*105))*.055
    for j in range(13):
        a=j*math.tau/13
        t+=.06*np.exp(-((x-.23-.53*math.cos(a))**2+(y+.17-.53*math.sin(a))**2)*2200)
    t+=.075*(np.exp(-((y+.55)**2)*12500)+np.exp(-((x+.835)**2)*12000))
    im[:,:,1]+=.45*t; im[:,:,2]+=.84*t
    im[:,:,:3]*=((1-np.clip((x*x+y*y)*.26,0,.51))*(1-.13*np.cos(np.arange(576)[:,None]*math.tau/3)))[:,:,None]
    a=bpy.data.images.new('02 / Original indigo login graphic',768,576,alpha=False,float_buffer=True)
    a.pixels.foreach_set(im.flatten());a.pack()
    m=h.mat('02 / login picture tube','101933',.24,coat=.32)
    n=m.node_tree.nodes.new('ShaderNodeTexImage');n.image=a
    b=m.node_tree.nodes['Principled BSDF'];m.node_tree.links.new(n.outputs['Color'],b.inputs['Emission Color'])
    b.inputs['Emission Strength'].default_value=4.3
    return m
def label(ctx,name,word,p,m,k):
    h=ctx.h
    c=bpy.data.curves.new(name,'FONT');c.body=word;c.size=k;c.align_x='CENTER';c.align_y='CENTER';c.materials.append(m)
    o=h.put(name,c,p,(math.pi/2,0,0));ctx.update()
    mm=bpy.data.meshes.new_from_object(o.evaluated_get(bpy.context.evaluated_depsgraph_get()))
    h.put(name+' / screen ink',mm,p,(math.pi/2,0,0))
    bpy.data.objects.remove(o,do_unlink=True);bpy.data.curves.remove(c)
def apply(ctx):
    h=ctx.h; mat=ctx.material
    for k in ('10 ','11 ','12 ','13 ','14 ','20 ','20R ','21 ','21R ','22 ','23 ','27 ','31 ','40 ','43 ','43R ','46 ','47 ','48 ','49 ','V2  •'):
        ctx.drop_collection(k)
    for c in tuple(ctx.scene.collection.children):
        n=str(c.get('Derived from',''))
        if n.startswith('01 '):
            ctx.drop([o for o in c.objects if o.name.startswith(('Folding wardrobe','Louver  /','Wardrobe  /','Knob foot','Porcelain handle','Transom','Closet lining','Ceiling medallion','Light fixture','Opal glass','Switch pull','Switch toggle'))])
    ctx.drop('Portable  /  book computer')
    ctx.drop_where(lambda o:o.name.startswith(('Beads  /  rain','Rain  /  rain streak','Rain trail','Wet glazing / gravity streaks')))
    for p in ('School  /  satchel','Nightstand','Shoe shelf  /  low return','Clippings','Hanging calendar'):
        if p in ctx.scene.objects:ctx.drop(p)
    plan_window(ctx)
    ctx.use('Layer 02 • louvered wall and tiled ceiling')
    dab=h.mat('02 / bone enamel over wardrobe wood','d9d4bc',.53,coat=.08,micro=770,grit=.18,noise=5)
    trim=mat('White enamel trim'); brass=mat('Brass ferrules'); nickel=mat('Nickel'); dark=mat('Recesses')
    for j in range(7):
        pitch=3.918/7
        x=-1.981+(j+.5)*pitch
        with h.group('02 / Folding closet leaf',(x,2.320,0)) as leaf:
            leaf.scale.x=pitch/.653
            h.box('Closet rear channel',(0,.049,1.166),(.644,.015,2.201),dark,.003)
            for s in (-1,1):h.box('Painted upright',(s*.299,0,1.157),(.052,.058,2.229),dab,.0021)
            for z,k in ((.095,.111),(1.068,.104),(2.221,.112)):
                h.box('Wardrobe rail / tenoned end',(0,-.001,z),(.545,.057,k),dab,.0022)
            for lo,hi,n in ((.151,1.016,15),(1.128,2.160,18)):
                for i in range(n):
                    z=lo+(i+.5)*(hi-lo)/n
                    h.box('Blind slat', (0,.010,z),(.549,.026,.052),dab,.0018,rot=(-.55,0,0))
            if j%2:
                h.cyl('Knob foot',(-.243,-.039,1.023),.017,.018,nickel,'Y',24,.001)
                h.sphere('Round wardrobe pull',(-.243,-.054,1.023),.018,trim,n=20,st=14)
            for z in (.233,1.150,2.091):
                h.cyl('Closet knuckle hinge',(.325,.000,z),.0046,.048,brass,n=14,w=.0008)
    h.box('Above wardrobe / lintel',(0,2.326,2.382),(4.085,.142,.180),trim,.003)
    h.box('Above wardrobe / rounded stop',(0,2.247,2.291),(4.064,.023,.029),dab,.003)
    tiles=[h.mat('02 / perforated ceiling tile '+str(j),'d0cec4' if j else 'ddd8ca',.81,micro=633,grit=.33,noise=7) for j in range(2)]
    dx,dy=4.110/7,4.860/8
    for i in range(7):
        for j in range(8):
            x=-2.055+(i+.5)*dx; y=-2.43+(j+.5)*dy
            h.box('Ceiling fibre tile',(x,y,2.533),(dx-.004,dy-.004,.012),tiles[int((i*13+j*7)%13<3)],.00075)
    desk_set=ctx.use('Layer 02 • writing desk and first NAVI')
    wood=mat('Desk  /  oiled walnut'); edge=mat('Trim  /  stained birch')
    with h.group('02 / Four drawer wooden writing desk',(.59,1.969,0)):
        h.box('Wood worktop / period plain profile',(0,0,.727),(1.382,.666,.044),wood,.008,grain=(1.3,1.16))
        h.box('Wood end / knee bay',(-.651,.012,.352),(.055,.603,.700),edge,.006,grain=(.84,1.16))
        h.box('Drawer pedestal',(.453,.020,.352),(.427,.574,.699),edge,.006,grain=(.88,1.15))
        h.box('Knee apron',(-.191,-.303,.671),(.862,.039,.065),wood,.003,grain=(-.83,1.13))
        h.box('Drawer pedestal footing',(.453,-.043,.026),(.412,.542,.052),edge,.0025)
        for j in range(4):
            z=.145+j*.151
            h.box('Drawer / solid edge',(.454,-.302,z),(.408,.033,.139),wood,.004,grain=(-.77,1.38))
            for x in (.405,.503):h.rod('Drawer pull foot',(x,-.321,z),(x,-.341,z),.0064,brass,16,.0010)
            h.rod('Pull/ dark brass',(.403,-.341,z),(.505,-.341,z),.0051,brass,18,.0013)
    chair=ctx.clone('Operator  /  swivel chair',location=(.109,1.223,0),rotation=-.202)
    green=h.mat('02 / office chair olive dark fabric','343628',.73,sheen=.29,micro=865,grit=.24)
    for c in chair.children_recursive:
        if c.type=='MESH' and 'Sewn  /  panel' in c.name:ctx.local_material(c,green)
    key=ctx.clone('Japanese JIS  /  keyboard',location=(.57,1.762,.7506),rotation=-.022)
    mouse=ctx.clone('Three-button mouse',location=(1.035,1.762,.7511),rotation=-.108)
    model_navi(ctx,key,mouse)
    # 以已绘制的书桌为枢轴，转过去贴东墙。桌上物件、坐椅和线缆随同完整变换。
    move=Matrix.Rotation(-math.pi/2,3,'Z')
    origin=V((1.692,1.561,0))-move@V((.59,1.969,0))
    roots=[o for o in desk_set.objects if o.parent is None]
    frame=h.put('02 / East wall desk row',None,origin,-math.pi/2)
    for o in roots:o.parent=frame
    ctx.update()
    domestic(ctx)
    ctx.note(A8,'依据原版决定稿 A8 重排靠窗书桌、满墙百叶柜和方块状的天花。')
    ctx.note(A9,'依据原版决定稿 A9，床垫平行窗墙且落地；把窗洞和窗台移到床侧，摆一排低位玩偶，早期桌面朝向室内。','原画没有标注米尺；尺寸与不可见端口的细节按常见尺度重建。')
    ctx.note(EP,'选在新 NAVI 送达、安装时，而不是完整改造后的卧室。')
    ctx.note(WIDE,'保持大片可见的木地板，增加满墙米白百叶柜与方格天花、深棕抽屉桌和开箱配件。')
    ctx.note(NAVI,'薄方屏、左右斜边深色组件、后部散热罩与顶部绿色标记按所见轮廓分体建模。','内部结构与背面端口未在剧照中显示，均为合理推断。')
    ctx.note(CLOSE,'第 3 集近景补充两侧深色斜罩形状，不引入第 3 集之后的大量设备。')
    ctx.note(LOGIN,'画面以深靛蓝、青色登录字为参考，数学绘图加原创文字布局；没有从剧照采样。')
    ctx.note(TOYS,'贴近此前冷蓝窗的剪影，玩偶分组坐实窗台，保留白长耳、棕熊和小灰件。')
    ctx.note(BOOK,'参照官方图册第 3 集章节之前的分件插图了解颜色与材料；本场景不采用插画中的大批拆机零件。')
    ctx.view('01 · newly installed',(-1.197,-2.092,1.553),(.667,1.324,.941),22.0,primary=True)
    ctx.view('02 · authorize user',(.848,1.096,1.193),(1.691,1.574,.959),30.5,1.024,9.5)

def model_navi(ctx,key,mouse):
    h=ctx.h;mat=ctx.material
    nickel=mat('Nickel');steel=mat('Satin aluminum');brass=mat('Brass ferrules')
    dark=mat('Recesses');anth=mat('Enamel  /  anthracite');wire=mat('Cable  /  charcoal')
    ivory=mat('ABS  /  oxidized bone')
    shell=h.mat('02 / new NAVI silver ivory shell','c5ccca',.35,coat=.14,micro=790,grit=.2,noise=6)
    rim=h.mat('02 / oxidized magnesium back','97a5a6',.43,coat=.08,micro=875,noise=4)
    cloth=h.mat('02 / wedge insert · perforated fabric','202d30',.74,sheen=.31,micro=1700,noise=10)
    badge=h.mat('02 / green glass repair badge','4c734b',.32,coat=.32,micro=1020,noise=8)
    glyph=h.mat('02 / screen ink blue-green','4af8e1',.42,emit=1.14)
    ltag=h.mat('02 / screen ink subdued teal','68bcc4',.53,emit=.54)
    glass=art(h)
    with h.group('02 / NAVI first installation · slab + wings',(.595,1.990,.749),-.018) as root:
        h.box('NAVI stand / low cast plinth',(0,.055,.015),(.414,.255,.030),rim,.008)
        h.box('NAVI stand / articulated neck',(0,.038,.064),(.223,.123,.074),steel,.009)
        h.shell('NAVI / shell with real viewport opening',[(-.015,.452,.317,.009,.265),(-.032,.468,.331,.010,.265),
                 (-.035,.478,.349,.012,.265),(-.035,.519,.391,.019,.265),
                 (-.020,.548,.414,.025,.265),(.136,.516,.390,.017,.262),(.153,.484,.362,.014,.254)],shell,10)
        h.box('NAVI / recessed backplane',(0,.160,.254),(.477,.018,.357),rim,.010)
        h.shell('NAVI / graphite aperture mask',[(-.023,.447,.313,.008,.265),(-.019,.457,.319,.009,.265),(.001,.449,.314,.009,.265)],dark,9)
        def panel(u,v):
            x=u*2-1;y=v*2-1
            return (.224*x*(1-.020*y**8),-.0187+.0019*(x*x+y*y)/2,.265+.155*y*(1-.020*x**8))
        h.grid('Slightly convex screen glass / made graphic',(0,0,0),56,46,panel,glass,flip=True)
        for x in (-.239,.239):
            for z in (.084,.439):
                h.cyl('Case ferrule',(x,-.038,z),.0072,.0073,rim,'Y',22,.0010)
                h.screw((x,-.042,z),.00345,'Y',nickel,True)
        for j in range(5):h.box('Gray recessed membrane button',(j*.028-.024,-.036,.089),(.019,.006,.011),ivory,.0022)
        h.sphere('Power lamp',(.197,-.041,.087),(.0040,.0030,.0040),glyph,n=18)
        label(ctx,'Logon title','Authorize User',(0,-.02025,.254),glyph,.037)
        label(ctx,'Logon subtitle','WELCOME',(0,-.02013,.206),ltag,.0128)
        label(ctx,'Logon signature','COPLAND OS  /  ENTERPRISE',(0,-.02025,.162),ltag,.0126)
        label(ctx,'Logon kernel','KERNEL  /  USER 01',(.093,-.02027,.346),ltag,.0108)
        for r in (.038,.026):
            h.torus('Eye / registration phosphor',(0,-.0203,.341),r,.0020,glyph,'Y',52,8)
        h.cyl('Eye / enclosed bright dot',(0,-.021,.341),.0079,.0019,glyph,'Y',28)
        for s in (-1,1):
            h.sweep('Eye / flanking stroke',[(s*(.045+.020*math.sin(math.pi*i/18)),-.0204,.340+.077*(.5-i/18)) for i in range(19)],.0019,glyph,9,0)
        for s in (-1,1):
            cx=s*.316
            a=[(cx-s*.043,-.011,.050),(cx+s*.055,.001,.072),(cx+s*.054,-.001,.362),(cx-s*.048,-.028,.413)]
            v=[(x,y+dy,z) for dy in (0,.116) for x,y,z in a]
            f=[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]
            wing=h.put('Side wedge / cast enclosure',h.mesh('Cast wedge profile',v,f,shell),(0,0,0));h.bevel(wing,.006,4)
            g=[(cx-s*.033,-.016,.080),(cx+s*.045,-.003,.092),(cx+s*.045,-.013,.346),(cx-s*.038,-.031,.382)]
            gg=h.put('Side wedge / separate dark textile inset',h.mesh('Screen textile trapezoid',g,[(0,1,2,3)],cloth),(0,0,0))
            so=gg.modifiers.new('woven membrane','SOLIDIFY');so.thickness=.0011;so.offset=-1
            for j in range(13):
                z=.103+j*.0196
                h.rod('Side wedge / anodized guard rail',(cx-s*.028,-.023,z),(cx+s*.031,-.015,z),.00076,anth,7)
            h.cyl('Wedge countersunk fixing',(cx,-.027,.070),.0047,.0028,nickel,'Y',19,.0005)
        for j in range(4):
            z=.079+j*.088
            h.box('Rear separate controller module',(.052,.236,z),(.341,.129,.086),rim,.004)
            h.box('External spring clip',(.058,.306,z),(.312,.008,.061),steel,.002)
            for k in range(12):
                h.box('Rear punched inlet slot',(-.074+k*.0236,.311,z),(.005,.0044,.047),dark,.0008)
            for s in (-1,1):h.screw((.052+s*.148,.317,z-.019),.0034,'-Y',nickel,True)
        h.box('Top daughterboard carrier',(-.020,.153,.494),(.115,.017,.097),rim,.009)
        h.box('Top green signal tile',(-.020,.141,.494),(.090,.008,.064),badge,.007)
        for s in (-1,1):
            h.sweep('Upper green enamel trace',[(s*.012-.020,.135,.473),(s*.025-.020,.135,.482),(s*.025-.020,.135,.506),(s*.012-.020,.135,.515)],.0011,brass,7,2)
        h.torus('Upper enamel eye',(-.020,.133,.494),.012,.0012,anth,'Y',26,7)
        h.cyl('Antenna / linear runner',(-.02,.152,.622),.0038,.175,rim,n=14,w=.00055)
        for x in (.062,.093):h.rod('Offset shell pull tabs',(x,.164,.459),(x,.163,.493),.0026,nickel,12)
        for x in (.071,.315):
            h.box('Input jack surround',(x,-.066,.047),(.035,.021,.026),anth,.0024)
            h.cyl('Input jack sleeve',(x,-.080,.047),.011,.013,steel,'Y',24,.001)
    ctx.update()
    for o,a,b in ((key,(.026,.098,.023),(.071,-.088,.047)),(mouse,(0,.067,.012),(.315,-.088,.047))):
        p=o.matrix_world@V(a); q=root.matrix_world@V(b)
        if o==key:
            seq=[p,p+V((0,.017,-.006)),(p.x-.016,p.y+.029,.758),(q.x+.021,q.y-.047,.758),(q.x,q.y-.018,q.z-.009),q]
        else:
            seq=[p,p+V((0,.021,0)),(p.x+.017,p.y+.050,.757),(q.x+.036,q.y-.082,.758),(q.x,q.y-.026,q.z-.006),q]
        h.sweep('Seated early input lead',seq,.0028,wire,12,6)
        h.rod('Molded keyboard plug relief',q-V((0,.017,0)),q,.0052,anth,16,.0013)

def domestic(ctx):
    h=ctx.h;mat=ctx.material
    ctx.use('Layer 02 • unboxing and original bedroom')
    # 原布纹仍是可编辑的物理材料；米黄被子和制服均只在此版本出现。
    quilt=h.scanned('02 / quilt · muted yellowed flax','rough_linen','aba175',.755,.60,.45,sheen=.21,magnitude=1.22)
    lining=h.scanned('02 / quilt reverse · light oat','rough_linen','c5b58e',.776,.55,.38,sheen=.17,magnitude=1.13)
    sm=h.mat('02 / sailor uniform gabardine','252b39',.735,sheen=.34,micro=1505,grit=.19,noise=14)
    braid=h.mat('02 / uniform edge tape','8b8b85',.82,sheen=.28,micro=800)
    bed=ctx.clone('Low bed  /  frame',location=(1.255,-.811,-.191))
    for o in tuple(bed.children):
        n=o.name.split(' · ',1)[-1]
        if n.startswith(('Foot','Headboard','Side board','End board','Slat')) or (o.location.y<-.985 and n.startswith(('M •','Slot','Cross'))):
            ctx.drop(o)
    for o in bed.children_recursive:
        if o.type!='MESH':continue
        if any(k in o.name for k in ('Duvet  /  drape','Blanket  /  rolled turnback','Edge  /  overlock','Duvet / low contrast')):
            ctx.local_material(o,quilt)
            if len(o.material_slots)>1:ctx.local_material(o,lining,1)
    ctx.update()
    dg=bpy.context.evaluated_depsgraph_get()
    quilt_obj=next(o for o in bed.children if 'Duvet  /  drape' in o.name)
    qo=quilt_obj.evaluated_get(dg);inv=qo.matrix_world.inverted();down=inv.to_3x3()@V((0,0,-1))
    def height(x,y):
        hit,p,no,j=qo.ray_cast(inv@V((x,y,.938)),down,distance=1.1)
        return (qo.matrix_world@p).z if hit else .406
    c=(1.223,-.570)
    q=.168
    def drape(u,v):
        x=(u-.5)*.318; y=(v-.5)*.288
        x+=.018*(v-.5)
        xx=c[0]+math.cos(q)*x-math.sin(q)*y; yy=c[1]+math.sin(q)*x+math.cos(q)*y
        z=.011+.007*math.sin(10*v+2*u)**2+.0045*math.sin(20*u+3*v)
        z+=.013*math.exp(-((v-.33-u*.13)/.11)**2)
        return (xx,yy,height(xx,yy)+z)
    def cloth(name,fn,mat,nj=30):
        a=h.grid(name,(0,0,0),35,nj,fn,mat)
        a.modifiers.new('Woven edge thickness','SOLIDIFY').thickness=.0036
        return a
    cloth('Folded dark school uniform / hand placed',drape,sm)
    for v in (.036,.081):
        h.sweep('Sailor uniform cotton braid',[drape(j/51,v) for j in range(52)],.0008,braid,7,0)
    # 整束的袖子有印迹和内折，留一层空隙，不把衣服画在被面上。
    for s in (-1,1):
        def sleeve(u,v):
            x,y,z=drape(.39+u*.22+.15*s+(v-.5)*s*.24,.35+.52*v)
            return (x,y,z+.009+.008*math.sin(math.pi*v))
        cloth('Folded sleeve turning back',sleeve,sm)
    felt=h.mat('02 / quiet bedside plush umber','615143',.85,sheen=.38,micro=1540,grit=.28,noise=7)
    felt1=h.mat('02 / plush goat lining','a19683',.86,sheen=.24,micro=950)
    iris=mat('Glass bead')
    x,y=1.512,.031
    with h.group('02 / Little plush by the bed',(x,y,height(x,y)-.003),.09):
        h.sphere('Cotton body',(0,0,.066),(.047,.052,.063),felt,warp=.04,n=30,st=23)
        h.sphere('Cotton head',(0,-.010,.138),(.056,.051,.053),felt,warp=.05,n=32,st=22)
        h.sphere('Cotton muzzle',(0,-.055,.126),(.032,.023,.022),felt1,n=25)
        for s in (-1,1):
            h.sphere('Long padded ear',(s*.037,.009,.195),(.017,.019,.048),felt,(0,s*.39,s*.15),n=26,st=20)
            h.sphere('Limb / lower cloth bend',(s*.040,-.022,.029),(.029,.043,.026),felt,warp=.037,n=22,st=16)
            h.sphere('Black seed eye',(s*.021,-.053,.150),.0061,iris,n=16)
    # 窗台的小群坐姿保持原建模网格，按剧照移动而不改其它版本。
    for i,p in enumerate(('05  •  Cinnamon','02  •  Little bear','03  •  Mugi','04  •  Panda','01  •  Taro')):
        if p not in ctx.base.objects:continue
        src=ctx.obj(p)
        yy=[.31,.542,.816,1.238,1.462][i]; xx=[1.976,1.963,1.944,1.985,1.974][i]
        ctx.clone(src,location=(xx,yy+WINDOW_DY,src.location.z),rotation=(-.04,.055,[-1.44,-1.47,-1.43,-1.22,-1.49][i]))
    for i,(yy,scale,ref) in enumerate([(-1.391,.58,'01  •  Taro'),(-1.110,.66,'03  •  Mugi'),(-.872,.52,'02  •  Little bear'),(-.680,.55,'04  •  Panda'),(-.445,.62,'05  •  Cinnamon')]):
        if ref not in ctx.base.objects:continue
        # Copy independently; the same stuffed model can have a second occurrence but no shared pose.
        src=ctx.obj(ref);dst=h.put('02 / floor plush family',None,(1.897,yy,.0034),-1.508+(i%3-.8)*.145)
        dst.scale=tuple(d*scale for d in src.scale)
        mp={src:dst}
        for seed in src.children_recursive:
            item=seed.copy();item.name='02 / floor plush · '+seed.name
            ctx._g['C'].objects.link(item);mp[seed]=item
        for seed,item in mp.items():
            if seed!=src:item.parent=mp.get(seed.parent,dst)
    ctx.update()
    board=h.mat('02 / packaging corrugated kraft','ad8d65',.74,sheen=.12,micro=968,grit=.26,noise=13)
    green=h.mat('02 / NAVI olive printed carton board','626956',.735,micro=837,grit=.19,noise=9)
    raw=h.mat('02 / inner raw corrugation','cfad82',.77,micro=815,grit=.25,noise=9)
    packing=h.mat('02 / Styrofoam packing','e0d7ba',.73,micro=1680,grit=.4,noise=20)
    printm=h.mat('02 / Shipping label substrate','d1c2aa',.65,micro=1260)
    quiet=mat('Recesses');brass=mat('Brass ferrules');steel=mat('Satin aluminum')
    tape=h.mat('02 / cellophane packing tape','ac986f',.36,coat=.32,noise=12)
    def carton(loc,w,d,z,rot,m):
        with h.group('02 / unpacked corrugated shipping carton',loc,rot):
            t=.006
            h.box('Carton bottom panel',(0,0,t/2),(w,d,t),raw,.0010)
            for s in (-1,1):
                h.box('Corrugated tall side',(s*(w-t)/2,0,z/2+.004),(t,d-2*t,z-.004),m,.0010)
                h.box('Corrugated end and score',(0,s*(d-t)/2,z/2+.004),(w,t,z-.004),m,.0010)
                # 正面打开的长板、后面略弯；折边与箱体各有层次。
                a=.51 if s>0 else .85
                l=d*.40
                h.box('Broadsheet open flap',(0,s*(d*.5+l*.5*math.sin(a)),z+l*.5*math.cos(a)),
                      (w-.004,t,l),m,.0016,rot=(-s*a,0,0))
                l=w*.29
                h.box('Short partly folded ear',(s*(w*.5+l*.5*math.sin(.57)),0,z+l*.5*math.cos(.57)),(t,d-2*t,l),raw,.0015,rot=(0,s*.57,0))
                h.box('Molded polystyrene end cap',(s*w*.322,0,.064),(.062,d*.642,.102),packing,.007)
            h.box('Carton cellophane closure strip',(0,-d*.501,z*.325),(.095,.0018,z*.63),tape,.0004)
            h.plate('Freight label',(w*.17,-d*.5-.0028,z*.680),(w*.29,.065),printm,'Y')
            for k in range(8):h.box('Freight ink line',(w*.092+k*.0077,-d*.5-.0032,z*.686),(.003,.001,.025),quiet)
    carton((-1.430,1.388,0),.462,.408,.470,-.115,board)
    carton((-1.062,.862,0),.416,.376,.402,.130,green)
    with h.group('02 / Removed child-era scarlet NAVI',(-1.211,.491,.001),-.295):
        red=h.mat('02 / scarlet child NAVI molded shell','92382e',.40,coat=.25,micro=850,grit=.30,noise=9)
        dull=h.mat('02 / child NAVI rub points','6f2b2a',.57,coat=.08,micro=780)
        h.box('Child NAVI / ground-standing base',(0,.003,.032),(.251,.235,.061),quiet,.008)
        pts=[(-.116,.071,.046),(-.092,.016,.332),(.092,.016,.332),(.116,.071,.046)]
        vs=[(x,y+dy,z) for dy in (-.048,.035) for x,y,z in pts]
        fs=[(3,2,1,0),(4,5,6,7)]+[(i,(i+1)%4,(i+1)%4+4,i+4) for i in range(4)]
        p=h.put('Scarlet tapered computer back',h.mesh('Scarlet slim child computer profile',vs,fs,red),(0,0,0))
        h.bevel(p,.009,3)
        h.shell('Scarlet NAVI squared aperture',[(-.023,.151,.126,.007,.225),(-.031,.161,.134,.008,.225),(-.032,.185,.162,.011,.225),(-.019,.201,.175,.013,.225)],red,8)
        darkscreen=h.mat('02 / retired NAVI aged dark glass','231e27',.181,coat=.40)
        h.box('Unpowered graphite-grey child NAVI glass',(0,-.028,.225),(.156,.012,.126),darkscreen,.010)
        for i,radius in enumerate((.083,.092,.101)):
            def p(k):
                theta=k*math.pi/45
                return (radius*math.cos(theta),.034-.172*(.051+radius*math.sin(theta)),.051+radius*math.sin(theta))
            h.sweep('Speaker semicircle / early NAVI original face',[p(j) for j in range(46)],.0035 if i==0 else .0010,quiet if i==0 else dull,8,0)
        h.box('Legacy centered audio grille',(0,.021,.076),(.034,.003,.033),quiet,.0053)
        for s in (-1,1):
            h.sweep('Child NAVI / side stand',[(s*.127,-.062,.040),(s*.131,-.049,.075),(s*.123,.027,.189),(s*.114,.036,.193)],.0041,steel,11,5)
        h.box('Red, blue capped keyboard',(0,-.128,.021),(.248,.136,.037),red,.005)
        for i in range(11):
            for j in range(4):
                ma=red if i in (0,10) and j==2 else quiet if j in (1,2) and 2<i<9 else packing
                h.box('Child NAVI low molded key',((i-5)*.0199,-.101-j*.024,.045),(.0168,.0207,.009),ma,.00154)
        for x in (-.054,.071):
            h.cyl('Legacy bronze vent fixing',(x,.014,.308),.0052,.005,brass,'Y',16,.0007)
        for i in range(4):
            h.box('Legacy top vertical vent',(-.060+i*.018,.019,.290),(.005,.004,.028),quiet,.0007)
    ctx.note(WIDE,'棕/绿开箱纸箱和红色退役终端留在靠左地面；地板不散布后期技术堆。')
    ctx.note(SRC+'layer_01_00094.jpg','第一集中特有的红色旧机、下圆弧和两侧金属支条被复原，在这里作为刚卸下的旧设备。')
