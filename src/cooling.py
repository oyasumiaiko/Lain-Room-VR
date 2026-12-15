"""Actual continuous routed ducts, metal unions, loom ties and floor-level returns."""
section('20  •  Chiller | service tank & pump')
def gauge(p,r,rot=0):
    with group('Manometer',p,rot):
        cyl('Instrument case',(0,0,0),r,r*.44,brass,'Y',40,r*.054)
        cyl('Instrument face',(0,-r*.239,0),r*.898,r*.033,paper,'Y',40)
        torus('Bezel',(0,-r*.271,0),r*.918,r*.072,steel,'Y',40)
        for k in range(31):
            a=deg(-126+252*k/30)
            rod('Scale',(r*.795*sin(a),-r*.262,r*.795*cos(a)),(r*(.588 if not k%5 else .699)*sin(a),-r*.263,r*(.588 if not k%5 else .699)*cos(a)),r*(.015 if not k%5 else .008),oxred if k>24 else black,5)
        a=rr(-.8,.46)
        rod('Needle',(-r*.164*sin(a),-r*.274,-r*.164*cos(a)),(r*.69*sin(a),-r*.274,r*.69*cos(a)),r*.025,oxred,7)
        cyl('Gudgeon',(0,-r*.283,0),r*.077,r*.04,black,'Y',14)
        label((0,-r*.269,-r*.33),r*.67,21)
def ferrule(p,ax='Z',r=.024,h=.054):
    alpha={'Y':V((0,-1,0)),'X':V((1,0,0)),'Z':V((0,0,1))}[ax]
    cyl('Ferrule',p,r,h,nickel,ax,28,.002)
    for s in (-1,1):
        cyl('Compression nut',V(p)+alpha*(s*h*.364),r*1.161,h*.292,brass,ax,8,.0013)
        torus('Rubber seal',V(p)+alpha*(s*h*.173),r,.0019,rubber,ax,24)
def valve(p,r):
    cyl('Valve  /  stepped stem',p,r*.191,.081,brass,'Y',16,w=.002)
    x,y,z=p
    torus('Valve  /  handwheel',(x,y-.047,z),r,.0068,oxred,'Y',32)
    for k in range(5):
        t=k*tau/5
        rod('Wheel  /  spoke',(x,y-.041,z),(x+r*sin(t),y-.047,z+r*cos(t)),.00385,red)
    cyl('Wheel  /  retaining nut',(x,y-.046,z),.011,.015,nickel,'Y',8,.001)
# Side return rack, in the short space between the door and the first display.
with group('CH-04  /  water return',(-1.713,-1.445,0),.2618):
    for sx in (-1,1):
        for sy0 in (-1,1):
            box('Mount  /  foot',(sx*.202,sy0*.235,.031),(.048,.049,.062),rubber,.004)
            box('Stand  /  angle',(sx*.202,sy0*.235,.519),(.028,.026,.914),slate,.002)
    for z in [.067,.547,.968]:
        box('Chiller  /  plate',(0,0,z),(.465,.518,.029),slate,.003)
        for sx in [-1,1]:screw((sx*.203,-.261,z),.0054)
    box('Chiller  /  heat exchanger',(0,0,.309),(.377,.433,.435),shellblue,.011)
    fan('Radiator  /  extractor',(0,-.217,.333),.156,0,slate,True)
    label((-.028,-.218,.121),.134,1)
    for sx in [-1,1]:vents('Exchanger  /  fins',(sx*.189,0,.324),(.319,.334),23,slate,'X' if sx==1 else '-X',True)
    for i in [-1,1]:
        x=.099*i
        cyl('Expansion bottle',(x,0,.761),.079,.368,coolant,n=32,w=.012)
        cyl('Sight  /  reservoir',(x,0,.761),.081,.369,glass,n=36,w=.01)
        for z in [.59,.923]:
            cyl('End cap',(x,0,z),.088,.034,slate,n=28,w=.004)
            torus('Seal',(x,0,z+.005),.088,.003,steel,n=28)
        for z in [.668,.846]:cyl('Steel band',(x,0,z),.084,.015,brushed,n=28,w=.001)
        for k in range(9):
            box('Sight division',(x,-.082,.677+k*.019),(.025 if k%4==0 else .015,.001,.002),paper)
        ferrule((x,0,1.006),'Z',.035,.06)
    for i in range(2):
        x=(i-.5)*.214
        rod('Regulator line',(x,-.082,.796),(x,-.207,.796),.016,oxide)
        gauge((x,-.219,.792),.068)
        valve((x,-.185,.636),.046)
        rod('Cutoff riser',(x,-.147,.548),(x,-.147,.795),.017,oxide)
        ferrule((x,-.147,.636),'Y',.026)
    for i in (-1,1):
        sweep('Brazed riser',[(i*.116,.18,.399),(i*.115,.213,.493),(i*.11,.213,.83),(i*.104,.138,.894),(i*.1,.044,.895)],.014,oxide,14,7)
        ferrule((i*.111,.215,.695),'Z',.021)
