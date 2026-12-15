"""Layer 09 的环境造型：A8/A9 的住宅平面，以赛璐珞背景的块面而不是照片式磨损重建。"""
import math
from mathutils import Vector as V
from math import sin,cos,pi,tau,exp,sqrt

def shell(c):
    h=c.h
    c.use('Architecture | planes, shadows & joints')
    west=c.m('wall')
    rear=c.m('wall')
    east=c.m('wall_alt')
    ceil=c.m('ceiling')
    wood=c.m('floor')
    edge=c.m('ink')
    trim=c.m('closet')
    rail=c.m('steel')
    brass=c.m('rust')
    h.box('Under the board seams',(0,0,-.026),(4.38,5.14,.034),edge,.001)
    # 沿纵深重现很有辨识度的地板走势；不把每一条缝画成高对比黑线。
    widths=(.213,.162,.244,.188,.241,.156,.255,.204,.183,.226,.198,.241,.171,.208,.234,.197,.192,.189,.194)
    widths=[w*4.12/sum(widths) for w in widths]
    left=-2.06
    for k,w in enumerate(widths):
        split=-1.68+((k*147+74)%231)*.0167
        ends=(-2.44,split,min(2.44,split+(.97+.29*(k%3))),2.44)
        for j,(a,b) in enumerate(zip(ends,ends[1:])):
            if b-a<.035:continue
            h.box('Cedar board / narrow grain',(.5*w+left,(a+b)/2,-.009),(w-.0019,b-a-.0015,.020),wood if (k*5+j*3)%11>2 else c.m('floor_cool' if k%2 else 'floor_warm'),.00105)
        left+=w
    h.box('West plaster / broad quiet band',(-2.122,0,1.27),(.124,4.88,2.54),west)
    h.box('Header wall behind cupboard',(0,2.49,1.27),(4.12,.100,2.54),rear)
    h.box('Ceiling / charcoal lavender',(0,0,2.600),(4.37,5.21,.120),ceil)
    ay,by=-.85,1.19; az,bz=1.075,2.31
    for a,b,lo,hi in [(-2.44,ay,0,2.54),(by,2.44,0,2.54),(ay,by,0,az),(ay,by,bz,2.54)]:
        h.box('East wall / genuinely open sash',(2.129,(a+b)/2,(lo+hi)/2),(.138,b-a,hi-lo),east)
    lo,hi=-.727,.147
    for a,b,z0,z1 in [(-2.06,lo,0,2.54),(hi,2.06,0,2.54),(lo,hi,2.08,2.54)]:
        h.box('Entrance wall',((a+b)/2,-2.50,(z0+z1)/2),(b-a,.120,z1-z0),west)
    for a,b in [(-2.06,lo),(hi,2.06)]:
        h.box('Low ash base / door return',((a+b)/2,-2.427,.042),(b-a-.001,.022,.084),edge,.003)
    for a in (-2.046,2.046):
        h.box('Low ash base / long run',(a,0,.043),(.027,4.847,.086),edge,.0028)
    h.box('Low ash base / rear',(0,2.426,.039),(4.07,.023,.078),edge,.0025)
    # 尼龙止口后的门叶是关着的，门槛无高出的碰撞面。
    for x in (lo-.016,hi+.016):
        h.box('Door / three-plane jamb',(x,-2.414,1.04),(.049,.109,2.08),trim,.0036)
    h.box('Door / lintel',(-.29,-2.415,2.08),(.962,.105,.060),trim,.003)
    h.box('Dark ash slab',(-.29,-2.452,1.037),(.863,.045,2.056),east,.004)
    h.box('Threshold / sheen',(-.29,-2.401,-.006),(.861,.087,.014),rail,.0012)
    h.cyl('Lock collar',(.089,-2.417,.934),.024,.023,edge,'Y',18,.003)
    h.sphere('Small burnished knob',(.089,-2.390,.934),(.024,.022,.021),brass,n=18,st=12)
    c.use('Architecture | recessed shutters')
    shutter_hi=c.m('cream')
    shutter_mid=c.m('closet')
    shutter_lo=c.m('wall_alt')
    # 七扇浅色百叶，与 A8 的纵横比例一致。暗后板与三面斜片分开，形成真实条纹。
    for col in range(7):
        x=-1.974+(col+.5)*.562
        with h.group('Wardrobe / folding shutter',(x,2.333,0)) as root:
            root.rotation_euler.z=(.007 if col%2 else -.006)
            h.box('Shutter / black reveal',(0,.033,1.175),(.553,.042,2.247),edge,.0027)
            for s in (-1,1):
                h.box('Shutter / painted stile',(s*.255,-.014,1.176),(.045,.065,2.251),shutter_mid,.0027)
            for z,t in [(.081,.061),(1.098,.069),(2.277,.055)]:
                h.box('Shutter / flush cross rail',(0,-.012,z),(.465,.071,t),shutter_mid,.0024)
            for za,zb in [(.130,1.053),(1.146,2.229)]:
                for j in range(14):
                    z=za+(j+.5)*(zb-za)/14
                    o=h.box('Shutter blade / broad sloped face',(0,.002,z),(.465,.033,.0525),shutter_mid,.00075,rot=(-.50,0,0))
                    o.data=o.data.copy()
                    o.data.materials.append(shutter_hi);o.data.materials.append(shutter_lo)
                    for f in o.data.polygons:
                        if f.normal.z>.7:f.material_index=1
                        elif f.normal.z<-.7:f.material_index=2
            if col in (1,3,5):
                h.cyl('Wardrobe / turned wooden pull',(-.204,-.066,1.101),.0145,.031,trim,'Y',18,.0017)
    h.box('Cupboard / ash head stop',(0,2.355,2.363),(4.09,.118,.095),shutter_mid,.003)
    c.use('Architecture | window planes and ceiling rectangles')
    sill=c.m('closet') 
    for y,z,d,m in [
        (.17,1.075,(.344,2.152,.057),sill),(.17,1.036,(.066,2.129,.039),shutter_lo),
        (.17,2.296,(.109,2.086,.054),rail),(.17,1.105,(.121,2.071,.026),rail)]:
        h.box('Window sash / sill cross section',(2.051,y,z),d,m,.0024)
    for y in (-.85,.182,1.19):
        h.box('Aluminium sash / cut mullion',(2.063,y,1.696),(.106,.042,1.182),rail,.0027)
        h.box('Aluminium sash / inner key strip',(2.003,y-.011,1.701),(.017,.012,1.151),edge,.001)
    for y in (-.849,1.19):
        h.box('Deep reveal / enameled jamb',(2.088,y,1.696),(.184,.054,1.236),sill,.0022)
    h.box('Sash latch / body',(1.999,.183,1.467),(.038,.061,.084),rail,.004)
    h.sweep('Sash latch / hooked handle',[(1.975,.174,1.444),(1.956,.176,1.456),(1.944,.165,1.496),(1.953,.152,1.507)],.0075,edge,9,5)
    # 面板下没有额外的发光片；关闭照明时还是浅矩形剪影。
    for x,y in [(-.325,-.94),(-.325,.857)]:
        h.box('A8 fluorescent / folded pan',(x,y,2.525),(.936,.489,.026),rail,.0022)
        h.box('A8 fluorescent / shaded opal plate',(x,y,2.505),(.868,.428,.019),sill,.0028)
    c.window={'left':ay,'right':by,'floor':az,'top':bz,'plane_x':2.055}

