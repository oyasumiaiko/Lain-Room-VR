"""Layer 03: compact, dismantled NAVI on the floor, layout keyed to the episode still."""
import math
import bpy
from mathutils import Vector as V

FRAME='https://serial-experiments-lain.com/assets/images/layer/3/8.jpg'
GUIDE='https://www.fukkan.com/fk/CartSearchDetail?i_no=68321439'

def apply(ctx):
    h=ctx.h; m=ctx.material
    # All omissions are local to the derived scene. The wardrobe, room shell, and sill
    # survive; the house has not yet acquired the installations from Layers 09/12.
    for code in ('10','11','12','13','14','20','21','22','23','27','31','40',
                 '41','42','43','47','48','49','V2  •'):

        ctx.drop_collection(code)
    ctx.drop_where(lambda o: o.name.startswith(('Beads  /  rain','Rain streak','Rain  /  trail')))
    ctx.drop([o for o in ctx.s.objects if o.name.startswith('Hardware carton')])
    ctx.note(FRAME,'No post-upgrade hose, heatsink shell or stray service patch remains in the early room.')
    ctx.use('Psyche · ash desk and low bedding')
    desk=ctx.clone('Writing desk  /  stained oak',replace=False,location=(1.692,1.563,0),rotation=-math.pi/2)
    trims=[o for o in desk.children_recursive if any(k in o.name.lower() for k in ('grommet','cable tray'))]
    ctx.drop(trims)
    # Preserve the inherited physical cable bores, seated with wooden caps in this unused desk.
    oak=m('Desk  /  oiled walnut')
    for x in (-.534,.534):
        with ctx.parent(desk):
            h.cyl('Early desk / seated veneer blank',(x,.278,.735),.0275,.025,oak,n=32,w=.0007)
    chair=ctx.clone('Operator  /  swivel chair',replace=False,location=(1.119,1.278,0),rotation=-1.24)
    for prefix in ('Ceiling medallion','Light fixture  /  reflector','Light fixture  /  rim',
                   'Opal glass  /  switched off','Switch pull','Switch toggle'):
        ctx.drop_where(lambda o: o.name==prefix or o.name.startswith(prefix+'.'))
    ceiling=m('Ceiling  /  mineral'); satin=m('White enamel trim')
    diffuser=h.mat('Psyche / fine-grain opal diffuser','d9d3bd',.36,coat=.08,emit=.17,micro=1300,grit=.085)
    for i in range(6):
        for j in range(8):
            h.box('Early ceiling / shallow jointed mineral panel',(-2.06+(i+.5)*.6875,-2.44+(j+.5)*.61,2.534),(.685,.608,.011),ceiling,.0011,grain=(.48,.61))
    for x,y in ((.19,.448),(.02,-1.04)):
        h.box('A8 ceiling fixture / thin housing',(x,y,2.505),(1.377,.938,.053),satin,.0067)
        h.box('A8 ceiling fixture / opal diffuser',(x,y,2.477),(1.322,.884,.012),diffuser,.006)
        for a in (-1,1):h.box('A8 ceiling fixture / aluminium edge',(x+a*.664,y,2.485),(.015,.903,.021),m('Satin aluminum'),.0025)
    # The screen reference shows a nearly floor-level olive platform, without a tall headboard.
    bed=ctx.clone('Low bed  /  frame',location=(1.366,-.741,-.150))
    lower=('foot','side board','end board','slat','headboard','headboard  /  stile')
    for o in list(bed.children):
        n=o.name.partition(' · ')[2].lower()
        if any(n==q or n.startswith(q+'.') for q in lower) or o.location.z<.16 and o.name.partition(' · ')[2].startswith('M • '):
            ctx.drop(o)
    # Painted shallow foundation, with separate flush ash slats beneath the ticking.
    plinth=h.mat('Psyche / gray painted mattress foundation','67706b',.63,micro=680,noise=17)
    h.box('Platform mattress / painted base',(1.366,-.736,.031),(.969,2.018,.062),plinth,.009,grain=(.92,1.53))
    h.box('Platform mattress / support ledge',(1.366,-.736,.061),(.946,1.996,.017),oak,.003)
    olive=h.mat('Psyche / olive ochre cotton','989368',.81,sheen=.31,micro=1670,grit=.21,noise=15)
    under=h.mat('Psyche / worn olive turnback','b4ab82',.825,sheen=.27,micro=1590,grit=.18,noise=16)
    for o in bed.children_recursive:
        if o.type!='MESH' or not o.material_slots:continue
        if any(x in o.name.lower() for x in ('duvet  /  drape','blanket  /  rolled','fitted sheet','edge  /  overlock')):
            for j in range(len(o.material_slots)):
                ctx.local_material(o,olive if j==0 else under,j)
    for source,pos,yaw in [('01  •  Taro',(1.927,-1.297,.007),-1.28),('02  •  Little bear',(1.946,-1.603,.006),-.78)]:
        b=ctx.clone(source,replace=False,location=pos,rotation=yaw)
        for o in [b,*b.children_recursive]:
            if o.type=='LIGHT':ctx.drop(o)
    ctx.use('Psyche · cold gray drive pair and open frames')
    enamel=h.mat('Psyche / early gray-blue coil enamel','9b9ca9',.42,metal=.22,coat=.11,micro=813,grit=.135,noise=19)
    fascia=h.mat('Psyche / drive face zinc gray','bbbabf',.48,metal=.20,coat=.05,micro=985,grit=.17,noise=13)
    aluminium=h.mat('Psyche / pressed electronics zinc','a5a7a7',.385,metal=.65,micro=725,grit=.13,noise=17)
    black=m('Recesses'); graphite=m('Enamel  /  anthracite'); wire=m('Cable  /  black PVC')
    bronze=m('Brass ferrules'); nickel=m('Nickel'); rubber=m('Rubber  /  feet')
    green=m('PCB  /  solder mask'); brown=m('PCB  /  aged fibre'); chip=m('Epoxy  /  integrated circuit')
    paper=m('Paper  /  aged linen')

    def feet(rw,d):
        for a in (-1,1):
            for y in (-d/2+.035,d/2-.035):h.cyl('Seat / rubber four-point foot',(a*(rw/2-.024),y,.006),.015,.012,rubber,n=14,w=.0018)

    def blank(cx,cy,z,width,variant):
        # Recess is a framed pan rather than a black decal; fasteners have individual seats.
        hh=.092
        h.box('Receiver / pressed face pan',(cx,cy+.005,z),(width,.011,hh),fascia,.0036)
        h.box('Receiver / dark mouth',(cx,cy-.003,z+.008),(width*.82,.008,.057),graphite,.0017)
        h.box('Removable drive / light latch plate',(cx,cy-.010,z+.008),(width*.72,.010,.045),aluminium,.0027)
        h.box('Drive / horizontal slot',(cx,cy-.0154,z+.018),(width*.42,.0018,.0045),black,.0006)
        h.box('Drive / tiny pull',(cx-width*.095,cy-.017,z-.001),(width*.39,.004,.006),graphite,.0011)
        switch=bronze if variant%3==0 else black
        h.cyl('Drive / idle lamp pin',(cx+width*.225,cy-.017,z-.005),.0028,.0041,switch,'Y',12)
        for a in (-1,1):
            h.screw((cx+a*width*.42,cy-.002,z+.026),.0027,'Y',nickel)
        h.box('Drive / fitted pull grip',(cx+width*.197,cy-.015,z+.006),(.014,.006,.014),fascia,.0021)
        if variant%2==0:
            h.box('Drive / inventory label',(cx-width*.08,cy-.016,z-.011),(.021,.00040,.0041),paper,.0004)

    # The left compartment is a horizontal silver cabinet with a partially visible interior.
    with h.group('Psyche NAVI / low plenum and opened bus',(-1.258,.665,0),-.09):
        feet(.54,.42)
        h.box('Low NAVI / structural tray',(0,0,.030),(.539,.416,.035),enamel,.009)
        h.box('Low NAVI / rear metalwork',(0,.196,.205),(.53,.025,.334),aluminium,.004)
        h.box('Low NAVI / high deck',(0,-.003,.403),(.54,.419,.026),enamel,.009)
        for side in (-1,1):
            h.box('Low NAVI / rolled side',(side*.258,0,.215),(.024,.414,.341),enamel,.011)
            for j in range(11):
                h.box('Low NAVI / ventilating flute',(side*.2705,-.150+j*.017,.371),(.0018,.007,.024),graphite,.00065)
        h.box('Low NAVI / lower division shelf',(.002,.006,.101),(.503,.38,.019),aluminium,.0026)
        h.box('Low NAVI / exposed black daughterboard',(-.012,-.017,.153),(.438,.281,.012),brown,.002)
        for x in (-.176,.071,.183):
            h.box('Bus / external cable plug body',(x,-.198,.184),(.063,.026,.043),graphite,.0035)
            for j in range(9):
                h.cyl('Bus / jack pin',(x+(j-4)*.0047,-.214,.183),.0014,.006,bronze,'Y',8)
        for j in range(3):
            h.box('Low NAVI / copper address bus',(.04,-.092+j*.048,.160),(.295,.007,.006),bronze,.00045)
    # Two narrow towers, same family but different height and latches, mechanically seated.
    for j,(x,w,t,offs) in enumerate(((-1.406,.271,.509,0),(-1.142,.230,.484,.022))):
        with h.group('Psyche / paired removable-drive tower '+str(j+1),(x,.697+offs,.418),-.09):
            h.box('Tower / formed shell',(0,0,t/2),(w,.360,t),enamel,.012,seg=6)
            h.box('Tower / face backing',(0,-.179,t/2),(w-.009,.014,t-.023),graphite,.006)
            for k in range(4):blank(0,-.186,.109+k*.102,w-.025,j+k)
            for k in range(4):
                h.box('Tower / top ventilation chase',(-w*.282+k*.038,.069,t-.001),(.011,.174,.0031),graphite,.0013)
            for a in (-1,1):
                h.box('Tower / bottom mounting flange',(a*w*.35,.018,.009),(.019,.305,.016),aluminium,.0021)
                h.screw((a*w*.43,-.186,.040),.0033,'Y',nickel)
    # Separate hollow grounded recipient case on the floor toward camera. No opaque cube
    # hidden in the opening: one can see the slot frame, feet and traces from low eye height.
    tray=(-.752,.105,0); theta=.135
    def at(p):
        x,y,z=p;return (tray[0]+math.cos(theta)*x-math.sin(theta)*y,tray[1]+math.sin(theta)*x+math.cos(theta)*y,z)
    with h.group('Psyche / recipient NAVI lying open',tray,theta):
        feet(.335,.463)
        h.box('Recipient / tray bottom',(0,0,.025),(.347,.457,.034),enamel,.0042)
        for side in (-1,1):
            x=side*.158
            h.box('Recipient / narrow side rail',(x,0,.067),(.019,.432,.088),aluminium,.002)
            h.box('Recipient / folded lid track',(x,.002,.163),(.025,.451,.0125),fascia,.0021)
            for y in (-.188,.171):
                h.box('Recipient / rack mounting riser',(x,y,.104),(.030,.028,.118),aluminium,.0019)
                h.screw((x,y,.170),.003,'Z',nickel)
        h.box('Recipient / PCB base',(0,.023,.057),(.281,.344,.012),green,.002)
        h.box('Socket / centered daughtercard riser',(0,.022,.103),(.162,.053,.077),graphite,.0026)
        h.box('Socket / ceramic daughtercard',(-.001,.028,.150),(.126,.044,.014),brown,.002)
        for k in range(15):
            x=(k-7)*.0159
            h.box('Contact / motherboard copper lines',(x,.109,.066),(.0014,.122,.003),bronze,.00015)
            h.cyl('Contact / pin',(x,.043,.071),.0016,.009,nickel,n=8,w=.0002)
        for k in range(5):
            z=.041+k*.023
            h.box('Recipient / detachable dark face rib',(0,-.232,z),(.311,.021,.015),graphite,.0014)
            if k in (0,2,4):h.box('Recipient / rail front inset',(0,-.244,z),(.254,.0021,.0042),aluminium,.0005)
        for x,y in ((.106,-.072),(.109,-.099),(-.114,.129),(-.112,.107)):
            h.cyl('Expansion / aluminum capacitor',(x,y,.082),.010,.036,graphite,n=14,w=.002)
            h.cyl('Expansion / pressure marked cap',(x,y,.1005),.0085,.003,aluminium,n=12,w=.00035)
    # Two removable channel sections, angled away across their own visible foot pieces.
    for j,(x,y,a) in enumerate(((-.562,.334,-.58),(-.349,.474,-.83))):
        with h.group('Psyche / detached insert chassis '+str(j+1),(x,y,.013),a):
            h.box('Insert chassis / metal plate',(0,0,.119),(.182,.026,.229),aluminium,.005)
            h.box('Insert chassis / support foot',(.048,.031,.007),(.047,.098,.014),enamel,.0023)
            h.box('Insert chassis / support foot',(-.048,.031,.007),(.047,.098,.014),enamel,.0023)
            for c in (-1,1):h.box('Insert chassis / flange',(c*.081,-.015,.123),(.015,.016,.185),enamel,.003)
            h.box('Insert chassis / graphite air duct',(0,-.016,.126),(.114,.014,.161),graphite,.0024)
            for k in range(4):
                z=.063+k*.037
                h.box('Insert chassis / lower blank slot',(0,-.024,z),(.077,.003,.009),fascia,.0014)
                h.screw((.069,-.025,z),.0032,'Y',nickel)
    for k,(x,y,ang) in enumerate(((-.874,-.181,-.41),(-.521,-.149,.26),(-1.172,-.146,-.63))):
        with h.group('Psyche / removed board and assembly '+str(k+1),(x,y,.020 if k==1 else .008),ang):
            if k==1:
                h.box('Memory disk / textured shell',(0,0,0),(.094,.088,.008),graphite,.0019)
                h.box('Memory disk / label',(0,-.023,.0046),(.061,.027,.001),paper,.0003)
                h.box('Memory disk / shutter',(0,.025,.0051),(.029,.026,.0014),aluminium,.0005)
                continue
            h.box('Board offcut / layered laminate',(0,0,.0033),(.118,.072,.004),green if k==0 else brown,.001)
            h.box('Board offcut / loose component',(0,.006,.0102),(.039,.027,.008),chip,.0017)
            for j in range(14):
                u=(j-6.5)*.0067
                h.box('Board offcut / oxidized gold finger',(u,-.032,.006),(.0039,.008,.002),bronze,.00028)
                h.rod('Board offcut / signal trace',(u*.74,.001,.006),(u,-.026,.006),.00067,bronze,n=5)
    # Sparse black hooks are authored in 3D with strain-reliefs; the port geometry is not overbuilt
    # into a late-series ceiling rig. The shorter foreground lead is intentionally unplugged.
    def cable(name,pts,r=.0073):
        h.sweep(name,pts,r,wire,n=11,sub=4)
    cable('Psyche cord / low bus to recipient',
        [(-1.25,.444,.183),(-1.194,.437,.170),(-1.143,.355,.085),(-1.156,.182,.024),
         (-1.024,.107,.011),(-.899,.213,.027),at((-.14,.15,.107))])
    cable('Psyche cord / power along rear of floor',
        [(-1.08,.865,.165),(-.997,.971,.092),(-.881,1.073,.017),(-.724,1.231,.010),
         (-.489,1.433,.008),(-.325,1.739,.012),(-.112,2.044,.020),(.014,2.158,.084)])
    cable('Psyche cord / unseated workshop loop',
        [(-1.382,-.061,.016),(-1.39,-.214,.012),(-1.305,-.305,.0084),(-1.233,-.241,.009),
         (-1.282,-.157,.009),(-1.369,-.196,.010),(-1.345,-.351,.010),(-1.231,-.431,.011),
         (-1.09,-.436,.010),(-1.014,-.501,.017)],.0062)
    for p,a in [((-1.382,-.061,.016),.05),((-1.014,-.501,.017),-.80)]:
        h.box('Tether / capped grip',p,(.024,.033,.019),graphite,.004,rot=a)
    ctx.update()
    ctx.view('A work in progress',(.083,-1.99,1.553),(.195,.79,.656),25.4,primary=True)
    ctx.view('Down among the open cases',(.039,-.880,1.06),(-.631,.572,.343),29,focus=1.66,aperture=8)
    ctx.note('https://lainarchive.com/books/inside-restore/pages/0223.jpg ; https://lainarchive.com/books/inside-restore/pages/0224.jpg',
             'Published A8/A9 settei: paired shallow rectangular ceiling fittings, a floor-low mattress next to the window, and toys on the sill and along the mattress edge. The dimensions are interpreted, not traced.' )
    ctx.note(FRAME+' ; official Visual Experiments Lain printed pp.16–17: '+GUIDE,
             'Layer 03: desk surface is left bare. Paired narrow silver drives sit on the low unit; the hollow long case, upright inserts, loose boards and three short cords occupy the wood floor to the left of a clear route. Low olive bed and sill figures survive.',
             'Case dimensions, rear connections and unseen seams are plausible original reconstructions from the visible silhouettes; characters are not modeled.')
