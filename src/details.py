"""Evidence of a person in a room, and of hardware being worked on rather than displayed."""
section('40  •  Notes | the half-finished repair')
def book(name,p,w,h,t,rot=0,k=2):
    with group(name,p,rot):
        m=[shellblue,oxred][k%2]
        box('Text block',(0,0,t/2),(w-.004,h-.006,t-.004),pages,.0017)
        for z in [.001,t-.001]:box('Bound cover',(0,0,z),(w,h,.002),m,.00068)
        box('Spine',(-w*.5,0,t*.5),(.004,h,t),m,.0018)
        plate('Jacket',(0,0,t+.00012),(w-.001,h-.001),sheets[k],'Z')
        for a in range(5):
            box('Signatures',(w*.5-.00196,0,.003+(t-.006)*(a/5)),(.00053,h-.009,.00038),paper)
def opened(p,rot,w=.186,h=.254):
    with group('NAVI  /  opened service manual',p,rot):
        box('Linen binding',(0,0,.0026),(2*w+.009,h+.009,.0052),shellblue,.002)
        for sg in (-1,1):
            x=sg*w*.505
            box('Paper block',(x,0,.0116),(w-.001,h,.0136),pages,.0014)
            for k in range(6):
                z=.0184+k*.00068
                def pg(u,v):
                    t=u if sg==1 else 1-u
                    hand=.0024*(.5-t)*sin(pi*v+.22)
                    return (sg*(w*t+.0015),h*(v-.5)+.0026*t*sin(k*3),z+.009*sin(t*pi)**.75+.0021*sg*sin(v*7+.43)*t+.0049*t**7*v**5+hand)
                leaf=grid('Printed folio',(0,0,0),20,10,pg,sheets[int(sg==1)] if k==5 else paper)
                if k==5:
                    mod=leaf.modifiers.new('Paper thickness','SOLIDIFY');mod.thickness=.00019
        sweep('Bookmark',[(0,-.119,.025),(.001,-.133,.018),(.005,-.159,.0026),(.012,-.195,.0021)],.0021,ribbon,6,4)
def pencil(p,rot):
    with group('Cedar  /  pencil',p,rot):
        cyl('Pencil',(0,0,.0043),.0044,.153,amber,'X',6)
        cyl('Eraser ferrule',(.074,0,.0043),.00464,.017,brushed,'X',16,.0003)
        cyl('Eraser',(.086,0,.0043),.00438,.009,furs[4],'X',14,.0008)
        sweep('Cedar point',[(-.075,0,.0043),(-.087,0,.0043)],[.0043,.0012],ochre,8,0)
        sweep('Graphite',[(-.087,0,.0043),(-.091,0,.0043)],[.0013,.00016],lead,8,0)
def screwdriver(p,rot):
    with group('Bench screwdriver',p,rot):
        cyl('Steel shaft',(-.043,0,.008),.0031,.124,steel,'X',12)
        cyl('Grip',(.061,0,.012),.012,.093,red,'X',14,.003)
        for k in range(6):
            a=tau*k/6;rod('Flute',(.03,.011*cos(a),.012+.011*sin(a)),(.093,.011*cos(a),.012+.011*sin(a)),.00147,black,6)
        cyl('Ferrule',(.014,0,.008),.0071,.015,black,'X',12,.0015)
        box('Bit',(-.108,0,.008),(.011,.0057,.0014),nickel,.00045)
def simm(p,angle):
    with group('Memory  /  SIMM',p,angle):
        box('Card',(0,0,.0021),(.111,.031,.0022),pcb,.0005)
        for j in range(8):box('DRAM',((j-3.5)*.012,.002,.0047),(.0101,.016,.0036),chip,.0006)
        for j in range(32):box('Finger',((j-15.5)*.00327,-.013,.0033),(.00203,.005,.0004),brass)
        label((-.014,.001,.00661),.035,20,'Z')
