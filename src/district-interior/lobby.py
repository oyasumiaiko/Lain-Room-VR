"""Late-1990s shared entrance: mail, maintenance and weather details, not stand-ins."""
import math, random
def apply(c):
    Z=-3.10
    p=math.pi
    rng=random.Random(609)
    a=c.mat('Lobby / enamel cream, aged under lamps','9a9584',.58,.19)
    dark=c.mat('Lobby / iron charcoal','343840',.59,.32)
    edge=c.mat('Lobby / rubbed nickel edges','909b98',.41,.72)
    pale=c.mat('Lobby / yellowed notices','d8cfac',.86)
    linen=c.mat('Lobby / gray paper','aeb5ae',.85)
    tan=c.mat('Lobby / parcel cardboard','896b4d',.83)
    sienna=c.mat('Lobby / old gummed masking tape','ad8f56',.76)
    ink=c.mat('Lobby / printed soot','383838',.78)
    inkred=c.mat('Lobby / old vermilion ink','9a5146',.71)
    pine=c.mat('Lobby / honey oak endgrain','7e684a',.51)
    pine2=c.mat('Lobby / lighter sealed oak','9f8564',.52)
    rubber=c.mat('Lobby / wet neoprene','272d2c',.81)
    brass=c.mat('Lobby / rubbed brass','9f8650',.44,.70)
    blue=c.mat('Lobby / desaturated maintenance blue','475d6a',.64)
    tile=c.mat('Lobby / rubbed charcoal granite nosing','535a59',.65)
    silver=c.mat('Lobby / frosted brushed trim','828d90',.42,.65)
    glass=c.mat('Lobby / dull meter glass','6a7670',.30,.18)
    warn=c.mat('Lobby / muted emergency painted body','923f30',.51,.21)
    plaster=c.mat('Lobby / local skim of buff paint','8e8979',.81)
    def b(n,xyz,sz,m,v=.007,r=None):return c.box(n,xyz,sz,m,bevel=v,rot=r)
    def cyl(n,xyz,rr,dep,m,rot=None,verts=32):
        return c.cyl(n,xyz,rr,dep,m,rot=rot,verts=verts,bevel=.002)
    def sign(n,txt,xyz,size,m=ink,face='+Y'):
        return c.label(n,txt,xyz,size,m,face=face)
    def dot(n,x,y,z,r,m):return cyl(n,(x,y,z),r,.009,m,(-p/2,0,0),16)
    def screws(n,ys,xs,zs,r=.005):
        for x in xs:
            for z in zs:
                dot(n,x,ys,z,r,edge)
                b(n+' / slot',(x,ys+.005,z),(.009,.0013,.001),dark,.00045)
    # The south wall is set inward relative to the façade; hardware never protrudes into cross circulation.
    c.section('08A  |  Ground entry · mailboxes / posted notices')
    y=-9.037
    b('Mail / thickness of mounted oak backplate',(-.23,y+.028,-1.773),(1.285,.054,.75),pine,.015)
    b('Mail / upper drip channel',(-.23,y+.146,-1.397),(1.31,.283,.035),dark,.010)
    b('Mail / lower formed chassis',(-.23,y+.153,-2.118),(1.28,.277,.046),dark)
    for j in range(2):
        for i in range(4):
            x=-.698+.312*i
            z=-1.626-.322*j
            b('Mailbox / individually folded body',(x,y+.165,z),(.297,.267,.304),dark,.010)
            b('Mailbox / porcelain enamel face',(x,y+.311,z),(.280,.032,.285),a,.008)
            b('Mailbox / dark mail slot recess',(x,y+.330,z+.071),(.185,.009,.025),dark,.004)
            b('Mailbox / top slot lip',(x,y+.339,z+.085),(.205,.011,.012),edge,.003)
            b('Mailbox / address plate',(x-.022,y+.331,z-.006),(.097,.008,.032),edge,.003)
            b('Mailbox / yellowed address slip',(x-.022,y+.337,z-.006),(.087,.0035,.024),pale,.0015)
            sign('Mailbox / embossed unit number',str((2-j)*100+i+1),(x-.022,y+.340,z-.006),.016)
            dot('Mailbox / keyed thumb latch',x+.089,y+.335,z-.063,.015,brass)
            b('Mailbox / vertical keyway',(x+.089,y+.341,z-.063),(.0038,.002,.012),dark,.001)
            b('Mailbox / pressed latch pull',(x-.058,y+.337,z-.071),(.051,.013,.014),edge,.005)
            screws('Mailbox hinge fixings',y+.335,(x-.119,x+.118),(z-.120,z+.116))
    for k in range(3):
        x=-.70+.013*k
        b('Envelope / profile in mail slot',(x,y+.347,-1.628+.070+.002*k),(.113,.074,.002),linen,.0006,(.09,0,0))
    b('Lobby directory / walnut edge',(.699,y+.037,-1.555),(.407,.071,.521),pine,.011)
    b('Lobby directory / linoleum backing',(.699,y+.076,-1.553),(.369,.009,.471),blue,.006)
    for i,(dx,dz,sz,txt) in enumerate([(-.080,.103,(.146,.204),'PLEASE'),(.085,.067,(.120,.191),'CLEAN'),(-.012,-.091,(.256,.106),'WED   07:30')]):
        x=.699+dx;z=-1.555+dz
        b('Notice / printed paper pinboard',(x,y+.087,z),(sz[0],.004,sz[1]),pale if i!=1 else linen,.003,(0,.025*(i-1),0))
        sign('Notice / short letterpress header',txt,(x,y+.091,z+sz[1]*.31),.017,inkred if i==0 else ink)
        for line in range(4):
            w=sz[0]*(.45+.36*rng.random())
            b('Notice / fine ruled ink',(x-sz[0]*.39+w*.5,y+.090,z+.016-.016*line),(w,.002,.0017),ink,.0004)
        dot('Notice / thumbtack',x+sz[0]*.34,y+.096,z+sz[1]*.42,.005,brass)
    b('Mail / small management plate',(-.222,y+.038,-1.241),(.548,.041,.096),a,.006)
    sign('Mail / building identification','KIRIGAOKA   /   BLDG. 02',(-.222,y+.061,-1.245),.022)
    screws('Plate / split head fasteners',y+.063,(-.475,.036),(-1.242,))
    # Grounded bench and parcel shelf. Lower rail and foot pads read without overhead view.
    c.section('08B  |  Ground entry · parcel bench / stand')
    for x in (-.745,.270):
        for yy in (-8.82,-8.43):
            b('Bench / hardwood leg',(x,yy,-2.897),(.065,.060,.382),pine,.010)
            b('Bench / nylon floor protector',(x,yy,-3.094),(.066,.061,.012),rubber,.002)
    for j in range(5):
        b('Bench / separately rounded oak slat',(-.239,-8.849+j*.103,-2.677),(1.16,.095,.051),pine2,.010)
        for x in (-.743,.266):cyl('Bench / countersunk plugs',(x,-8.849+j*.103,-2.650),.011,.003,pine,None,16)
    for yy in (-8.815,-8.444):
        b('Bench / apron behind seating',(-.24,yy,-2.766),(1.085,.038,.127),pine,.005)
    for yy in (-8.797,-8.527):
        b('Bench / shoe shelf rail',(-.239,yy,-2.984),(1.062,.043,.056),pine,.005)
    for j in range(9):
        b('Bench / open shoe shelf slat',(-.676+.110*j,-8.66,-2.951),(.098,.321,.021),pine2,.006)
    for i,(x,yy,xx,dy,h) in enumerate([(-.503,-8.691,.306,.22,.161),(-.152,-8.685,.363,.233,.113)]):
        ca=-2.651+h/2
        b('Parcel / closed corrugated carton',(x,yy,ca),(xx,dy,h),tan,.014,(0,0,.035*i))
        b('Parcel / center tape',(x,yy,ca+h/2+.002),(.041,dy+.006,.004),sienna,.001)
        for ye in (yy-dy/2-.002,yy+dy/2+.002):
            b('Parcel / tape folded down sides',(x,ye,ca+h*.277),(.041,.002,h*.45),sienna,.001)
        b('Parcel / manifest paper',(x+.06,yy+.030,ca+h/2+.004),(.077,.048,.004),pale,.0014)
        for k in range(10):
            b('Parcel / broken barcode',(x+.028+k*.0064,yy+.031,ca+h/2+.0067),(.0015+.001*(k%2),.034,.0009),ink,.00025)
    # U-shaped umbrella basket with grate instead of an opaque cylinder; sleeves and ferrules are separately editable.
    x,yy=1.32,-8.615
    for i in (0,1):
        for j in (0,1):
            b('Umbrella rack / tube upright',(x+.30*i,yy+.23*j,-2.837),(.020,.020,.503),dark,.004)
            b('Umbrella rack / rubber stud',(x+.30*i,yy+.23*j,-3.089),(.031,.031,.021),rubber,.005)
    for z in (-3.038,-2.606):
        for dx in (0,.30):b('Umbrella rack / short horizontal',(x+dx,yy+.114,z),(.018,.243,.018),dark,.004)
        for dy in (0,.23):b('Umbrella rack / long horizontal',(x+.151,yy+dy,z),(.318,.020,.018),dark,.004)
    for j in range(8):b('Umbrella rack / drain tray ribs',(x+.022+j*.038,yy+.114,-3.035),(.012,.226,.016),silver,.003)
    b('Umbrella rack / drip pan',(x+.150,yy+.113,-3.057),(.292,.218,.024),dark,.008)
    for dx,dy,dz,m in ((.056,.059,.074,blue),(.126,.183,.014,warn),(.264,.106,.151,rubber)):
        xx=x+dx;uy=yy+dy
        c.pipe('Umbrella / lacquered shaft',[(xx,uy,-3.027),(xx-.030,uy+.008,-2.536+dz),(xx-.034,uy+.011,-2.364+dz)],.008,dark)
        cyl('Umbrella / folded canopy',(xx-.017,uy+.006,-2.836+dz*.18),.032,.382,m,(.012,-.061,0),10)
        cyl('Umbrella / fastening band',(xx-.018,uy+.007,-2.823+dz*.18),.034,.022,m,(.012,-.061,0),14)
        cyl('Umbrella / brass ferrule',(xx,uy,-3.003),.012,.051,brass,None,14)
        z=-2.367+dz
        c.pipe('Umbrella / hooked handle',[(xx-.033,uy,z),(xx-.030,uy,z+.063),(xx-.009,uy,z+.090),(xx+.024,uy,z+.090),(xx+.046,uy,z+.071),(xx+.046,uy,z+.056)],.013,rubber)
    # Threshold and wet mat, total height below 9 mm; outside geometry will butt to x=2.216.
    c.section('08C  |  Ground entry · threshold / weather')
    y0=-7.15
    b('Entrance / interior shoe-off tile insert',(1.735,y0,Z+.002),(.812,1.108,.004),tile,.0018)
    b('Entrance / brushed aluminum cill',(2.157,y0,Z+.003),(.115,1.129,.006),silver,.0023)
    for j in range(3):
        b('Entrance / sill grip stripe',(2.116+.033*j,y0,Z+.006),(.006,1.108,.003),dark,.001)
    b('Entrance / dirt trap recess',(1.672,y0-.011,Z+.004),(.615,.839,.006),rubber,.002)
    for i in range(18):
        q=1.39+i*.032
        b('Entrance / channel brush pair',(q,y0-.010,Z+.008),(.011,.808,.004),rubber if i%3 else silver,.001)
    for i in range(3):
        b('Entrance / lateral aluminum tie',(1.665,y0+.282-.290*i,Z+.008),(.604,.012,.004),dark,.0015)
    # Mouth trim flanks the open aperture but never spans it below header.
    for yy in (-7.770,-6.531):
        b('Entrance / brushed door-jamb cladding',(2.133,yy,-2.029),(.167,.074,2.121),silver,.007)
        b('Entrance / weatherstrip beside jamb',(2.106,yy,-2.024),(.012,.024,2.105),rubber,.0022)
    b('Entrance / secured header',(2.133,y0,-.926),(.167,1.306,.068),silver,.005)
    b('Entrance / opal dusk sign',(2.051,y0,-.793),(.063,.283,.102),blue,.008)
    sign('Entrance / way out lettering','EXIT',(2.015,y0,-.793),.032,pale,face='-X')
    b('Entrance / night conduct plate',(2.041,-7.845,-1.607),(.027,.191,.170),a,.007)
    # Utility panel + fire bottle on a ground bracket. Measured dimensions are as visual objects, not specifications.
    c.section('08D  |  Ground entry · meter board / fixtures')
    for i in range(3):
        x=.978+.255*i
        b('Meter / utility chassis',(x,y+.066,-1.206),(.223,.121,.358),a,.011)
        b('Meter / black counter brow',(x,y+.133,-1.162),(.182,.028,.108),dark,.008)
        b('Meter / serial index pane',(x,y+.149,-1.147),(.134,.007,.047),glass,.004)
        sign('Meter / serial digits', '0'+str(24790+i*13),(x,y+.155,-1.147),.016,pale)
        dot('Meter / consumption wheel',x,y+.148,-1.192,.022,edge)
        b('Meter / calibration plate',(x,y+.134,-1.292),(.099,.010,.042),linen,.003)
        sign('Meter / independent panel ID',f'0{i+1}',(x,y+.141,-1.292),.019,ink)
        screws('Meter / slotted cover screw',y+.136,(x-.088,x+.088),(-1.312,))
        c.pipe('Meter / bent painted conduit',[(x,y+.046,-1.038),(x,y+.046,-.778),(x+.013,y+.046,-.704),(x+.14,y+.017,-.686),(x+.14,y-.030,-.686)],.011,blue)
        b('Meter / top conduit leg clip',(x,y+.060,-.876),(.042,.025,.023),silver,.003)
        b('Meter / floor-side conduit clip',(x,y+.058,-1.494),(.046,.025,.024),silver,.003)
        c.pipe('Meter / downward joint',[(x,y+.047,-1.388),(x,y+.046,-1.656),(x+.018,y+.047,-1.713),(x+.018,y-.031,-1.713)],.012,blue)
        cyl('Meter / porcelain wall penetration',(x+.018,y-.005,-1.714),.027,.022,a,(-p/2,0,0),24)
    b('Meter / common fitted wire duct',(1.386,y-.005,-.686),(.713,.053,.101),blue,.008)
    b('Meter / wall route junction',(1.648,y+.043,-.686),(.205,.123,.147),dark,.012)
    screws('Meter junction / edge screw',y+.118,(1.587,1.707),(-.649,-.729))
    x,yy=1.970,-8.76
    b('Emergency / rubber feet pan',(x,yy,-3.086),(.219,.207,.027),dark,.006)
    cyl('Emergency / bottle painted steel',(x,yy,-2.848),.078,.423,warn)
    cyl('Emergency / shoulder',(x,yy,-2.613),.054,.064,warn)
    cyl('Emergency / ground collar',(x,yy,-3.038),.084,.027,dark)
    cyl('Emergency / brass valve',(x,yy,-2.568),.031,.048,brass)
    b('Emergency / pin and lever',(x+.007,yy,-2.535),(.132,.042,.017),dark,.005,(0,-.14,0))
    c.pipe('Emergency / hose hanging in bracket',[(x+.03,yy,-2.56),(x+.100,yy,-2.604),(x+.114,yy+.019,-2.697),(x+.093,yy+.029,-2.804)],.012,rubber)
    b('Emergency / bottle face panel',(x,yy+.082,-2.844),(.088,.007,.134),pale,.004)
    sign('Emergency / bottle printing','ABC',(x,yy+.087,-2.836),.022,inkred)
    # Visible ceiling housing (not an area light by itself).
    for xx,yy in [(1.34,-7.440),(-.53,-7.970)]:
        b('Entry lamp / painted flange',(xx,yy,-.250),(.553,.179,.045),a,.009)
        b('Entry lamp / milky polycarbonate liner',(xx,yy,-.285),(.474,.133,.030),linen,.015)
        for dx in (-.228,.228):b('Entry lamp / dusk end cover',(xx+dx,yy,-.281),(.035,.149,.038),edge,.007)
    c.section('08E  |  Service room · two machines / shared wash')
    washer=c.mat('Service / yellowed washer fascia','ada995',.62,.20)
    teal=c.mat('Service / rain faded water blue','688283',.58,.20)
    pe=c.mat('Service / semimatte appliance porcelain','a7a694',.51,.09)
    zinc=c.mat('Service / satin tub alloy','858f8b',.42,.64)
    slate=c.mat('Service / cabinet strip slate','727f74',.71)
    green=c.mat('Service / moss plastic','586852',.68)
    g=c.mat('Service / thick indigo inspection lens','85a8ac',.21,.08)
    gn=g.node_tree.nodes.get('Principled BSDF');gn.inputs['Alpha'].default_value=.44
    g.surface_render_method='DITHERED'
    brickm=[c.mat('Service / old porcelain shade '+str(i),h,.68) for i,h in enumerate(('aaa58c','a59e86','b3ac95','999882','a5a18d'))]
    gr=c.mat('Service / old mineral tile grout','777a69',.91)
    b('Service / inset tiling substrate',(-4.836,-6.745,-2.191),(.033,3.31,1.472),gr,.006)
    for row in range(9):
        for col in range(21):
            b('Service / laid mottled porcelain tile',(-4.817,-8.316+.1570*col,-2.847+.1625*row),(.015,.1535,.1585),brickm[rng.randrange(len(brickm))],.0014)
    b('Service / tile finish molding',(-4.814,-6.748,-1.444),(.027,3.34,.040),pe,.009)
    def ring(n,xc,yc,zc,inner,outer,d,m):
        t=math.tau;N=48
        v=[(x,yc+r*math.cos(i*t/N),zc+r*math.sin(i*t/N)) for x in (xc-d/2,xc+d/2) for r in (inner,outer) for i in range(N)]
        fs=[]
        for i in range(N):
            j=(i+1)%N
            fs.extend([(i,j,N+j,N+i),(N+i,N+j,3*N+j,3*N+i),(3*N+i,3*N+j,2*N+j,2*N+i),(2*N+i,2*N+j,j,i)])
        return c.mesh(n,v,fs,m,bevel=.003)
    for j,yy in enumerate((-7.523,-6.634)):
        x=-4.477; fr=-4.155; z=-2.632
        for wx in (-4.708,-4.242):
            for wd in (-.238,.238):
                cyl('Laundry / vibration foot',(wx,yy+wd,-3.076),.042,.048,rubber,None,24)
        b('Laundry / original enameling deep machine',(x,yy,z),(.62,.686,.843),washer,.035)
        b('Laundry / separately folded face lip',(fr,yy,z),(.063,.664,.808),pe,.023)
        b('Laundry / drum panel shadow',(fr+.036,yy,z-.068),(.012,.528,.494),dark,.015)
        ring('Laundry / rubber bellows and gasket',fr+.071,yy,z-.063,.177,.235,.064,rubber)
        ring('Laundry / rounded chrome portal',fr+.106,yy,z-.063,.176,.212,.037,zinc)
        cyl('Laundry / recessed steel drum disk',(fr+.058,yy,z-.063),.183,.018,teal,(0,p/2,0),48)
        ring('Laundry / stamped inner drum throat',fr+.077,yy,z-.063,.137,.177,.017,zinc)
        for i in range(42):
            k=i*math.tau/42
            r=.144
            cyl('Laundry / drum perforation',(fr+.088,yy+r*math.cos(k),z-.063+r*math.sin(k)),.0034,.004,dark,(0,p/2,0),10)
        cyl('Laundry / sealed translucent porthole lens',(fr+.108,yy,z-.063),.177,.017,g,(0,p/2,0),48)
        ring('Laundry / inner shadow lip',fr+.120,yy,z-.063,.159,.174,.009,teal)
        b('Laundry / handle housing',(fr+.128,yy+.182,z-.034),(.072,.071,.045),washer,.012)
        b('Laundry / programmer panel',(fr+.040,yy,z+.285),(.029,.543,.101),teal if j else slate,.013)
        b('Laundry / detergent pull',(fr+.057,yy-.151,z+.285),(.026,.174,.040),pe,.009)
        cyl('Laundry / dial backing',(fr+.064,yy+.174,z+.284),.038,.019,dark,(0,p/2,0),32)
        cyl('Laundry / dial',(fr+.081,yy+.174,z+.284),.033,.025,silver,(0,p/2,0),32)
        b('Laundry / red dial indexing',((fr+.095),yy+.174,z+.304),(.002,.004,.017),inkred,.001)
        for j1 in range(3):
            cyl('Laundry / small push button',(fr+.063,yy+.025+j1*.028,z+.281),.007,.016,pale,(0,p/2,0),16)
        sign('Laundry / model enamel badge', 'CLEAN WASH' if j else 'NATIONAL  4.2',(fr+.059,yy-.104,z+.341),.017,ink,face='+X')
        b('Laundry / coin notice',(fr+.040,yy-.149,z+.383),(.007,.217,.060),pale,.003)
        sign('Laundry / coin notice print','100 YEN',(fr+.047,yy-.149,z+.380),.023,inkred,face='+X')
        for k in range(5):
            b('Laundry / lower cabinet drain slots',(fr+.035,yy+.148+k*.020,z-.318),(.007,.009,.046),dark,.002)
        c.pipe('Laundry / water feed hose',[(-4.800,yy-.213,-2.061),(-4.777,yy-.222,-2.413),(-4.716,yy-.227,-2.595)],.013,teal)
        c.pipe('Laundry / trap discharge',[(-4.748,yy+.235,-2.832),(-4.811,yy+.235,-2.925),(-4.814,yy+.235,-3.083)],.021,rubber)
        c.bar('Laundry / wall tap body',(-4.834,yy-.211,-2.055),(-4.751,yy-.211,-2.055),.020,zinc)
        c.bar('Laundry / valve spindle',(-4.766,yy-.211,-2.055),(-4.766,yy-.211,-2.017),.013,zinc)
        b('Laundry / marked tap cap',(-4.766,yy-.211,-2.018),(.074,.025,.015),teal,.005)
    # Open utility basin, physical depth, rim and drain. White metal shelf grounded under it.
    yy=-5.501; xc=-4.409
    for x in (-4.666,-4.151):
        for yq in (yy-.311,yy+.311):
            b('Sink / angle-iron stand',(x,yq,-2.722),(.038,.039,.738),zinc,.006)
            b('Sink / screw-in foot',(x,yq,-3.090),(.055,.056,.019),rubber,.003)
    b('Sink / pressed tray under pan',(xc,yy,-2.969),(.510,.606,.019),zinc,.006)
    b('Sink / shallow floor of basin',(xc,yy,-2.452),(.566,.647,.057),zinc,.014)
    for x in (-4.675,-4.143):
        b('Sink / deep welded basin side',(x,yy,-2.369),(.041,.651,.162),zinc,.012)
        b('Sink / folded edge lip',(x,yy,-2.281),(.048,.675,.025),zinc,.009)
    for yq in (yy-.315,yy+.315):
        b('Sink / deep basin cross wall',(xc,yq,-2.369),(.590,.037,.167),zinc,.010)
        b('Sink / cross wall flange',(xc,yq,-2.280),(.598,.044,.024),zinc,.012)
    cyl('Sink / functional drain grate',(xc+.09,yy,-2.419),.045,.009,zinc,None,32)
    for k in range(9):
        q=k*math.tau/9
        cyl('Sink / punched drainage holes',(xc+.09+.031*math.cos(q),yy+.031*math.sin(q),-2.413),.005,.004,dark,None,12)
    c.pipe('Sink / exposed U-trap',[(xc+.09,yy,-2.479),(xc+.09,yy,-2.670),(xc+.03,yy,-2.732),(xc-.034,yy,-2.713),(xc-.049,yy,-2.645),(xc-.363,yy,-2.644)],.025,zinc)
    b('Sink / glazed backsplash',(-4.809,yy,-2.106),(.041,.732,.317),pe,.012)
    c.pipe('Sink / swan-neck faucet',[(-4.743,yy,-2.146),(-4.735,yy,-1.995),(-4.651,yy,-1.942),(-4.524,yy,-1.984),(-4.485,yy,-2.033)],.017,zinc)
    c.bar('Sink / faucet mounting stud',(-4.781,yy,-2.127),(-4.731,yy,-2.127),.026,zinc)
    for d in (-1,1):
        c.bar('Sink / independent valve',(-4.781,yy+d*.134,-2.127),(-4.715,yy+d*.134,-2.127),.018,zinc)
        cyl('Sink / valve color disk',(-4.700,yy+d*.134,-2.127),.019,.013,teal if d>0 else warn,(0,p/2,0),24)
    b('Sink / hand-soap dish',(-4.616,yy+.225,-2.263),(.139,.105,.018),blue,.009)
    b('Sink / worn bar of soap',(-4.603,yy+.225,-2.246),(.089,.067,.028),pale,.013)
    # Steel shelf at back, with separate dry towels and card boxes. Keep the east entry approach untouched.
    for q in (-4.72,-3.782):
        for ds in (-8.811,-8.411):
            b('Store / gray angle upright',(q,ds,-2.300),(.032,.030,1.583),slate,.004)
            b('Store / shelf rubber boot',(q,ds,-3.083),(.045,.044,.031),rubber,.004)
    for h in (-2.955,-2.551,-2.132,-1.696):
        b('Store / storage shelf',( -4.254,-8.612,h),(.963,.422,.035),slate,.007)
        for i in range(33):
            b('Store / rim web relief',(-4.721+.028*i,-8.396,h-.016),(.008,.012,.020),slate,.002)
    for k in range(4):
        b('Store / individually folded cream shop towel',(-4.417,-8.575,-2.107+.035*k),(.344-.012*k,.213,.032),linen if k%2 else pale,.014,(0,0,.037*k))
    for i in range(3):
        x=-4.539+.252*i
        b('Store / laundry powder package',(x,-8.592,-2.410),(.190,.225,.243),tan if i%2 else blue,.012)
        b('Store / wraparound packaging paper',(x,-8.476,-2.410),(.161,.008,.184),pale if i%2 else linen,.004)
        sign('Store / carton ink press','SOAP' if i%2 else 'WASH',(x,-8.470,-2.394),.032,inkred)
    b('Store / deep water pail base',(-3.648,-8.391,-3.073),(.245,.223,.042),teal,.010)
    for x in (-3.754,-3.543):b('Store / pail side', (x,-8.391,-2.973),(.018,.213,.200),teal,.009)
    for yq in (-8.494,-8.289):b('Store / pail returns',(-3.646,yq,-2.973),(.223,.018,.200),teal,.009)
    c.pipe('Store / bail wire on hinges',[(-3.755,-8.381,-2.885),(-3.728,-8.383,-2.768),(-3.641,-8.383,-2.724),(-3.565,-8.383,-2.773),(-3.543,-8.383,-2.883)],.006,zinc)
    c.bar('Store / broom handle',(-3.448,-8.502,-2.927),(-3.559,-8.788,-1.536),.012,pine2)
    b('Store / broom brush head',(-3.415,-8.491,-2.953),(.248,.064,.128),pine,.012,(.10,0,.05))
    for k in range(19):
        c.bar('Store / tampico bristle bunch',(-3.524+k*.0123,-8.497,-2.979),(-3.529+k*.013,-8.496,-3.090),.004,green,8,.0008)
    b('Service / work notice wall backing',(-4.802,-5.051,-1.646),(.053,.353,.492),pine,.011)
    b('Service / wash instructions yellowed card',(-4.766,-5.051,-1.661),(.012,.304,.414),pale,.006)
    sign('Service / printed wash notice title','LAUNDRY',(-4.757,-5.051,-1.509),.034,inkred,'+X')
    for k in range(12):
        w=.128+rng.random()*.127
        b('Service / rule printed rows',(-4.757,-5.173+w*.5,-1.530-k*.023),(.002,w,.002),ink,.0006)
    lamp=c.glow('Entry / mild warm diffuser','e6d3a9',1.9)
    for (xx,yy,watt) in [(1.34,-7.440,12.5),(-.53,-7.970,8.0)]:
        b('Entry lamp / lit optical inset',(xx,yy,-.302),(.408,.095,.006),lamp,.005)
        c.area('Entry lamp / local tungsten falloff',(xx,yy,-.314),(xx-.087,yy-.14,-2.75),.43,watt,'f1d09e',.12)
    for (xx,yy,watt) in [(-3.77,-6.845,20.0),(-3.79,-5.42,14.7)]:
        b('Laundry / tube housing',(xx,yy,-.250),(.22,.723,.043),pe,.012)
        b('Laundry / linear opal bulb',(xx,yy,-.282),(.109,.677,.027),lamp,.012)
        c.area('Laundry / local soft falloff',(xx,yy,-.301),(xx-.25,yy,-2.45),.68,watt,'e0d7be',.11)
    c.area('Laundry / reflected hallway dusk',(-2.21,-7.584,-1.38),(-4.13,-6.912,-2.74),.77,4.20,'a1b7cc',.43)
    return {'lobby':'mailboxes, notice press, parcel bench, umbrella stand, meter conduits, emergency bottle, drainage and open threshold','entry_lane_y':-7.15,'floor_z':Z,'exit_jamb_min_max_y':[-7.733,-6.568],'fixture_approach_clear':True}
