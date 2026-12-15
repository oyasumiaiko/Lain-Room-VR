# Main worktop, standalone enclosures and original late-1990s peripherals.
section('10  •  NAVI | desk, controls & chair')
desk=.749
with group('Writing desk  /  stained oak',(.407,1.808,0)):
    box('Worktop',(0,0,desk-.022),(1.533,.795,.044),wood,.009,seg=5,grain=(1.7,1.25,.54,.35))
    box('Veneer bullnose',(0,-.396,desk-.022),(1.526,.012,.028),darkwood,.004,grain=(-.65,1.41))
    for s in [-1,1]:
        box('Desk  /  end panel',(s*.713,0,.352),(.037,.703,.704),wood,.004,grain=(1.21,1.34))
        box('Leveler',(s*.713,0,.019),(.044,.71,.026),darkwood,.004,grain=(-.82,1.48))
        box('Desk  /  runner',(s*.716,0,.708),(.098,.701,.037),darkwood,.004,grain=(-.65,1.85))
    box('Modesty panel',(0,.321,.497),(1.407,.028,.401),darkwood,.003,grain=(1.,1.21))
    box('Cable tray  /  bottom',(0,.225,.51),(1.301,.184,.031),slate,.003)
    box('Cable tray  /  rail',(0,.143,.554),(1.301,.013,.071),slate,.003)
    for d in [-1,1]:
        box('Cable tray  /  hanger',(d*.613,.205,.61),(.024,.021,.19),brushed,.003)
    box('Knee rail',(0,-.309,.68),(1.41,.078,.055),darkwood,.004,grain=(-.57,1.27))
    box('Drawer pedestal',(.511,-.051,.347),(.338,.57,.663),darkwood,.005,grain=(1.13,1.27))
    for k in range(4):
        z=.139+.15*k
        box('Drawer',(.51,-.346,z),(.323,.029,.139),wood,.0035,grain=(-.62,1.515))
        box('Pull plate',(.51,-.363,z+.013),(.115,.005,.025),slate,.001)
        sweep('Pull',[(.455,-.364,z+.014),(.455,-.389,z+.014),(.565,-.389,z+.014),(.565,-.364,z+.014)],.006,brushed,10,4)
        for x in [.468,.552]:screw((x,-.367,z+.013),.003)
    box('Utility drawer',(-.207,-.349,.668),(.939,.036,.072),wood,.004,grain=(-.61,1.2))
    box('Tang',(-.207,-.375,.667),(.172,.021,.014),nickel,.003)
    for sx in [-1,1]:cyl('Cable grommet',(sx*.534,.278,desk+.001),.032,.004,black,n=36,w=.001)
crt('NAVI  /  19-inch main',(.327,1.709,desk),.517,-.043,0,ivory,0)
# Side monitor and tower stacks follow the stair-step silhouette of the reference.
for j in range(3):avunit('Desktop  /  SCSI unit %02d'%j,(-.126,1.716,desk+.098*j),.344,.411,.098,.012,[casing,ash,cream][j],j)
crt('Sub monitor  /  terminal',(-.117,1.688,desk+.294),.331,.153,1,grey,2)
tower('Main  /  tachibana',(.918,1.617,desk),-.045,.247,.551,.458,casing,0)
box('Network & tone generator',(.932,1.852,desk+.584),(.208,.28,.066),slate,.004)
for j in range(8):lightdot((.864+j*.018,1.71,desk+.584),.0027,pick([led0,ledg,leda]))
label((.918,1.7095,desk+.607),.079,3)
# Industrial metal shelf behind main display with additional drives.
for x in (-.285,1.11):
    for y in (2.163,1.81):
        box('Bridge upright',(x,y,1.13),(.023,.024,.758),slate,.002)
        box('Bridge foot',(x,y,desk+.008),(.055,.063,.016),nickel,.002)
    box('Bridge angle',(x,1.962,1.493),(.042,.42,.034),slate,.002)
box('Upper bridge',(.412,1.984,1.529),(1.461,.457,.039),darkwood,.004,grain=(-1.21,1.82))
box('Upper bridge  /  aluminum edge',(.412,1.758,1.531),(1.462,.009,.021),brushed,.002)
for j in range(4):
    avunit('Bridge  /  storage '+str(j+1),(-.058,1.803,1.549+j*.086),.416,.351,.086,.0,[cream,ivory,ash,cream][j],j)
