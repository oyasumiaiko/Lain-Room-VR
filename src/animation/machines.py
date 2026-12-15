"""Silhouette-first machines for Layer 09. All screens original vector geometry."""
import math
from math import pi,tau,sin,cos,sqrt,atan2
from mathutils import Vector as V

WIDE='https://lainarchive.com/books/inside-restore/pages/0165.jpg'
SCENE='https://lainru.org/storage/gallery/Screenshots/layer_09_00013.jpg'

def apply(c):
    h=c.h;m=c.m
    M=m['cream'];side=m['cream_side'];rim=m['cream_rim']
    ink=m['hardblack'];glass=m['screenblack'];iron=m['steel_dark']
    silver=m['steel'];bright=m['steel_hi'];rust=m['rust']
    B=lambda n,p,d,mat,w=.0,rot=None:h.box(n,p,d,mat,w,rot=rot,seg=2)
    def one(name,points,mat):
        return h.put(name,h.mesh(name,points,[tuple(range(len(points)))],mat),(0,0,0))
    def ring(name,profiles,mat,steps=6):
        return h.shell(name,profiles,mat,steps)
    def led(x,y,z,mat,r=.008):
        h.cyl('Recess | indicator seat',(x,y+.002,z),r*1.4,.009,ink,'Y',16,.0003)
        h.cyl('Practical | local indicator',(x,y-.004,z),r,.007,mat,'Y',14,.0008)
    def bolt(x,y,z,r=.013):
        h.cyl('Riveted black service seat',(x,y,z),r,.006,ink,'Y',12,.0007)
        h.cyl('Milled hex in seat',(x,y-.004,z),r*.49,.007,silver,'Y',6,.0008)
    def polybar(name,ps,width,mat,sy):
        # Screen coordinates are conformed to the glass; no projected photos.
        vs=[]; fs=[]
        samples=[ps[0]]
        for (x,z),(xx,zz) in zip(ps,ps[1:]):
            n=max(1,math.ceil(math.hypot(xx-x,zz-z)/.006))
            samples.extend((x+(xx-x)*i/n,z+(zz-z)*i/n) for i in range(1,n+1))
        ps=samples
        for i,(x,z) in enumerate(ps):
            j=min(i+1,len(ps)-1); k=max(i-1,0)
            dx=ps[j][0]-ps[k][0];dz=ps[j][1]-ps[k][1]
            L=max(.00001,math.hypot(dx,dz)); a=len(vs)
            for t in (1,-1):
                x1=x-t*width*dz/L*.5;z1=z+t*width*dx/L*.5
                vs.append((x1,sy(x1,z1)-.00135,z1))
            if i:fs.append((a-2,a-1,a+1,a))
        h.put(name,h.mesh(name,vs,fs,mat),(0,0,0))
    network=c.emit('Oscilloscope ice line','9be7ed',1.48)
    lum=c.emit('Blue phosphor raised core','78a9d6',1.32)
    graph=c.emit('Phosphor optical grid','142e56',.90)
    key=c.emit('Cool phosphor paper window','97d5f0',1.18)
    tube=c.emit('Mid CRT translucent blue','243e72',.80)

    def crt(name,p,w,yaw=0,style='scope',body=M,edge=side,angle=0):
        height=w*.81;depth=w*.94;z0=height*.59
        xh=w*.389;hh=height*.354
        with h.group(name,p,(angle,0,yaw)) as root:
            # Transition from broad glass flanges to a small, bulky rear neck.
            ring('CRT | broad cast shell',[(.030,w,height,w*.051,z0),
                 (.091,w*.973,height*.98,w*.049,z0),
                 (depth*.72,w*.822,height*.816,w*.065,z0-.013),
                 (depth,w*.612,height*.654,w*.071,z0-.018)],body)
            B('CRT | rear shroud', (0,depth+.006,z0-.018),(w*.591,.018,height*.629),edge,w*.055)
            ring('CRT | stepped front moulding',[(.034,w,height,w*.051,z0),
                 (-.023,w*.984,height*.972,w*.052,z0),
                 (-.057,w*.929,height*.909,w*.048,z0),
                 (-.058,xh*2.18,hh*2.24,w*.041,z0+.018)],body)
            ring('CRT | dark aperture lining',[(-.060,xh*2.183,hh*2.25,w*.042,z0+.018),
                 (-.071,xh*2.040,hh*2.052,w*.042,z0+.018),
                 (-.059,xh*1.998,hh*2.006,w*.041,z0+.018)],m['bezel'])
            # Typical massive foot plate and two deliberate bands on old monitors.
            B('CRT | steel rubber sandwich foot',(0,depth*.27,.031),(w*.77,depth*.77,.062),ink,.012)
            B('CRT | yoke', (0,depth*.39,.075),(w*.54,depth*.46,.075),edge,.014)
            for j in range(5):
                sy=.16+j*w*.095
                for s in (-1,1):
                    xx=s*(w*.479-max(0.,sy-.091)*.106)
                    B('CRT | biased cooling slash',(xx,sy,z0+height*.14),(.009,w*.019,height*.319),ink,.0022,(.12,0,0))
            for j in range(3):
                x=(.075+j*.032)*w/.48;z=z0-height*.396
                B('CRT | switch row key',(x,-.061,z),(.014,.013,.010),iron,.0013)
            led(w*.337,-.065,z0-height*.393,m['amber_led'],r=w*.021)
            mids=z0+.018
            def ys(x,z):
                return -.065-.019*(1-min(1.24,(x/xh)**2*.55+((z-mids)/hh)**2*.52))
            # A six-ring cathode envelope, stepped light toward the edges.
            for N in (32,):
                vs=[];fs=[]; ids=[]
                rs=(.02,.68,.91,1.0)
                bg=glass if style in ('scope','signal','log') else lum if style=='sleep' else tube
                colors=[bg,bg,bg]
                for radius in rs:
                    for i in range(N):
                        a=tau*i/N
                        x=xh*math.copysign(abs(cos(a))**.215,cos(a))*radius
                        z=mids+hh*math.copysign(abs(sin(a))**.234,sin(a))*radius
                        vs.append((x,ys(x,z),z))
                fs.append(tuple(range(N)));ids.append(0)
                for b in range(1,len(rs)):
                    for i in range(N):
                        a=(b-1)*N+i;q=(b-1)*N+(i+1)%N
                        fs.append((a,a+N,q+N,q));ids.append(b-1)
                data=h.mesh('CRT optical curvature',vs,fs,bg)
                h.put('CRT | independently curved drawn screen',data,(0,0,0))
            def bars(xs,width,mat):
                polybar('CRT | vector ink',[(x*xh,mids+z*hh) for x,z in xs],width,mat,ys)
            if style=='scope':
                for j in range(-3,4):
                    bars([(-.86,j*.226),(.86,j*.226)],.0014,graph)
                    bars([(j*.245,-.82),(j*.245,.82)],.0011,graph)
                for z,a in ((-.23,0),(.28,1.9)):
                    bars([(-.85+1.7*i/71,z+.14*sin(i*.34+a)+.062*cos(i*.84+a)+.04*sin(i**1.15)) for i in range(72)],.006,network)
                bars([(-.81,-.78),(-.44,-.78)],.003,m['cyan_dim'])
            elif style=='signal':
                for j in range(6):
                    bars([(.10+(j*.102+.0024*i)*sin(i*.14+j*.47),.12+(j*.114+.001*i)*cos(i*.14+j*.47))
                         for i in range(39)],.0044,m['cyan_dim'] if j%3==0 else network)
                bars([(-.86,-.71),(-.43,-.71)],.004,network)
            elif style=='log':
                for j in range(11):
                    z=.77-.135*j
                    bars([(-.81,z),(-.59,z)],.0033,network)
                    bars([(-.49,z),(.66-.079*(j%4),z)],.0032,m['cyan_dim'])
                bars([(-.82,-.77),(-.64,-.77)],.005,key)
            else:
                for z in (-.67,-.47,-.27,-.07,.13,.33,.53,.73):
                    bars([(-.71,z),(.70,z)],.0031,network)
                if style!='sleep':
                    P=[(-.65,.57),(.66,.57),(.66,-.48),(-.65,-.48),(-.65,.57)]
                    bars(P,.0067,key)
                    for j in range(4):
                        bars([(-.47,.29-.17*j),(.43-.09*j,.29-.17*j)],.0056,key)
            return root

    c.use('10  |  Cool machinery / crescent intake')
    with h.group('NAVI chiller  /  icon silhouette',(-.939,.650,0)) as cooler:
        W=.466;minz=.075;maxz=1.05;center=.574;cx=.023
        # A genuine open hole: radial stops follow the silhouette of the folded panel.
        D=56;vs=[];fs=[]
        for outer,y in ((True,0),(False,0),(False,.101),(True,.818)):
            for i in range(D):
                a=tau*i/D;dx=cos(a);dz=sin(a)
                r=.316
                if outer:
                    sx=((W-cx) if dx>0 else (-W-cx))/dx if abs(dx)>.00001 else 1e4
                    sz=((maxz-center) if dz>0 else (minz-center))/dz if abs(dz)>.00001 else 1e4
                    r=min(sx,sz)
                vs.append((cx+r*dx,y,center+r*dz))
        for b,a in ((0,1),(1,2),(0,3)):
            for i in range(D):
                k=(i+1)%D
                face=(b*D+i,b*D+k,a*D+k,a*D+i)
                fs.append(face[::-1] if b==0 and a==3 else face)
        me=h.mesh('Chiller | continuous face/aperture/side wall',vs,fs,M)
        me.materials.append(side);me.materials.append(ink)
        for i,face in enumerate(me.polygons):
            face.material_index=[0,2,1][int(i/D)]
        h.put('Chiller | sheet shell with circular punched face',me,(0,0,0))
        B('Chiller | folded rear cover',(0,.802,.562),(.915,.025,.945),side,.012)
        # Special crescent silhouette: crown projects farther than its shoulders.
        Q=40;vs=[];fs=[]
        for rad,dep,shape in ((.340,.026,.0),(.362,-.083,.040),(.327,-.135,.070),(.300,-.124,.062),(.311,.045,.0)):
            for i in range(Q+1):
                a=(-.12+(pi+.24)*i/Q)
                y=dep-shape*max(0.,sin(a))**1.27
                vs.append((cx+rad*cos(a),y,center+rad*sin(a)))
        for j in range(4):
            for i in range(Q):
                a=j*(Q+1)+i
                fs.append((a,a+1,a+Q+2,a+Q+1))
        fs.extend([(i*(Q+1) for i in (0,1,2,3,4)),(i*(Q+1)+Q for i in (4,3,2,1,0))])
        me=h.mesh('Crescent | five pressed machining planes',vs,[tuple(x) for x in fs],M)
        me.materials.append(rim);me.materials.append(ink)
        for i,F in enumerate(me.polygons):
            F.material_index=0 if i<Q or i>=4*Q else 1 if i<2*Q else 2
        h.put('Crescent cowl | signature of machine',me,(0,0,0))
        h.cyl('Intake cavity | optical backplate',(cx,.118,center),.314,.021,ink,'Y',56,.001)
        h.cyl('Intake | buried central rotor',(cx,.099,center),.081,.031,iron,'Y',28,.003)
        for i in range(8):
            off=-.233+i*.057
            outer=sqrt(max(.001,.291**2-off**2))
            B('Intake | folded black baffle %02d'%i,(cx,-.013,center+off),(outer*1.963,.11,.024),iron,.004,(-.31,0,0))
            B('Intake | fine discontinuous top edge %02d'%i,(cx+.013,-.062,center+off+.012),(outer*1.74,.008,.0045),silver,.001)
        for x in (-.41,.408):
            for z in (.106,1.010):bolt(x,-.004,z,.015)
        for j in range(3):
            led(.265+.035*j,-.006,.174,[m['green_led'],m['amber_led'],m['red_led']][j],.008)
        for j,z1 in enumerate((.335,.382,.429,.476,.523,.570,.617,.664,.711)):
            span=.31+.096*cos(j*.16)
            B('Chiller | slotted dark side wall',(-W-.001,.348,z1),(.009,span,.013),ink,.003)
        for x in (-.361,.362):
            for y in (.129,.695):
                B('Chiller | clamp foot',(x,y,.035),(.139,.165,.070),ink,.011)
                B('Chiller | foot spring plate',(x,y,.067),(.118,.135,.014),m['steel'],.003)
        B('Chiller | front nameplate marker',(.22,-.005,.213),(.165,.010,.024),ink,.003)
        for k in range(5):
            B('Chiller | index mark',(.158+.030*k,-.010,.213),(.010,.004,.0036),m['steel'],.0006)
    crt('Oscilloscope CRT / offset on cream chiller',(-.996,.760,1.050),.475,-.082,'scope',M,side)

    c.use('11  |  Uneven stacks / workstation massing')
    def deck(name,p,w,d,H,rot=0,typ=0,seat=.013):
        base=[m['navy'],m['steel_dark'],m['slate'],side,m['violet']][typ%5]
        cover=[m['black'],m['steel'],m['steel_dark'],M,m['navy']][typ%5]
        with h.group(name,p,rot):
            for fx in (-w*.335,w*.335):
                for fy in (d*.205,d*.778):
                    z0=max(.003,.024*H)
                    B('Chassis | captive elastomer foot',(fx,fy,(z0-seat)*.5),(.055,.063,z0+seat),ink,.004)
            B('Chassis | folded shell',(0,d*.51,H*.51),(w,d,H*.98),base,.011)
            B('Chassis | unaligned front extrusion',(0,-.005,H*.49),(w*.99,.026,H*.887),cover,.006)
            B('Chassis | long casing gap',(0,-.023,H*.80),(w*.89,.005,H*.049),ink,.0009)
            if typ%3==0:
                B('Chassis | recessed oblong disk bay',(-w*.068,-.023,H*.475),(w*.69,.010,H*.375),ink,.005)
                B('Chassis | pale stamped finger tab',(w*.12,-.030,H*.465),(w*.195,.010,.022),silver,.0027)
            if typ%3==1:
                for q in range(12):
                    B('Chassis | narrow rectangular intake',(-w*.455+q*w*.033,-.025,H*.461),(w*.014,.006,H*.38),ink,.0013)
            if typ%3==2:
                for j in range(2):
                    x=-w*.22+j*w*.24
                    h.cyl('Chassis | recessed fan well',(x,-.023,H*.48),H*.37,.022,ink,'Y',22,.0013)
                    for i in range(4):
                        a=tau*i/4+.15
                        B('Chassis | visible fan strut',(x,-.037,H*.48),(H*.54,.002,H*.052),silver,.001,(0,a,0))
            for j in range(3 if typ%2==1 else 2):
                led(w*.41-j*.031,-.027,H*.425,[m['amber_led'],m['green_led'],m['red_led']][(j+typ)%3],.006)
            for x in (-w*.46,w*.46):bolt(x,-.024,H*.145,.0075)
    # Back-left wedges overlap in projection but remain separated on permanent steel shelves.
    with h.group('Back-left | burdened negative-space rack',(-1.64,1.622,0),-.04):
        for x in (-.313,.313):
            for y in (-.009,.557):
                B('Rack | high angle-iron post',(x,y,1.009),(.052,.046,2.013),iron,.003)
        for z in (.067,.56,.932,1.302,1.705):
            B('Rack | folded shelf',(0,.260,z),(.681,.590,.039),iron,.004)
            B('Rack | reflected narrow shelf edge',(-.004,-.037,z),(.629,.014,.013),silver,.002)
    for x,y,z,w,d,H,a,typ in [
        (-1.675,1.660,.095,.535,.49,.38,.021,1),(-1.607,1.69,.582,.501,.49,.133,-.044,3),
        (-1.683,1.63,.73,.502,.52,.19,-.019,2),(-1.668,1.674,.956,.519,.48,.150,.056,1),
        (-1.616,1.645,1.12,.507,.47,.146,.038,0),(-1.649,1.65,1.328,.542,.52,.164,-.035,3),
        (-1.691,1.681,1.508,.466,.38,.154,-.074,4),(-1.646,1.726,1.733,.512,.40,.182,.049,1)]:
        deck('Rack | independently stacked controller', (x,y,z),w,d,H,a,typ)
    # Compact side terminal in a dark vest near the lane entrance.
    B('Leftwall | loaded floor shoe',(-1.774,-.130,.012),(.477,.446,.024),iron,.005)
    deck('Leftwall | low inverter',(-1.738,-.328,.033),.493,.417,.583,.15,2)
    deck('Leftwall | horizontal adapter',(-1.709,-.272,.630),.450,.412,.125,.10,4)
    crt('Leftwall | gurney terminal',(-1.712,-.230,.765),.344,.31,'signal',side,iron)
    # Nonrepeating fold and shape breaks. External hardware is welded or screwed.
    with h.group('Leftwall | offset oscillator handhold',(-1.644,-.322,.637),.15):
        h.sweep('Handle | hand-bent square loop',[(.07,-.01,.00),(.074,-.036,.026),(.055,-.051,.054),(-.053,-.048,.053),(-.072,-.030,.024),(-.069,-.01,.00)],.0095,m['steel'],10,5)
    # Room reads at a glance through empty desk footwell and a tall split-back electronics stack.
    c.use('12  |  Console / asymmetrical silhouette')
    B('Desk | thick folded dark laminate',(.263,1.899,.767),(1.414,.625,.064),m['slate'],.014)
    B('Desk | near edge value stripe',(.214,1.579,.759),(1.32,.014,.028),m['steel_dark'],.003)
    B('Desk | two-plane pedestal at right',(.790,1.923,.365),(.310,.568,.696),m['navy'],.010)
    for j in range(3):
        B('Desk | pressed drawer',(.791,1.629,.148+j*.178),(.282,.028,.145),m['steel_dark'],.006)
        B('Desk | recessed pull',(.793,1.608,.171+j*.178),(.113,.017,.012),ink,.003)
    for y in (1.64,2.131):
        B('Desk | angled left support',(-.396,y,.382),(.071,.078,.72),m['black'],.007)
    B('Desk | hollow footwell upper apron',(.045,1.954,.674),(.783,.065,.104),ink,.004)
    for j in range(2):
        deck('Desk | narrow chassis shelf',(-.195+j*.015,1.793,.807+j*.118),.377,.351,.108,-.017*j,[0,3][j])
    crt('Desk | main NAVI CRT',(.068,1.671,.801),.452,.092,'menu',M,side)
    B('Rear bench | dark midheight bracket shelf',(.493,2.002,1.290),(.923,.571,.042),m['steel_dark'],.004)
    for x in (.065,.905):
        B('Rear bench | riveted uprights',(x,2.241,1.327),(.061,.047,1.158),iron,.005)
    deck('Rear bench | matte interface array',(.522,1.824,1.316),.470,.39,.119,.066,4)
    crt('Rear bench | shallow log CRT',(.455,1.89,1.44),.326,.160,'log',m['slate'],iron,-.045)
    B('Desk | angled keyboard wedge',(.034,1.587,.824),(.40,.158,.041),side,.009,(-.093,0,.11))
    with h.group('Keyboard | near sparse block legibility',(.034,1.581,.85),(-.093,0,.11)):
        for row in range(4):
            for j in range(12):
                if row==0 and j in (4,5,6,7):continue
                B('Keyboard | painted key mass',(-.182+j*.032,-.059+row*.034,.001),(.026,.027,.012),M if j%5 else rim,.002)
        B('Keyboard | long space key',(.009,-.061,.000),(.115,.027,.011),M,.002)
    # Right-hand chassis stagger and sideways CRT silhouette.
    for sx in (-1,1):
        for sy in (-1,1):
            B('Window return | elastic floor mount',(1.424+.176*sx,1.657+.134*sy,.012),(.082,.076,.024),ink,.006)
    B('Window return | cast supporting bottom shoe',(1.424,1.661,.042),(.524,.469,.049),iron,.008)
    for j in range(4):
        deck('Window return | oblong short disk array',(1.421+.021*j,1.479+.035*j,.076+j*.137),
             [.495,.419,.482,.397][j],.383,.126,[.055,-.062,-.025,-.131][j],[2,4,3,1][j])
    B('Window return | angled seat top flange',(1.485,1.615,.639),(.535,.477,.032),iron,.004)
    crt('Window return | sharply side-aimed CRT',(1.38,1.435,.650),.393,-1.255,'sleep',side,iron,.017)
    c.use('13  |  Green inspection / layered right-side form')
    yaw=-.49;x0=1.580;y0=.772
    bay=c.paint('Service bank | smoke green bakelite',('060e17','12272a','284547','506467'),paper=.073,shift=.22)
    baylight=c.emit('Weak green through the inspection fins','65a08b',.76)
    baylight2=c.emit('Weak glass green line','8abc95',.89)
    with h.group('Inspection bank / staggered ribbed service bay',(x0,y0,0),yaw):
        # Main folded body is open at front, showing separate drives, fan and green grille.
        B('Inspection | loaded cast steel base',(.000,.005,.082),(.467,.442,.104),iron,.018)
        for sx in (-1,1):
            for sy in (-1,1):
                B('Inspection | resilient floor mount',(sx*.163,sy*.137,.018),(.105,.114,.036),ink,.011)
        B('Inspection | deep side panel',(-.208,.032,.744),(.044,.361,1.197),m['steel_dark'],.009)
        B('Inspection | inset opposite side panel',(.178,.042,.693),(.037,.345,1.10),bay,.006)
        B('Inspection | recessed rear service panel',(-.010,.204,.745),(.410,.038,1.19),m['navy'],.011)
        B('Inspection | upper cut-off port cap',(-.016,.037,1.319),(.454,.412,.093),iron,.015)
        # Off-center second shoulder; box silhouette breaks at front and back.
        B('Inspection | staggered cap shoulder',(.052,.064,1.390),(.355,.279,.090),bay,.020)
        B('Inspection | raised top keyway',(.057,.102,1.449),(.294,.116,.046),m['steel_dark'],.009)
        B('Inspection | left hem side strip',(-.199,-.162,.730),(.058,.049,1.145),ink,.010)
        B('Inspection | right hem side strip',(.169,-.168,.744),(.047,.050,1.145),iron,.006)
        B('Inspection | lower dark battery shelf',(-.017,-.002,.265),(.348,.359,.181),ink,.013)
        B('Inspection | midplane stamped cabinet divider',(-.012,-.147,.514),(.349,.127,.066),iron,.007)
        B('Inspection | upper bay shade',(-.026,-.149,1.217),(.362,.101,.085),bay,.014)
        # Large circular unlit cooling eye and one moving vane read as black graphic shapes.
        h.cyl('Inspection | inset axial fan seat',(-.073,-.106,.729),.107,.099,ink,'Y',38,.003)
        h.torus('Inspection | fixed split fan cast lip',(-.073,-.158,.729),.101,.0104,iron,'Y',38,8)
        h.cyl('Inspection | dull fan rotor',(-.073,-.167,.729),.058,.018,m['black'],'Y',30,.002)
        for j,z in enumerate((.670,.706,.741,.777)):
            B('Inspection | diagonal off-center fan bar',(-.073,-.181,z),(.168 if j in (1,2) else .146,.018,.010),m['steel_dark'],.002,(0,.157,0))
        # The green section is seen THROUGH deep matte ribs; no full glowing front.
        B('Inspection | shadowed grille backing',(.095,-.111,.921),(.112,.020,.478),m['hardblack'],.008)
        for i in range(5):
            x=.048+i*.0228
            zz=.924+(.017 if i in (2,3) else -.016)
            B('Inspection | muted green phosphor behind fins',(x,-.124,zz),(.010,.006,.301+(.04 if i%2 else 0)),baylight2 if i==2 else baylight,.0017)
        for i in range(6):
            B('Inspection | rolled dark vertical fins',(.038+i*.0228,-.158,.911),(.013,.081,.515),bay,.0035)
        for z in (.665,1.142):
            B('Inspection | bay horizontal seam',(.095,-.175,z),(.130,.042,.021),m['steel_dark'],.004)
        # A sideways instrument on its own rough cast flange and one subdued power dot.
        h.cyl('Inspection | off-axis gauge pressed surround',(-.116,-.158,1.028),.049,.043,iron,'Y',26,.004)
        h.cyl('Inspection | dark gauge face',(-.116,-.183,1.028),.036,.009,ink,'Y',24,.001)
        B('Inspection | analog weathered needle',(-.121,-.191,1.033),(.046,.003,.004),m['steel'],.0006,(0,-.41,0))
        led(-.112,-.204,1.224,m['amber_led'],.007)
        for x in (-.186,.157):
            B('Inspection | foot-level top fold',(x,-.162,.138),(.054,.056,.034),bay,.004)
        for z in (.405,.446,.495):
            B('Inspection | terminal lock seam',(-.045,-.192,z),(.184,.012,.013),m['steel_dark'],.002)
        B('Inspection | one worn copper service strip',(-.109,-.199,.412),(.080,.008,.019),rust,.003)
    def wp(x,y,z):
        return V((x0+cos(yaw)*x-sin(yaw)*y, y0+sin(yaw)*x+cos(yaw)*y, z))
    n=V((-sin(yaw),cos(yaw),0))
    for j in range(2):
        p=wp(-.104+j*.060,.222,.344+j*.059)
        q=V((1.652,1.540+j*.036,.267+j*.036))
        h.rod('Inspection | caster-facing strain relief',p-n*.015,p+n*.031,.022-j*.006,m['steel'],12,.002)
        h.rod('Return stack | seated cable union',q-V((.004,0,0)),q+V((.029,0,0)),.020-j*.005,iron,12,.002)
        h.sweep('Inspection | individually seated umbilical',[
            p+n*.023,p+n*.077,(1.742+.028*j,1.137+.028*j,.164),
            (1.781+.028*j,1.194+.030*j,.050),(1.806+.025*j,1.370+.050*j,.031),
            (1.803+.023*j,1.490+.030*j,.078),q+V((.089,0,-.014)),q+V((.022,0,0))],
            .014-j*.003,m['wire2'],13,9,.0)
    c.note(SCENE,'Added an irregular charcoal inspection bank between the low bedding and the side-facing tube. Five partially obscured green inspection slits, a dark ring fan and staggered lid echo the localized green machinery on the original dark frame.')
    c.note(WIDE,'Modeled a full-height slab with a truly open circular inlet and projecting pressed crescent, separate dark baffles, and an offset oscilloscope. Rear stacks and desk are intentionally uneven, with a low sideways tube by the bed.')
    c.note(SCENE,'Four patterned CRT faces and one hard icy highlight are placed as separated light sources. Large cream, slate, and deep-blue shape families replace realistic fine-grain machine detail. All drawn screen graphics are original mesh strips.')
    c.update()