# Plasma-blue transparent tubing and a physically mounted overhead pipe system.
section('21  •  Air & water | suspended conduit')
def hose(p,r,m,interval=.028,name='Conduit',rib=.102):
    sweep(name,p,r,m,16,9,interval,rib)
    for a,b in [(p[0],p[1]),(p[-1],p[-2])]:
        start=V(a);d=(V(b)-start).normalized()
        for off,l,mat0,rad in [(.013,.026,slate,1.15),(.033,.014,brushed,1.168),(.045,.01,black,1.092)]:
            rod('Crimp ring',start+d*(off-l/2),start+d*(off+l/2),r*rad,mat0,24,.0018)
# Each route has a distinct job and endpoint.
hose([(-1.84,1.765,2.127),(-1.834,1.754,2.26),(-1.74,1.53,2.377),(-1.74,1.06,2.31),(-1.714,.72,2.126),(-1.68,.486,1.869),(-1.688,.441,1.77)],.066,ductblack,.032,'Exhaust  /  west riser')
hose([(-1.654,1.765,2.127),(-1.648,1.719,2.293),(-1.527,1.516,2.37),(-1.181,1.426,2.29),(-.798,1.433,1.852),(-.522,1.563,1.772),(-.358,1.694,1.995),(-.199,1.905,2.08),(.018,1.996,1.997),(.015,1.991,1.89)],.052,duct,.023,'Exhaust  /  processor feed')
hose([(-1.46,1.758,2.127),(-1.46,1.737,2.305),(-1.242,1.637,2.422),(-.771,1.55,2.384),(-.273,1.663,2.283),(.247,1.663,2.244),(.588,1.691,2.189),(.784,1.866,2.123),(.959,2.076,2.2),(1.282,2.134,2.298),(1.596,2.135,2.232),(1.683,2.099,2.02),(1.684,2.107,1.663),(1.656,2.071,1.241),(1.611,2.029,.801),(1.566,1.821,.561)],.064,ductblack,.031,'Exhaust  /  window return')
hose([(-1.273,1.765,2.127),(-1.253,1.714,2.219),(-1.056,1.668,2.194),(-.934,1.587,1.866),(-.945,1.416,1.503),(-.885,1.309,1.239),(-.819,1.284,1.006),(-.815,1.281,.86)],.053,ductsilver,.022,'Air  /  compressor')
hose([(-1.268,.253,1.727),(-1.305,.318,1.95),(-1.302,.411,2.194),(-1.432,.508,2.335),(-1.756,.486,2.356),(-1.869,.165,2.314),(-1.868,-.381,2.246),(-1.839,-.885,2.245),(-1.813,-1.27,2.088),(-1.804,-1.422,1.853),(-1.814,-1.459,1.338),(-1.807,-1.471,1.019)],.047,duct,.026,'Return  /  main condenser')
# Correctly support the exposed end of the auxiliary west riser.
sweep('West feed adapter',[(-1.268,.253,1.727),(-1.30,.256,1.699),(-1.376,.263,1.698)],.043,slate,14,6)
box('Intake plate',(-1.387,.263,1.698),(.022,.116,.112),nickel,.004)
for i in range(2):
    x=-1.979+.051*i
    sweep('Wall  /  pipe',[(x,-1.417,.24),(x,-1.435,.6),(x,-1.435,1.766),(x,-1.432,2.099),(x,-1.32,2.21+i*.05),(x,-.635,2.234+i*.05),(x,.325,2.234+i*.05),(x,1.408,2.223+i*.05),(x,1.849,2.15),(x,1.91,1.576)],.0157,[oxide,brushed][i],14,5)
    for z in [.467,1.158,1.729,2.013]:ferrule((x,-1.435,z),'Z',.021)
    for y in [-.99,-.251,.583,1.34]:ferrule((x,y,2.234+i*.05),'Y',.021)
