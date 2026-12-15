"""Cable entry hardware, repaired corners, self-adhesive notes and calendar."""
section('43  •  Service | plugs & fasteners')
# Each visible multi-way cable cluster terminates on a connector. The black actual leads
# enter a short flexible relief before the nut; the pressure line has a wider bulkhead.
for y in (-.641,-.535,-.327,.589):
    r=.031 if y==-.535 else .021
    box('Pipe  /  reinforced boot',(-1.324,y,.134),(.034,.092,.09),slate,.004)
    ferrule((-1.295,y,.134),'X',r,.054)
    for z in [.103,.166]:screw((-1.305,y+.033,z),.003,'X')
for y1,y2 in [(-.259,-.085),(-.078,.351)]:
    box('Coax bus  /  plate',(-1.323,(y1+y2)*.5,.134),(.037,y2-y1,.061),slate,.002)
for i in range(14):
    y=-.242+.044*i
    cyl('BNC  /  washer',(-1.302,y,.134),.016,.009,nickel,'X',16)
    cyl('BNC  /  nut',(-1.292,y,.134),.013,.017,brass,'X',8,.001)
    cyl('Coax boot',(-1.279,y,.134),.0109,.022,wire2,'X',14,.0017)
with group('H-02  /  service bus',(-.824,.697,0),.153):
    box('Breakout plate',(-.116,-.035,.092),(.28,.026,.047),slate,.004)
    for i in range(14):
        x=-.252+.01733*i
        cyl('Ferrule',(x,-.053,.096),.0079,.017,brushed,'Y',12)
        cyl('Multi-pin  /  boot',(x,-.067,.096),.0067,.017,wire2,'Y',10)
    box('Suction flange',(.145,-.032,.204),(.089,.022,.079),slate,.004)
    ferrule((.145,-.057,.204),'Y',.033,.063)
    cyl('Pressure relief',(.145,-.088,.204),.031,.035,wire,'Y',24,.002)
# Wall-mounted bus and service loop attachments.
box('West  /  signal patch',(-2.015,.123,1.505),(.09,.847,.253),shellblue,.013)
for i in range(5):
    y=-.215+.169*i
    cyl('Line socket',(-1.962,y,1.445),.024,.025,brass,'X',8,.002)
    for j in range(3):lightdot((-1.967,y-.024+.024*j,1.532),.004,ledg if j==1 and i in (0,4) else led0,'X')
    label((-1.969,y,1.579),.105,6+i,'X')
    sweep('Terminal strain relief',[(-1.961,y,1.445),(-1.931,y-.002,1.453),(-1.913,y-.009,1.478)],.0137,rubber,9,4)
for x in (-.283,1.101):
    for z in [1.045,1.313,1.433]:
        box('Bridge ledge clamp',(x,1.795,z),(.041,.026,.026),slate,.001)
        screw((x,1.781,z),.0037)
# Straps, pencil notes, slips and wiring lists interrupt the repetitive rows of equipment.
note=art('Note  /  desk','note',rough=.73)
calendarcard=art('July 1998  /  wall','calendar',rough=.71)
def postit(p,angle=0,size=.066):
    with group('Memo  /  adhesive note',p,(0,angle,0)):
        def sheet(u,v):
            x=size*(u-.5)
            return (x,-.0004-(1-v)**3*(.004+.0018*cos(5*u)),size*.584*(v-.5))
        o=grid('Paper note',(0,0,0),11,11,sheet,note)
        so=o.modifiers.new('Thickness','SOLIDIFY');so.thickness=.00019
postit((.986,1.598,1.028),.123,.083)
postit((-.198,1.700,.831),-.079,.071)
postit((.031,1.793,1.766),-.122,.085)
# A short, physical restraining band across an otherwise identical group of drives.
for x in [-.195,.069]:
    box('Bundling strap',(x,1.783,1.721),(.019,.0022,.346),wire2,.0007)
    box('Bundling strap',(x,1.977,1.895),(.019,.389,.0024),wire2,.0006)
    box('Anodized buckle',(x,1.779,1.671),(.024,.005,.022),nickel,.0016)
for i in [0,1]:
    x=.217+.323*i
    box('Self-adhesive tag',(x,1.781,1.804),(.041,.002,.021),tape,.0006,rot=(0,-.077-i*.31,0))