def bedding(c):
    h=c.h
    c.use('Domestic | dark bedding')
    black=c.m('ink'); tick=c.m('cloth_dark'); blue=c.m('cloth'); lit=c.m('pillow')
    # 比写实椅垫厚重的压低外轮廓。顶面斜折做在可编辑的表面上。
    bx,by=1.459,-.817
    h.box('Mattress / compressed lower ticking',(bx,by,.082),(1.134,2.081,.164),tick,.049,seg=4)
    h.box('Mattress / narrow crease edge',(bx,by,.138),(1.137,2.088,.042),black,.016,seg=3)
    def q(u,v):
        # 角落落下，主大面偏右，三条形状各异的短折沿左侧延伸。
        x=(u-.5)*1.226; y=(v-.5)*2.143
        slope=max(0,(abs(u-.5)-.422)/.078); slip=max(0,(abs(v-.5)-.44)/.06)
        d=.071*slope**1.8+.061*slip**2
        z=.232-d+.015*sin(6*y+1.15)*sin(4*x)
        for k in range(3):
            zz=.053-k*.008
            g=(v-[.265,.445,.65][k]-.202*(u-.14)-.08*sin(3.5*u))/[.035,.019,.044][k]
            z+=zz*exp(-g*g)*exp(-((u-.105-k*.04)/(.17+k*.035))**2)
        return x+(.011*sin(8*v) if slope else 0),y+.026*sin(4.2*u+1.7),z
    ob=h.grid('Duvet / posed folds', (bx,by,0),48,52,q,blue)
    ob.data.materials.append(tick)
    s=ob.modifiers.new('Turned fabric edge','SOLIDIFY');s.thickness=.006;s.material_offset_rim=1
    for a in (0,1):
        uv=[q(a,j/60) for j in range(61)]
        h.sweep('Duvet piping / dark folded hem',[(bx+x,by+y,z-.0013) for (x,y,z) in uv],.006,tick,7,0)
    # 枕头低，偏在床尾近墙处，明显不是酒店式对称摆放。
    with h.group('Pillow / tied cotton edge',(1.548,-1.506,.233),.11):
        h.sphere('Pillow / lower indigo gusset',(0,0,.023),(.354,.211,.062),tick,n=32,st=18)
        h.sphere('Pillow / creased pale face',(-.004,-.012,.052),(.342,.198,.072),lit,n=32,st=18,warp=.035)
        h.sweep('Pillow / narrow welting',[(.347*cos(pi*j/25),.207*sin(pi*j/25),.027+.004*cos(4*pi*j/25)) for j in range(51)],.004,tick,8,0)
    c.use('Domestic | sill silhouettes')
    # 玩偶不可互换：用质朴不对称的大轮廓保留长耳、圆耳、手缝补片。
    def toy(name,p,yaw,typ,s):
        body=c.m(['plush','plush_dark','rust'][typ%3]); high=c.m('plush_lite'); line=c.m('ink')
        with h.group(name,p,yaw) as r:
            r.scale=(s,)*3
            if typ==2:
                # 离开粉红脸的玩具陈列：左侧压瘪，有角的猫头鹰是一块不同的轮廓。
                h.sphere('Owl / pear-shaped felt pouch',(-.009,-.004,.149),(.103,.070,.145),body,(0,-.16,0),n=22,st=17,warp=.042)
                for d,k in ((-1,.292),(1,.287)):
                    h.sweep('Owl / upward folded felt tuft',[(d*.066,.006,k-.031),(d*.076,.004,k),(d*.070,.011,k+.024)],
                            [.036,.029,.0017],body,11,0)
                    h.sphere('Owl / broad button surround',(d*.039,-.067,.213),(.036,.012,.038),high,(0,.10*d,0),n=19,st=13)
                    h.sphere('Owl / silent black thread eye',(d*.038,-.077,.216),(.013,.004,.015),line,n=14,st=10)
                    h.sphere('Owl / compressed felt foot',(d*.052,-.029,.026),(.041,.047,.026),body,n=18,st=12)
                h.sweep('Owl / knitted short bill',[(.002,-.071,.193),(.002,-.089,.177),(.001,-.091,.167)],
                        [.017,.010,.0016],line,9,0)
                return
            h.sphere('Felt belly',(0,0,.130),(.099,.075,.115),body,n=25,st=18,warp=.055)
            h.sphere('Felt head',(.006,-.006,.264),(.099,.081,.090),body,n=28,st=20,warp=.031)
            if typ==0:
                for z,tilt,d in [(0,-.26,-1),(1,.17,1)]:
                    h.sphere('Rabbit / long lopsided ear',(d*.047,.001,.399+z*.018),(.029,.030,.101),body,(0,tilt,0),n=20,st=17)
                    h.sphere('Rabbit / felt ear layer',(d*.047,-.021,.403+z*.018),(.016,.012,.076),high,(0,tilt,0),n=19,st=13)
            else:
                for d in (-1,1):
                    h.sphere('Bear / round ear',(d*.078,.004,.331),(.044,.032,.041),body,n=19,st=14)
                    h.sphere('Bear / inset ear lining',(d*.079,-.020,.330),(.024,.005,.025),high,n=17,st=11)
            for d in (-1,1):
                h.sphere('Bent leg / sits on actual sill',(d*.061,-.049,.041),(.047,.059,.040),body,n=18,st=14)
                h.sphere('Crooked arm',(d*.093,-.004,.129),(.035,.043,.061),body,(0,.31*d,0),n=17,st=14)
                h.sphere('One sewn eye',(d*.035,-.078,.269),(.0084,.005,.0087),line,n=13,st=8)
            h.sphere('Tonal muzzle patch',(0,-.077,.236),(.046,.022,.033),high,n=19,st=12)
            h.sphere('Nose / felt charcoal',(0,-.097,.244),(.015,.005,.009),line,n=15,st=10)
    for nm,y,z,r,t,s in [
        ('Round bear near jamb',-.602,1.1028,-1.34,1,.90),
        ('Dented little creature',-.266,1.1028,-1.69,2,.68),
        ('Long-eared rabbit',.071,1.1028,-1.37,0,1.10),
        ('Slept-in little bear',.463,1.1028,-1.53,1,.83),
        ('Small quiet animal',.756,1.1028,-1.31,2,.66),
        ('Uneven last bear',1.020,1.1028,-1.62,1,.73),
    ]:
        toy(nm,(1.960 if t else 1.933,y,z),r,t,s)