def carton(p,w,d,h,rot=0,isopen=False):
    with group('Hardware carton',p,rot):
        box('Kraft  /  base',(0,0,.003),(w,d,.006),ochre,.0015)
        for s in (-1,1):
            box('Kraft  /  front',(0,s*(d/2-.002),h*.5),(w,.004,h),ochre,.00118)
            box('Kraft  /  end',(s*(w/2-.002),0,h*.5),(.004,d-.008,h),ochre,.00118)
            if not isopen:
                box('Top flap',(0,s*d*.25,h+.002),(w,d*.5-.001,.004),ochre,.001)
            else:
                a=rr(.57,1.13)
                box('Open  /  long flap',(0,s*(d*.5+sin(a)*d*.228),h+cos(a)*d*.228),(w-.003,.004,d*.459),ochre,.001,(-s*a,0,0))
                b=rr(.24,.77)
                box('Open  /  end flap',(s*(w*.5+sin(b)*w*.17),0,h+cos(b)*w*.17),(.004,d-.009,w*.345),ochre,.0008,(0,s*b,0))
        label((.001,-d/2-.00056,h*.583),w*.46,11)
        if not isopen:
            box('Tape  /  seal',(0,0,h+.0045),(w+.0005,.052,.00071),tape,.0003)
            for s in [-1,1]:box('Tape  /  return',(s*(w/2+.0003),0,h-.035),(.00071,.052,.072),tape)
        else:
            for i in range(5):box('Anti-static sleeves',((i-2)*w*.159,0,h*.551),(w*.146,d*.754,h*rr(.84,1.14)),pick([grey,wire2,shellblue,ash]),.003,rot=(0,rr(-.076,.076),0))
opened((-.131,-.081,.0004),-.229)
pencil((.119,-.227,.0005),-.212)
book('Reference  /  network',(-.432,-.547,.0005),.198,.252,.036,-.403,3)
book('Reference  /  controller',(-.445,-.545,.037),.182,.243,.026,-.226,2)
floppy((-.068,-.376,.0007),.38,0)
floppy((-.134,-.475,.0004),-.106,1)
simm((.164,-.038,.0006),.421)
simm((.204,.026,.0006),.265)
screwdriver((-.395,-.203,.0004),1.133)
for i in range(9):
    x=rr(-.528,-.426);y=rr(-.193,-.052)
    with group('Spare screw',(x,y,.00315),(0,pi/2,.618*i)):
        cyl('Loose thread',(0,0,0),.00186,.011,nickel,n=9)
        screw((0,0,.0054),.0031,'Z')
# Service tray with lid removed, one of the board sets outside the enclosure.
with group('PC  /  open chassis',(-.931,-1.196,.001),-.284):
    box('Stamped bottom',(0,0,.011),(.394,.45,.022),slate,.003)
    for sx in [-1,1]:
        box('Return flange',(sx*.193,0,.112),(.009,.45,.2),brushed,.0018)
        box('Case  /  upper return',(sx*.182,0,.211),(.029,.452,.005),brushed,.0011)
        for j in [-1,1]:screw((sx*.184,j*.192,.214),.0032,'Z')
    box('Patch panel',(0,.216,.112),(.379,.013,.198),slate,.003)
    box('PC fascia',(0,-.218,.112),(.379,.022,.198),cream,.006)
    for k in range(2):drive((-.061,-.229,.152-.053*k),.162,ash,k)
    vents('Front intake',(.097,-.231,.118),(.112,.15),13,cream,vertical=True)
    board('Motherboard',(-.031,-.018,.032),.276,.326,(-pi*.5,0,0),True)
    box('Power supply',(.125,.121,.111),(.119,.174,.16),brushed,.004)
    fan('PSU  /  fan',(.125,.12,.191),.047,(-pi*.5,0,0),nickel,True,False)
    for i in range(3):
        x=-.123+i*.0475
        box('Expansion card',(x,.039,.092),(.003,.24,.094),pcbolive,.0007)
        for k in range(6):box('ROM',(x+.003,-.051+k*.031,.106),(.005,.022,.034),chip,.0007)
        box('Bracket',(x,.164,.095),(.025,.005,.127),brushed,.0009)
    for i in range(7):
        y=.059+i*.008
        sweep('Internal loom',[(.095,y,.109),(.064,y,.142),(.047,y-.114,.149),(.014,y-.163,.101),(-.027,y-.176,.064)],.0024,[red,amber,wire,wire3,red,amber,wire][i],6,5)
    label((.011,-.231,.054),.082,7)
    for x in (-.173,.173):
        for z in [.04,.185]:screw((x,-.23,z),.0045)