for i in range(2):tower('Bridge  /  node '+str(i+1),(.315+i*.228,1.797,1.549),.0,.205,.489-i*.036,.393,[cream,ash][i],i+1)
avunit('Backup drive',(.884,1.807,1.549),.349,.337,.089,-.033,casing,3)
crt('Security CRT  /  waiting',(.899,1.845,1.638),.284,-.101,-1,cream,3)
# 20th-century desk input devices.
keyset((.287,1.526,desk+.001),-.041)
box('Mouse pad',(.686,1.552,desk+.0024),(.207,.207,.0048),teal,.002,rot=-.061)
with group('Three-button mouse',(.694,1.537,desk+.005),-.164):
    sphere('Opto-mechanical mouse',(0,0,.018),(.032,.059,.021),cream,n=32)
    box('Mouse chassis',(0,0,.006),(.056,.086,.012),grey,.0058,seg=4)
    for k in range(3):
        x=(k-1)*.017
        b=sphere('Button',(x,.026,.0284-(k!=1)*.0031),(.0085,.025,.009),ivory,(deg(-9),0,0),n=18)
    sweep('Mouse cable',[(0,.048,.012),(0,.089,.004),(-.041,.146,.003),(-.028,.207,.003),(.061,.214,.005),(.095,.284,.005),(.091,.391,.004)],.0025,wire3,7,6)
# Low, asymmetric swivel chair. Sculpted seat, wire welds & twin casters.
with group('Operator  /  swivel chair',(.432,.879,0),deg(-31)):
    for k in range(5):
        with group('Chair base  /  spoke',(0,0,0),k*tau/5):
            sweep('Base strut',[(0,0,.14),(.064,0,.129),(.175,0,.092),(.256,0,.075),(.268,0,.067)],.019,slate,16,5)
            cyl('Caster swivel',(.262,0,.062),.013,.047,nickel,n=18)
            for s in (-1,1):
                cyl('Caster wheel',(.264,s*.016,.031),.03,.024,rubber,'Y',24,.004)
                cyl('Axle',(.264,s*.029,.031),.011,.003,brushed,'Y',16,.001)
    cyl('Gas cylinder',(0,0,.213),.035,.193,slate,n=28,w=.004)
    for i in range(4):cyl('Accordion sleeve',(0,0,.196+.031*i),.043-i*.001,.028,rubber,n=28,w=.004)
    cyl('Chromed piston',(0,0,.334),.022,.104,steel,n=24)
    box('Seat plate',(0,0,.378),(.243,.231,.045),slate,.012)
    sweep('Release lever',[(.072,0,.364),(.13,-.037,.343),(.202,-.097,.336),(.242,-.12,.33)],.0061,nickel)
    rod('Lever grip',(.203,-.098,.336),(.252,-.123,.331),.013,black,14,.003)
    # Rounded super-ellipsoid cushions with curved piping and stitched seams.
    def cushion(name,loc,x,y,z,m,tilt=0):
        with group(name,loc,(tilt,0,0)):
            def signpow(x,p):return copysign(abs(x)**p,x)
            def calc(u,v):
                a=u*tau;b=v*pi-pi/2
                return (x*signpow(cos(a),.62)*signpow(cos(b),.61),y*signpow(sin(a),.62)*signpow(cos(b),.61),z*signpow(sin(b),.59)-.008*(1-abs(cos(b)))**3)
            grid('Sewn  /  panel',(0,0,0),68,27,calc,m,(2.7,.92))
            for v in [.37,.605]:
                sweep('Welt',[calc(j/93,v) for j in range(94)],.00315,chairside,6,0)
            for u in [.163,.337]:
                x0=x*cos(u*tau)*.94
                pts=[(x0,y*(j/16-.5)*1.61,z*(1-.085*abs(2*j/16-1)**3)-.007) for j in range(17)]
                sweep('Seam',pts,.0012,chairside,5,1)
    cushion('Seat',(0,0,.442),.224,.209,.054,chairmat)
    for sx in [-1,1]:
        x=sx*.058
        sweep('Backrest  /  stay',[(x,-.018,.377),(x,-.148,.377),(x,-.227,.399),(x,-.247,.542),(x,-.259,.693),(x,-.266,.773)],.013,slate,14,6)
        box('Backrest  /  bracket',(x,-.254,.762),(.043,.024,.132),enamel,.006,rot=(.068,0,0))
        for zz in [.722,.785]:screw((x,-.272,zz),.005)
    cushion('Kidney backrest',(0,-.216,.744),.212,.117,.043,chairmat,deg(82))
    box('Clutch cover',(0,-.271,.756),(.164,.018,.089),enamel,.012)
    label((0,-.281,.754),.079,25)