def outside(c):
    h=c.h
    c.use('Beyond the sash | silhouette')
    ink=c.m('navy'); steel=c.m('steel')
    x,y=4.93,.864
    h.cyl('Post / outer silhouette',(x,y,1.54),.088,7.36,ink,n=12,w=.002)
    for k,z in enumerate((1.503,2.178,2.54,3.19)):
        h.box('Crossarm / underside',(x-.014,y,z),(.091,.668,.053),ink,.002)
        for t in (-.268,.237):
            h.cyl('Porcelain pin',(x-.013,y+t,z+.052),.022,.081,steel,n=10)
            h.cyl('Porcelain cap',(x-.014,y+t,z+.074),.036,.022,ink,n=12)
        for t in (-1,1):
            h.sweep('Street span / drawn catenary',[(x-.011+t*.091*u,y+t*((.268 if t<0 else .237)+u),
                    z+.077-(.105+.023*k)*sin(pi*u/12)+(.034-.006*k)*t*u) for u in [j*.52 for j in range(27)]],
                    (.013 if k<2 else .010),ink,7,0)
    h.box('Pole / broad square transformer',(x-.014,y-.119,2.123),(.243,.267,.363),ink,.021,seg=2)
    for q in (-.108,.101):
        h.box('Transformer / dark band',(x-.135,y-.119,2.127+q),(.027,.276,.033),steel,.002)
    # 低处只保留二三道屋顶线，不把窗子变成城市风景照。
    for x0,y0,z0,w in [(7.66,1.84,-.85,3.17),(7.72,5.18,-.62,2.34),(8.32,-2.34,-.76,2.72)]:
        h.box('Distant roof shadow',(x0,y0,z0),(.33,w,1.81),ink,.002)
        h.box('Distant roof / graphic edge',(x0-.194,y0,z0+.883),(.077,w+.035,.025),steel)

def apply(c):
    shell(c)
    bedding(c)
    outside(c)
    c.note('A8/A9 & Layer 09 no.28', 'Seven low-key ash shutters, two ceiling rectangles, unobstructed sash, low dark cloth, six hand-shaped plush silhouettes and individually seated window infrastructure.')