# Angled lid leaned against the left host rather than an extra closed cabinet.
with group('Service  /  detached cover',(-1.181,-.808,.211),(.0,-.448,.132)):
    box('Removable lid',(0,0,0),(.011,.377,.46),casing,.004)
    for y in [-.178,.178]:box('Return lip',(.015,y,0),(.031,.009,.46),nickel,.002)
    vents('Cover  /  louvers',(.006,.032,.029),(.21,.167),19,ash,'X',True,.0015)
    label((.0061,-.041,-.166),.125,7,'X')
carton((-1.433,-2.118,.001),.55,.392,.302,.081)
carton((-1.464,-2.117,.308),.37,.284,.195,-.152,True)
# Spare reel and the end of the black flexible cable.
with group('Spool',(-.68,-.361,.002),.24):
    cyl('Core',(0,0,.065),.041,.111,slate,n=28)
    for z in [.01,.13]:
        cyl('Reel  /  cheek',(0,0,z),.126,.015,grey,n=44,w=.003)
        cyl('Hub',(0,0,z+.009),.041,.011,enamel,n=28,w=.002)
        for k in range(6):
            t=tau*k/6
            cyl('Molding recess',(.089*cos(t),.089*sin(t),z+.008),.019,.0015,void,n=16)
    for i in range(13):torus('Rubber  /  spool',(0,0,.019+i*.0085),.104+.001*sin(i*2.1),.0052,wire,n=42,s=7)
    sweep('Spare flex',[(0,-.104,.094),(.109,-.124,.067),(.135,-.161,.023),(.051,-.276,.003),(-.129,-.297,.003),(-.19,-.213,.008)],.0051,wire)
# The small personal items on the desk provide a second level of detail when seated.
floppy((-.234,1.549,desk+.0002),-.249,0)
floppy((-.211,1.541,desk+.0048),-.08,2)
floppy((-.099,1.526,desk+.0002),.155,1)
pencil((-.135,1.437,desk+.0002),.046)
for k in range(3):
    with group('Memo',(-.255+.01*k,1.659,desk+.0012*k),rr(-.121,.183)):
        box('Memo  /  page',(0,0,.00065),(.123,.077,.0012),paper)
        plate('Scrawl',(0,0,.0013),(.117,.071),sheets[4+k%2],'Z')
# Coiled handset cable and period stereo headphones resting in the spare space.
with group('Headphones  /  over-ear',(.982,1.479,desk+.039),.182):
    for s in [-1,1]:
        cyl('Earcup',(s*.069,0,.002),.049,.043,black,'X',32,.006)
        torus('Ear cushion',(s*.047,0,.002),.034,.013,chairside,'X',32,9)
        cyl('Cup cover',(s*.092,0,.002),.034,.009,brushed,'X',28,.002)
        cyl('Cup label',(s*.098,0,.002),.021,.005,enamel,'X',24,.001)
        box('Slide',(s*.088,.049,.002),(.012,.061,.021),slate,.003)
    for h in [-.008,.008]:
        sweep('Spring headband',[(.088*cos(pi*i/34),.037+.088*sin(pi*i/34),h) for i in range(35)],.0032,slate,7,0)
    sweep('Comfort pad',[(.088*cos(pi*i/34),.037+.088*sin(pi*i/34),0) for i in range(8,27)],.011,black,10,0)
    sweep('Phone lead',[(-.099,.0,.006),(-.125,-.015,-.013),(-.139,.019,-.031),(-.16,.073,-.032),(-.155,.129,-.031),(-.207,.212,-.03)],.0024,wire)