# Cables entering the side monitor terminate at a separate service strip on the worktop.
with group('Desk  /  patch block',(.661,1.839,desk),-.024):
    box('Patch block',(0,0,.07),(.114,.167,.14),enamel,.004)
    box('Brushed face',(0,-.086,.07),(.104,.008,.13),brushed,.002)
    for z in [.039,.071,.101]:
        for x in [-.026,.026]:
            cyl('Jack socket',(x,-.094,z),.009,.012,slate,'Y',14)
            cyl('Ring connector',(x,-.101,z),.006,.009,nickel,'Y',12)
            cyl('Jack well',(x,-.1059,z),.0037,.0015,void,'Y',10)
    label((0,-.0906,.124),.053,18)
    for i in range(2):
        x=-.026+i*.052
        sweep('Cable  /  return',[(x,-.105,.071),(x,-.133,.071),(x*1.39,-.134,.09),(x*1.85,-.102,.165),(x*1.84,-.022,.19),(x*1.25,.072,.171),(x,.17,.125)],.0048,[red,wire2][i],8,7)
section('44  •  Domestic | low wall & doorway')
with group('Hanging calendar',(1.603,-2.426,1.531),pi):
    box('Calendar  /  backing',(0,0,0),(.302,.005,.427),pages,.0021)
    for i in range(4):
        box('Leaf',(0,-.0031-.0006*i,-.004+i*.0017),(.296,.0006,.414),paper)
    plate('July  /  month sheet',(0,-.00562,.002),(.296,.416),calendarcard)
    box('Spine',(0,-.00665,.219),(.31,.013,.012),brushed,.0014)
    sweep('Calendar string',[(-.112,-.005,.22),(0,-.005,.266),(.112,-.005,.22)],.00135,black,5,0)
    screw((0,-.007,.265),.0044)
# A narrow cork strip beside the lamp. Individually pinned printouts, no screenspace overlays.
with group('Clippings',(.744,-2.417,1.179),pi):
    box('Notice rail',(0,0,.112),(.514,.033,.052),lightwood,.004,grain=(-.53,1.2))
    for i in range(3):
        x=-.179+i*.179
        with group('Pinned leaf',(x,-.021,.007+rr(-.01,.01)),(0,rr(-.094,.098),0)):
            def leafpt(u,v):return ((u-.5)*.151,-.003-.016*(1-v)**3+.0015*sin(6*u),.211*(v-.5))
            grid('Wiring record',(0,0,0),14,18,leafpt,sheets[[0,4,5][i]])
            sphere('Push pin',(0,-.006,.096),(.005,.0045,.005),[oxred,teal,cream][i],n=12,st=7)
# A few ordinary everyday details hidden from the doorway, for reverse walk-through.
with group('Shoe shelf  /  low return',(-1.624,-2.413,1.43),pi):
    box('Hall hook board',(0,0,.0),(.672,.023,.089),lightwood,.003,grain=(-.71,1.92))
    for x in [-.268,-.092,.086,.261]:
        sweep('Coat hook',[(x,-.016,.002),(x,-.038,-.026),(x,-.067,-.018),(x,-.08,.021)],.0068,brass,10,5)
        sphere('Knob',(x,-.08,.021),.011,brass,n=14,st=8)
    sweep('Spare lead  /  hanging loop',[(.083,-.044,.006),(.113,-.053,-.05),(.155,-.069,-.174),(.131,-.077,-.308),(.048,-.075,-.334),(-.016,-.071,-.214),(.026,-.051,-.072),(.079,-.046,.002)],.0082,wire,9,7)
    for i in [-1,1]:
        sweep('Spare lead  /  ends',[(.084,-.049,.01),(.125,-.065,-.11),(.153+i*.021,-.084,-.237),(.147+i*.017,-.096,-.424-i*.032)],.0059,wire,8,5)
        box('Plug',(.147+i*.017,-.097,-.431-i*.032),(.022,.018,.038),wire2,.003)
        for k in [-1,1]:box('Blade',(.147+i*.017+k*.006,-.097,-.457-i*.032),(.0028,.009,.014),brass,.00045)