section('11  •  Peripheral | service cart & SCSI stack')
# Five separate drives and a monitor face across the room, with the rear plug visible from the entrance.
with group('Window  /  stacked SCSI peripherals',(1.493,1.588,0),deg(-18)):
    for i in range(5):
        avunit('External SCSI  /  %02d'%(i+1),(rr(-.009,.01),-.165+rr(-.012,.012),i*.113),.433,.399,.113,rr(-.026,.026),[ash,cream,ivory,casing,cream][i],i)
    crt('Right  /  compact CRT',(-.116,.084,.565),.303,deg(-116),4,ash,1)
    for i in range(3):
        x=.16-.032*i
        sweep('SCSI stack  /  power',[(x,.207,.455-i*.109),(x,.257,.489-i*.109),(x+.045,.281,.354-i*.08),(x+.065,.319,.15),(x+.076,.306,.026),(x+.08,.136,.014)],.0065,wire,8)
section('12  •  Backbone | full-height array')
# Depth-staggered metal rack against back left corner.
with group('North  /  storage rack',(-1.54,1.646,0),.022):
    for x in (-.407,.407):
        for y in (0,.566):
            box('Extrusion',(x,y,1.043),(.042,.048,2.086),slate,.004)
            box('Extrusion  /  lip',(x+.012,y-.025,1.043),(.012,.006,2.068),nickel,.001)
            cyl('Leveler',(x,y,.017),.036,.034,rubber,n=16,w=.002)
            if y==0:
                for j in range(37):box('Rack  /  trapped nut',(x-.005,-.0246,.064+j*.052),(.009,.0019,.014),void)
    for z in [.069,.655,1.249,1.642,2.053]:
        box('Tray',(0,.285,z),(.825,.614,.04),slate,.005)
        box('Folded  /  front edge',(0,-.022,z),(.824,.012,.033),brushed,.002)
        for s in [-1,1]:screw((.404*s,-.029,z),.0055)
    for i in range(3):tower('Backbone  /  A'+str(i),(-.252+i*.252,.015,.09),0,.218,.533-i*.024,.515,[ivory,casing,cream][i],i+1)
    for j in range(5):
        avunit('Backbone  /  SCSI %02d'%j,(-.12,.015,.675+j*.106),.492,.486,.106,0,[enamel,shellblue,slate,enamel,shellblue][j],j+1)
    tower('Backbone  /  B',(.262,.011,.675),.0,.196,.541,.479,ash,2)
    for j in range(3):
        avunit('Backbone  /  power %02d'%j,(0,.013,1.269+j*.114),.735,.472,.114,0,[cream,casing,ivory][j],2*j+1)
    for i in range(2):
        box('Power rectifier',((i-.5)*.368,.24,1.845),(.346,.444,.365),enamel,.009)
        fan('Exhaust',((i-.5)*.368,.016,1.85),.127,0,slate,True)
        label(((i-.5)*.368,.017,1.686),.097,7)
    for i in range(4):
        x=-.308+.19*i
        cyl('Water  /  union',(x,.116,2.102),.041,.06,brass,n=8,w=.003)
        torus('Union gasket',(x,.116,2.124),.044,.005,wire,n=22)