for y in [-1.218,-.548,.156,.815,1.394]:
    box('Cantilever',(-1.895,y,2.165),(.303,.039,.023),slate,.003)
    box('Wall plate',(-2.036,y,2.251),(.034,.068,.25),slate,.004)
    rod('Angle brace',(-2.025,y,2.065),(-1.77,y,2.163),.011,nickel)
    for z in [2.159,2.34]:screw((-2.016,y,z),.0064,'X')
for x,y,z0 in [(-1.51,1.5,2.39),(-.738,1.546,2.4),(.519,1.692,2.198),(1.427,2.128,2.327)]:
    rod('Threaded drop',(x,y,H),(x,y,z0),.007,brushed)
    cyl('Plate',(x,y,H-.009),.042,.018,brushed,n=22,w=.002)
    torus('Sling',(x,y,z0-.018),.073,.0061,slate,'X',26,7)
# Bundles use shared routing stations, but separate twists and sag per conductor.
def loom(name,stations,n=7,radius=.022,rmin=.003,rmax=.009,materials=None,fasteners=()):
    if materials is None:materials=[wire,wire,wire,wire2,wire2,wire,wire3,teal]
    ps=[V(p) for p in stations];norms=[];u=None
    for k,p in enumerate(ps):
        along=(ps[min(k+1,len(ps)-1)]-ps[max(0,k-1)]).normalized()
        u=along.orthogonal().normalized() if u is None else (u-u.dot(along)*along).normalized()
        if u.length<.5:u=along.orthogonal().normalized()
        v=along.cross(u).normalized();norms.append((u,v,along))
    for j in range(n):
        rho=radius*(.43+.57*sqrt((j+1)/n));theta=tau*(j+.2)/n;P0=[]
        for k,(p,(u,v,along)) in enumerate(zip(ps,norms)):
            a=theta+k*.29+.207*sin(k*.7+j*.19)
            droop=(.97+.074*sin(k+j)) if k in fasteners or k in (0,len(ps)-1) else (1.14+.21*sin(j*2.1+k))
            q=p+(u*cos(a)+v*sin(a))*rho*droop
            P0.append(q)
        sweep(name,P0,rr(rmin,rmax),pick(materials),8,7)
    for k in fasteners:
        p=ps[k];a=norms[k][2]
        rod('Cable tie',p-a*.0068,p+a*.0068,radius+rmax+.001,pick([zipmat,rubber,wire3]),16,.0006)
        box('Tie head',p+norms[k][0]*(radius+rmax),(.007,.008,.009),zipmat,.001)