# Extra equipment card on the shelf, and a stack of storage boxes kept from the last upgrade.
carton((1.712,.737,.001),.421,.373,.274,-.087,True)
section('41  •  Bedside | clock, books & low practical')
with group('Nightstand',(.695,-1.867,0),pi):
    for a in [-1,1]:
        for b in [-1,1]:box('Leg',(a*.18,b*.159,.227),(.036,.036,.454),darkwood,.003,grain=(.672,1.62))
    box('Shelf',(0,0,.115),(.391,.361,.029),wood,.004,grain=(-1.01,1.32))
    box('Top',(0,0,.46),(.444,.401,.038),wood,.005,grain=(1.01,1.32))
    box('Drawer',(0,0,.369),(.408,.35,.137),darkwood,.005,grain=(-.961,1.41))
    box('Drawer face',(0,-.182,.368),(.381,.023,.109),lightwood,.003,grain=(-.84,1.13))
    sphere('Pull',(0,-.208,.372),(.019,.014,.019),brass,n=20)
    for i in range(3):book('Reference',(0,.012,.131+.040*i),.208,.299,.039,rr(-.1,.1),2+i%2)
    with group('Quartz  /  clock radio',(-.063,-.109,.48),-.094):
        box('Clock surround',(0,0,.047),(.225,.086,.094),enamel,.009,seg=5)
        box('Smoked acrylic',(0,-.043,.049),(.198,.006,.067),phosphor,.0029)
        for k,digit in enumerate(['2','3','4','8']):
            x=(k-1.5)*.038+(-.006 if k<2 else .006)
            chars={'2':'abdeg','3':'abcdg','4':'bcfg','8':'abcdefg'}[digit]
            for seg,(dx,dz,vert) in zip('abcdefg',[(0,.021,0),(.012,.0105,1),(.012,-.0105,1),(0,-.021,0),(-.012,-.0105,1),(-.012,.0105,1),(0,0,0)]):
                box('7-segment',(x+dx,-.0465,.05+dz),(.0035 if vert else .022,.0014,.018 if vert else .0034),ledr if seg in chars else led0,.00066)
        for s in [-1,1]:cyl('Colon',(0,-.047,.05+s*.009),.0022,.002,ledr,'Y',10)
        for j in range(4):box('Snooze',((j-1.5)*.036,0,.095),(.029,.021,.005),grey,.0017)
    # Small amber practical in a fine perforated shade. Most of the room remains blue.
    with group('Night lamp',(.103,.064,.479)):
        cyl('Wood foot',(0,0,.017),.082,.034,darkwood,n=40,w=.004)
        cyl('Stem',(0,0,.105),.009,.173,brass,n=24,w=.002)
        cyl('Socket',(0,0,.153),.022,.046,ivory,n=20,w=.003)
        sphere('Petal bulb',(0,0,.207),(.032,.032,.051),lumen).visible_shadow=False
        silk=mat('Shade  /  paper','d4b384',.68,emit=.55,micro=782)
        def shade(u,v):
            a=u*tau;r=.092-.029*v+.0016*cos(42*a)
            return (r*cos(a),r*sin(a),.149+.148*v)
        sh=grid('Pleated washi',(0,0,0),168,8,shade,silk)
        sh.visible_shadow=False
        for z,r in [(.149,.092),(.297,.063)]:torus('Rolled hem',(0,0,z),r,.0028,brass,n=52)
        point('Amber  /  filament',(0,0,.197),4.8,'ffaf66',.062)
        area('Bedside  /  downwash',(0,0,.141),(0,.003,-.13),.126,.89,'ffc680')
        sweep('Lamp flex',[(.064,.019,.012),(.116,.047,.006),(.127,.128,.003),(.132,.17,-.026),(.139,.17,-.236),(.151,.198,-.465)],.0034,wire2)
    box('Loose envelope',(-.083,.082,.481),(.169,.106,.003),paper,.0009,rot=.16)
    plate('Mail',(-.083,.082,.4826),(.161,.099),sheets[5],'Z',rot=.16)
# A school bag with genuine fastenings against the return wall.
with group('School  /  satchel',(-1.003,-2.136,.004),pi-.36):
    box('Bag  /  gusset',(0,0,.152),(.399,.139,.302),chairside,.028,seg=6,grain=(.52,.46))
    box('Bag  /  flap',(0,-.079,.199),(.387,.024,.184),chairmat,.012,seg=5,grain=(.52,.46))
    for sx in [-1,1]:
        x=sx*.119
        box('Leather tab',(x,-.097,.127),(.035,.009,.112),chairside,.004,grain=(.48,.46))
        box('Buckle',(x,-.102,.13),(.049,.006,.045),brass,.0025)
        box('Clasp',(x,-.107,.13),(.031,.008,.034),nickel,.0025)
        for z in [.079,.183]:screw((x,-.102,z),.0034,m=brass)
    sweep('Handle',[(-.092,0,.298),(-.082,0,.343),(-.053,0,.353),(.063,0,.353),(.085,0,.342),(.094,0,.298)],.012,chairside)
    sweep('Shoulder strap',[(-.202,0,.259),(-.242,.037,.087),(-.228,.059,.013),(-.079,.123,.012),(.193,.174,.013),(.246,.098,.031),(.213,0,.252)],.0117,chairside)