# Reference machine: a barrel-shaped intake hood with a lower fan of horizontal fins.
section('13  •  Mainframe | louvered compressor & open boards')
with group('H-02  /  monitor base',(-.824,.697,0),.153):
    for x in [-.264,.264]:
        for y in [.067,.61]:
            cyl('Damping foot',(x,y,.028),.037,.056,rubber,n=18,w=.004)
    box('Pale presswork',(0,.334,.441),(.63,.648,.78),casing,.018,seg=5)
    box('Enclosure  /  gasket',(0,.014,.443),(.632,.032,.777),slate,.011)
    box('Enclosure  /  face',(0,-.003,.443),(.65,.037,.79),ivory,.015,seg=5)
    for x in [-.292,.292]:
        for z in [.085,.807]:screw((x,-.023,z),.009)
    cyl('Blower  /  foundation',(0,-.046,.482),.26,.057,ash,'Y',72,.008)
    torus('Blower  /  rubber lip',(0,-.079,.482),.248,.011,gasket,'Y',72,10)
    cyl('Blower  /  darkness',(0,-.084,.482),.245,.021,void,'Y',64)
    fan('Main turbine',(0,-.094,.479),.215,0,slate,False,False)
    # Roller-curved top hood, with cheek returns and captive bolts.
    with group('Forged cowl',(0,-.084,.483)):
        def hood(u,v):
            a=(-.16+(pi+.32)*u)
            r=.253-.041*v**2
            return (r*cos(a),-.161*v+.03*v**4,r*sin(a)+.012*v)
        o=grid('Semicircular intake hood',(0,0,0),52,12,hood,ivory)
        mod=o.modifiers.new('Returned sheet','SOLIDIFY');mod.thickness=.009
        bevel(o,.0025,2)
        sweep('Cowl lip',[hood(i/60,1) for i in range(61)],.0097,cream,10,0)
        for i in range(9):
            x,y,z=hood((i+.5)/9,1);screw((x,y-.009,z),.0068)
        for i in range(11):
            z=-.215+i*.0235;span=2*sqrt(max(.005,.239**2-z*z))
            box('Compressor  /  adjustable baffle',(0,-.085,z),(span,.07,.0092),ash,.0032,rot=(deg(-13),0,0))
    label((-.126,-.0221,.129),.161,1)
    for i in range(3):lightdot((.104+i*.037,-.024,.135),.0064,[ledg,leda,led0][i])
    # Hinged-open maintenance side, with multiple independently populated PCBs.
    box('Chassis cavity',(.316,.345,.467),(.009,.56,.593),void,.003)
    for z in [.172,.457,.749]:box('Card guide',(.339,.348,z),(.042,.57,.017),brushed,.002)
    for z in [.313,.603]:
        for i in range(2):board('Blower  /  control board',(.33,.206+i*.277,z),.252,.255,pi/2,dense=False)
    for y in [.057,.636]:
        box('Service rail',(.349,y,.463),(.027,.021,.617),slate,.002)
        for z in [.183,.458,.735]:screw((.363,y,z),.0047,'X')
    box('Upper lip',(0,.328,.842),(.672,.69,.028),cream,.011)
    crt('Machine-side  /  waveform',(-.006,.099,.856),.431,.051,2,cream,1)
section('14  •  Side bank | CRT & tower cluster')
with group('West  /  free-standing units',(-1.343,-.061,0),pi/2):
    for i in range(2):
        x=-.409+i*.797
        for a in (-1,1):
            for y in (.071,.516):box('Square foot',(x+a*.333,y,.034),(.055,.066,.068),slate,.004)
        box('Host cabinet',(x,.307,.345),(.769,.575,.575),[cream,ash][i],.013)
        box('Access frame',(x,.016,.343),(.74,.026,.551),gasket,.008)
        box('Access door',(x,.002,.344),(.731,.018,.538),[ivory,casing][i],.005)
        for j in [-1,1]:
            xx=x+.176*j
            fan('Host cooler',(xx,-.013,.356),.124,0,slate,True)
            label((xx,-.008,.149),.146,1 if j==1 else 9)
        for j in range(7):lightdot((x-.138+j*.043,-.01,.556),.0041,pick([led0,led0,ledg,leda]))
        for j in (-1,1):
            for zz in (.115,.575):screw((x+j*.337,-.008,zz),.0055)
        box('Plinth',(x,.296,.653),(.785,.613,.038),[ivory,cream][i],.009)
    tower('Host  /  node C',(-.684,.054,.672),-.033,.188,.489,.498,cream,2)
    crt('Host  /  wireframe map',(-.321,.066,.672),.483,-.053,3,ivory,2)
    for i in range(3):tower('Host  /  parallel '+str(i),(.079+i*.249,.039,.672),rr(-.026,.026),.227,.672-i*.051,.528,[ash,casing,ivory][i],i)
    box('Disk band',(.316,.286,1.356),(.754,.543,.027),darkwood,.005,grain=(-1.061,1.46))
    for k in range(4):avunit('Array  /  additional disk',(.273,.058,1.37+k*.1),.499,.418,.10,.015,[ivory,ash,casing,cream][k],k)
progress('Hardware  /  assembled')