section('22  •  Overhead circuits | cable ladders')
loom('Loom  /  wall tray',[(-1.901,-1.545,.827),(-1.929,-1.557,1.309),(-1.943,-1.516,1.909),(-1.939,-1.314,2.119),(-1.926,-.933,2.131),(-1.896,-.563,2.013),(-1.847,-.134,1.971),(-1.836,.362,2.103),(-1.825,.691,2.196),(-1.63,.962,2.046),(-1.51,1.136,1.855),(-1.466,1.292,1.766),(-1.391,1.574,1.819),(-1.345,1.68,1.851)],11,.039,.004,.011,fasteners=[1,2,4,7,9,12])
loom('Loom  /  overhead backplane',[(-1.674,.57,1.769),(-1.661,.641,2.02),(-1.633,.832,2.236),(-1.407,1.089,2.184),(-1.11,1.285,1.998),(-.839,1.475,1.98),(-.543,1.69,2.119),(-.467,1.957,2.302),(-.157,2.049,2.356),(.304,2.031,2.33),(.735,2.005,2.054),(.884,2.17,1.727),(.871,2.188,1.462),(.889,2.167,.992)],10,.032,.004,.0085,fasteners=[1,3,6,8,11])
loom('Loom  /  terminal bus',[(-.99,1.281,.856),(-1.057,1.299,1.241),(-.976,1.279,1.606),(-.866,1.423,1.708),(-.63,1.673,1.64),(-.418,1.766,1.465),(-.26,1.788,1.401),(.076,1.969,1.22),(.199,2.061,1.03),(.276,2.09,.759)],8,.024,.004,.0085,fasteners=[1,4,6,8])
loom('Loom  /  video & power',[(.415,2.119,1.917),(.62,2.15,1.828),(.677,2.135,1.596),(.637,1.997,1.425),(.596,1.928,1.169),(.642,1.876,.877),(.66,1.889,.799),(.745,1.996,.777),(.842,2.092,.804),(.941,2.099,.978)],5,.014,.003,.0064,fasteners=[2,5,8])
loom('Loom  /  interface',[(-.299,1.801,1.735),(-.357,1.659,1.64),(-.401,1.547,1.478),(-.438,1.533,1.107),(-.439,1.547,.657),(-.329,1.607,.466),(-.226,1.601,.296),(-.05,1.74,.224),(.225,1.936,.301),(.241,2.053,.49)],7,.019,.004,.0079,fasteners=[1,3,5,7])
loom('Loom  /  return drops',[(.914,2.108,1.745),(1.131,2.127,1.681),(1.301,2.045,1.442),(1.304,2.013,1.036),(1.241,1.991,.809),(1.233,1.769,.479),(1.256,1.524,.086),(1.109,1.394,.055),(1.009,1.518,.042),(.951,1.843,.038),(.813,1.997,.059),(.749,2.005,.409)],7,.025,.005,.009,fasteners=[1,3,5,8])
# Counterweighted loose loops: real endpoints on the rack, no isolated floating rings.
for i in range(6):
    oy=rr(-.042,.06);z=rr(1.346,1.99)
    sweep('Slack  /  service loop',[(-1.802+i*.078,1.673,2.076),(-1.807+i*.078,1.522+oy,2.125),(-1.725+i*.083,1.421+oy,z+.14),(-1.61+i*.082,1.429+oy,z),(-1.401+i*.085,1.489+oy,z+.077),(-1.298+i*.07,1.651+oy,2.143),(-1.214+i*.069,1.942,2.229),(-1.139+i*.075,2.116,1.966)],rr(.004,.009),pick([wire,wire2,wire,wire3]),8,7)
for j in range(5):
    y0=-.707+.169*j
    sweep('Side bank  /  feed',[(-1.96,y0-.301,1.022),(-1.867,y0-.248,1.357),(-1.788,y0-.162,1.76),(-1.742,y0-.03,1.97+rr(-.062,.142)),(-1.714,y0+.164,1.916),(-1.721,y0+.339,1.69-rr(.13,.26)),(-1.912,y0+.483,1.478),(-1.983,y0+.492,1.445)],rr(.007,.012),pick([wire,wire2,wire,red]),8,7)
# Heavy loop on the pump, with a hot return below the service tank.
hose([(-1.61,-1.419,1.007),(-1.563,-1.426,1.141),(-1.407,-1.414,1.213),(-1.236,-1.35,1.08),(-1.151,-1.15,.782),(-1.041,-.907,.534),(-1.005,-.648,.347),(-1.074,-.558,.183),(-1.157,-.535,.134),(-1.276,-.535,.134)],.028,red,.018,'Heated line',.042)
# Warmer copper pipes, coiled sensor wire and diagnostic tubing on the compressor.
for j in range(2):
    y=.842+.345*j
    sweep('Copper  /  side drain',[(-.535-.052*j,y,.277),(-.418,y,.278),(-.412,y-.025,.346),(-.423,y-.067,.534),(-.462,y-.07,.706),(-.502-.044*j,y-.045,.754)],.012,oxide,12,5)
    ferrule((-.418,y-.038,.418),'Z',.016,.045)
for j in range(4):
    y=.978+.037*j
    sweep('Inspection leads',[(-.524,y,.191),(-.41,y,.237),(-.407,y-.058,.316),(-.468,y-.115,.433),(-.516,y-.081,.442)],.0036,[red,wire,amber,wire3][j],7,6)
section('23  •  Floor | heavy and signal leads')
# Contact points are at the outside radius. The meandering entrance-to-desk walking lane remains clear.
def floorlead(name,points,r,mat0,phase=0):
    # Planar spline plus lifted control points for cable crossings. Clamp to finished floor.
    p=[(d[0],d[1],r+.0015+(.0 if len(d)<3 else d[2])) for d in points]
    ps=catmull(p,7)
    for i,c in enumerate(ps):c.z=max(r+.0005,c.z)
    sweep(name,ps,r,mat0,9 if r<.009 else 12,0)
floorlead('Rubber  /  main return',[(-1.507,-1.543,.219),(-1.372,-1.517,.146),(-1.178,-1.524,.01),(-.927,-1.531),(-.739,-1.434),(-.793,-1.154),(-.994,-.887),(-.988,-.613),(-1.127,-.377),(-1.009,-.149),(-.746,.136),(-.63,.318,.009),(-.63,.48,.081),(-.659,.627,.177)],.026,wire)
floorlead('Rubber  /  sleeve',[(-1.276,.589,.134),(-1.213,.502,.078),(-1.088,.349),(-1.064,.19),(-1.119,.055),(-1.252,-.216,.036),(-1.138,-.374,.052),(-.882,-.445),(-.69,-.628),(-.693,-.86),(-.813,-.925),(-.945,-.831,.033),(-1.212,-.654),(-1.276,-.641,.132)],.018,wire2)
floorlead('Trunk  /  desk',[(-.751,1.307,.41),(-.528,1.203,.114),(-.353,1.13),(-.287,.79),(-.322,.539),(-.209,.366),(-.042,.298),(.04,.39),(-.011,.53),(-.094,.855),(-.044,1.239),(.166,1.54),(.227,1.762,.129),(.218,1.917,.542)],.0165,wire)
floorlead('Braided return',[(-1.276,-.327,.134),(-1.203,-.299,.149),(-1.105,-.221,.071),(-.836,-.164),(-.667,.115,.034),(-.559,.238),(-.461,.414),(-.391,.516),(-.34,.614),(-.389,.736,.054),(-.588,.76,.204)],.0115,wire3)
for i in range(14):
    side=-1 if i%2 else 1;cx=rr(-1.23,-.596);cy=rr(-1.253,.169);a=rr(.116,.266);b=rr(.105,.245)
    phase=rr(-pi,pi);n=rr(.72,1.23)*tau;rr0=rr(.0034,.0082)
    pts=[(-1.275,-.242+.044*i,.134),(-1.225,-.245+.044*i,.084),(-1.183,rr(-.672,.228),.052)]
    pts+=[(cx+a*cos(phase+n*j/12),cy+b*sin(phase+n*j/12),(.024 if j in [0,11,12] else .007)*odds()) for j in range(13)]
    pts+=[(-1.018+rr(-.092,.17),.319+rr(-.103,.122),rr(0,.05)),(-1.065+.0173*i,.625+.00265*i,.0965)]
    floorlead('Signal  /  loose coil',pts,rr0,pick([wire,wire,wire,wire2,wire2,wire3,teal]))
for i in range(8):
    x=rr(.836,1.296);y=rr(.548,1.163);ang=rr(-1.45,1.45)
    pts=[(1.475+rr(-.199,.096),1.595,rr(.058,.27)),(1.306,1.348,.028)]
    pts+=[(x+.155*cos(ang+tau*j/10),y+.176*sin(ang+tau*j/10),.012*odds()) for j in range(11)]
    pts+=[(.833+rr(-.126,.121),1.356,.032),(.722+rr(-.041,.162),1.753,.309)]
    floorlead('Signal  /  SCSI return',pts,rr(.004,.0084),pick([wire,wire,wire2,wire3,wire]))
for i in range(6):
    x=rr(-.402,.026)
    pts=[(-.646,1.275,.36),(-.438,1.343,.141),(x,1.015,.014),(x+.09,.836),(x+.021,.678),(x-.148,.61),(x-.203,.849,.026),(x-.093,1.052),(x+.128,1.345),(x+.192,1.589,.032),(x+.22,1.882,.161),(x+.298,2.027,.51)]
    floorlead('Signal  /  console tail',pts,rr(.004,.0093),pick([wire,wire2,wire,wire3,red]))
