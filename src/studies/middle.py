"""Layer 09 — room geometry plate. No show imagery embedded.
Blocking notes: L09 gallery stills 4, 6, 9, 13; Anique 09-C27 supports cool practical only.
The place of the unchanged bedroom shell, trims and precise unseen finishes are reconstructions.
"""
from math import pi, sin
from mathutils import Vector as V
import bpy

REFS=[
 ("Anique, Layer 09-C27, studio / license identification and cyan screen spill", "https://digitalart.anique.jp/works/42"),
 ("Layer 09, still 4, fan-hosted episode frame, silhouette window and suspended leads", "https://lainru.org/storage/gallery/Screenshots/layer_09_00004.jpg"),
 ("Layer 09, still 6, fan-hosted episode frame, diagonal outdoor mains", "https://lainru.org/storage/gallery/Screenshots/layer_09_00006.jpg"),
 ("Layer 09, still 9, fan-hosted episode frame, raised cool CRT left / ribbed bank right", "https://lainru.org/storage/gallery/Screenshots/layer_09_00009.jpg"),
 ("Layer 09, still 13, fan-hosted episode frame, sparse CRT light and localized green gear", "https://lainru.org/storage/gallery/Screenshots/layer_09_00013.jpg"),
 ("Visual Experiments Lain, printed p.46, officially published guide (an independently hosted scan), expanding NAVI and storyboards", "https://attachments.are.na/31875635/0117785d5e013e86a84ef7778002d3f6.pdf")
]
CAMERAS = {
 "09 | Through the equipment": ((-.455,.741,.691),(1.93,.98,1.228),28.5),
 "09 | From the clear strip": ((-.536,.702,1.55),(1.94,1.04,1.268),26.),
 "09 | Toward the terminal bank": ((-.239,-1.923,1.431),(.011,1.837,1.105),25.)
}

def getm(ctx,prefix,fallback):
    ls=[m for m in bpy.data.materials if m.name.startswith(prefix)]
    return ls[0] if ls else fallback

def model(ctx):
    h=ctx.h
    ctx.use("Study 09 | Reblocked equipment and low terminal")
    resin=h.mat("L09 · Carbon-black vented ABS","25272a",.41,coat=.12,micro=820,grit=.21,noise=8)
    gun=h.mat("L09 · Charcoal enamel / heavy panels","303237",.49,.31,micro=660,grit=.12,noise=7)
    steel=h.mat("L09 · Black oxide / machined flanges","717270",.49,.84,micro=600,grit=.12,noise=14)
    rubber=h.mat("L09 · Soot-black EPDM gasket","16171a",.60,coat=.03,micro=780,grit=.20)
    dark=getm(ctx,'Recesses',rubber)
    oldgrey=h.mat("L09 · Graphite tint / monitor housing","81847f",.42,coat=.08,micro=785,grit=.19,noise=8)
    cable=h.mat("L09 · Pressure-hose jacket","292c30",.435,coat=.09,micro=540,grit=.15,noise=9)
    wire=getm(ctx,'Cable  /  black PVC',cable)
    amber=getm(ctx,'LED  /  tungsten',h.mat("L09 · Amber indicator","fbc86a",.3,emit=1.6))
    red=getm(ctx,'LED  /  red',amber)
    green=getm(ctx,'LED  /  phosphor green',amber)
    crt=h.mat("L09 · Cool cyan raster / physical face","78d5ff",.185,coat=.42,emit=4.2,micro=900)
    cn=crt.node_tree.nodes;cl=crt.node_tree.links;cb=next(n for n in cn if n.type=='BSDF_PRINCIPLED')
    tex=cn.new('ShaderNodeTexCoord');sep=cn.new('ShaderNodeSeparateXYZ');cl.new(tex.outputs['UV'],sep.inputs[0])
    waves=cn.new('ShaderNodeMath');waves.operation='MULTIPLY';waves.inputs[1].default_value=650.;cl.new(sep.outputs['Y'],waves.inputs[0])
    s=cn.new('ShaderNodeMath');s.operation='SINE';cl.new(waves.outputs[0],s.inputs[0])
    mod=cn.new('ShaderNodeMath');mod.operation='MULTIPLY_ADD';mod.inputs[1].default_value=.09;mod.inputs[2].default_value=4.2
    cl.new(s.outputs[0],mod.inputs[0]);cl.new(mod.outputs[0],cb.inputs['Emission Strength'])
    redcase=h.mat("L09 · Tinted filter glass / indicator","464331",.31,coat=.20,micro=650)
    caseangle=-1.27
    rx,ry=1.258,1.585
    def ring(name,p,r,R,d,mat,dir):
        dvec=V(dir).normalized(); q=dvec.to_track_quat('Z','Y')
        verts=[];faces=[];N=28
        for rad,z in ((R,0),(R,d),(r,d),(r,0)):
            from math import sin,cos,tau
            verts.extend((rad*cos(j*tau/N),rad*sin(j*tau/N),z) for j in range(N))
        for i in range(4):
            for j in range(N):
                k=(j+1)%N;ii=(i+1)%4
                faces.append((i*N+j,i*N+k,ii*N+k,ii*N+j))
        return h.put(name,h.mesh(name,verts,faces,mat,smooth=True),p,q)
    with h.group("L09 · window-left four-deck NAVI auxiliary stack",(rx,ry,0),caseangle):
        for y in (.037,.425):
            for x in (-.193,.193):h.box("Hollow rubber stand",(x,y,.021),(.065,.056,.042),rubber,.004)
        for k,(w,z,depth) in enumerate(((.474,.118,.463),(.461,.275,.443),(.506,.429,.425),(.485,.597,.425))):
            rail=.011
            front=-.016-(.008 if k==1 else 0)
            h.box("Deep steel chassis",(0,.234,z),(w,depth,.147),[gun,steel,resin,gun][k],.006,seg=4)
            h.box("Distinct bezel / folded front",(0,front,z),(w+.017,.036,.135),gun if k%2 else resin,.0049)
            for x in (-w*.438,w*.438):
                h.box("Folded pull lug",(x,front-.033,z),(.026,.056,.059),steel,.004)
                h.screw((x,front-.064,z-.016),.0042,'Y',steel)
            h.box("Inset removable drive carrier",(-.020,front-.020,z+.011),(w*.66,.009,.052),rubber,.0015)
            h.box("Slot lower lip",(-.020,front-.024,z-.013),(w*.66,.016,.0047),steel,.00078)
            for i in range(5):
                x=.085+i*.023
                h.cyl("Status · black gasket",(x,front-.020,z-.043),.0061,.007,dark,'Y',14)
                h.cyl("Status · solid lens",(x,front-.0242,z-.043),.00365,.0045,[amber,red,redcase,green,redcase][(i+k)%5],'Y',16,.0008)
            for j in range(11):
                h.box("Stamped top slit",(-.107+j*.021,.371,z+.0748),(.011,.047,.0014),dark,.0004)
        with h.group("L09 · low window-side CRT",(0,.021,.673),(0,0,-.089)):
            h.box("Tilt plinth",(0,.185,.028),(.376,.341,.056),resin,.014,seg=6)
            h.cyl("Black tilt bearing",(0,.171,.061),.095,.039,rubber,n=34,w=.006)
            with h.group("Bulged ABS monitor",(.0,.014,.241)):
                h.shell("Moulded angular outer mask",[(-.042,.458,.351,.025,0),(-.034,.469,.375,.027,0),(-.014,.472,.379,.030,0),(.09,.468,.373,.025,0),(.116,.459,.361,.023,0),(.271,.376,.315,.037,.02),(.337,.312,.266,.04,.042)],oldgrey,8)
                h.box("CRT shoulder cap",(0,.346,.042),(.309,.034,.258),resin,.014,seg=6)
                # Visible bezel curb and separate moving glass: no identical planes.
                h.shell("Moulded front to inner lip",[(-.042,.458,.351,.025,0),(-.043,.398,.314,.020,.012),(-.043,.375,.285,.018,.023),(-.035,.369,.279,.017,.024),(-.017,.362,.271,.019,.024)],gun,8)
                def surface(u,v):
                    x=2*u-1;z=2*v-1
                    return (.179*x*(1-.024*z**10),-.044+.023*x*x+.018*z*z,.024+.127*z*(1-.023*x**10))
                h.grid("Convex blue-white phosphor",(0,0,0),44,36,surface,crt)
                for i in range(11):
                    h.box("CRT side heat gill",(.220,.119+.012*i,.033),(.0024,.0067,.095),dark,.0007)
                h.box("Recessed trim strip",(0,-.040,-.149),(.266,.009,.016),gun,.002)
                for i in range(3):h.screw((-.108+.028*i,-.048,-.150),.0039,'Y',steel,True)
                h.cyl("Power state",(0.111,-.049,-.149),.004,.0057,amber,'Y',16,.0005)
                h.area("L09 practical • close cyan CRT",(0,-.078,.031),(0,-.8,.02),.37,10.4,"86d8ff",.25)
                h.box("CRT return I/O escutcheon",(.02,.366,-.026),(.163,.014,.049),gun,.003)
                for k in (-1,1):
                    x=.022+k*.039
                    h.cyl("CRT return • connector shoulder",(x,.379,-.026),.014,.022,steel,'Y',18,.0011)
                    h.sweep("CRT return • dressed lead",[(x,.388,-.026),(x,.428,-.027),(x,.472,-.093),(x,.485,-.200),(x,.429,-.322),(x,.429,-.368)],.0075,wire,12,7)
    # The dark bank closes the right side of the warm-window composition.
    bx,by=1.325,.445
    with h.group("L09 · right bank / upright ribbed heat exchanger",(bx,by,0),-pi/2):
        for x in (-.234,.234):
            for y in (-.017,.421):
                h.box("Recessed load pad",(x,y,.032),(.070,.068,.064),rubber,.008)
        h.box("Backsteel cabinet",(0,.223,.713),(.548,.496,1.36),gun,.014,seg=5)
        h.box("Service top",(0,.225,1.407),(.565,.524,.041),steel,.006)
        h.box("Sunk face plate",(0,-.029,.700),(.513,.028,1.245),resin,.007)
        h.box("Ribbed exchanger • dark setback",(0,-.045,.591),(.486,.017,.966),dark,.004)
        for j in range(10):
            x=(j-4.5)*.046
            # Nine vertical radiused ends, not decorative pinstripes.
            h.sweep("Joined drawn aluminum radiator rib",[(x,-.048,.115),(x,-.058,.128),(x,-.071,.169),(x,-.071,.998),(x,-.057,1.052),(x,-.047,1.061)],.0106,gun if j%3 else steel,12,8)
        for z in (.083,1.092):
            h.box("Exchanger end crossbar",(0,-.049,z),(.492,.032,.026),steel,.003)
            for x in (-.210,.210):h.screw((x,-.068,z),.0036,'Y',steel)
        for i in range(2):
            z=1.203+i*.087
            h.box("Status cassette",(0,-.048,z),(.491,.025,.066),resin,.003)
            for j in range(5):
                h.cyl("Cassette witness light",(.010+j*.028,-.065,z+.002),.0031,.005,[redcase,amber,redcase,red,green][(i+j)%5],'Y',12,.0006)
            h.box("Diagnostic DIN key",(-.150,-.067,z),(.053,.013,.015),dark,.0014)
        # Local green service light used solely for the #13 room pass.
        h.area("L09 practical • green rack inspection",(-.173,-.070,.995),(.047,-.008,.53),.29,0.0,"8fb674",.11)
        for x in (-.17,.17):
            ring("Top transfer seat",(x,.18,1.427),.052,.069,.018,steel,(0,0,1))
            ring("Reinforced elbow lock",(x,.18,1.442),.050,.061,.029,steel,(0,0,1))
    # Motive conduits carry load from the ceiling and the two hardware banks.
    def route(identifier,pts,r,rib,material):
        h.sweep(identifier,pts,r,material,18,12,rib,.093)
        for p0,p1 in [(pts[0],pts[1]),(pts[-1],pts[-2])]:
            p=V(p0);t=(V(p1)-p).normalized()
            ring(identifier+" / seated bulkhead",p-t*.009,r*.94,r*1.27,.026,steel,t)
            ring(identifier+" / compression sleeve",p+t*.014,r*1.05,r*1.19,.026,rubber,t)
    route("L09 · window-right pressure loop",[(1.505,.615,1.467),(1.506,.617,1.668),(1.644,.60,1.855),(1.687,.555,2.105),(1.539,.418,2.293),(1.237,.369,2.355),(1.085,.365,2.423),(1.045,.365,2.455),(1.045,.365,2.487),(1.045,.365,2.516)],.050,.024,cable)
    route("L09 · black intake loop",[(1.505,.275,1.467),(1.510,.275,1.641),(1.530,.216,1.834),(1.319,.103,1.972),(1.211,.031,2.172),(1.183,.067,2.374),(1.203,.080,2.522)],.050,.031,cable)
    left_hose=[(1.209,1.513,.275),(1.185,1.486,.278),(1.148,1.355,.311),(1.067,1.302,.362),(.898,1.212,.459),(.650,1.237,.675),(.470,1.274,.940),(.405,1.327,1.435),(.301,1.442,1.831),(.233,1.632,2.29),(.175,1.742,2.498)]
    route("L09 · foreground arterial cable",left_hose,.033,.018,cable)
    h.box("Auxiliary rack / steel service gland",(1.240,1.525,.275),(.105,.047,.117),gun,.010,rot=caseangle)
    h.box("Left ceiling compression plate",(.174,1.746,2.527),(.179,.141,.023),steel,.003)
    for i,delta in enumerate((-.066,-.096,-.127)):
        add=V((.017,delta,.014+.008*i))
        tail=[V(p)+add*(.78+.21*sin(k*.57)) for k,p in enumerate(left_hose)]
        tail[0]=V((1.220,1.502+.019*i,.311+.019*i))
        tail[-1]=V((.174+.04*(i-1),1.746,2.518))
        h.sweep("L09 · observer-side lean cable",tail,.0078+.0012*i,wire,12,7)
        p=tail[0];h.rod("Cable plate / compressive grommet",p-V((.007,0,0)),p+V((.018,0,0)),.013,steel,16,.001)
    h.box("Ceiling seat • right-internal elbow",(1.045,.365,2.520),(.151,.143,.035),steel,.003)
    h.box("Ceiling seat • right-external elbow",(1.202,.080,2.517),(.161,.149,.039),steel,.003)
    # Open human-height reveal between the cabinet faces, with only floor-height seat pad.
    with h.group("L09 · inferred kneeling pad",(1.330,.994,.016),.026):
        cloth=h.mat("L09 · Charcoal felt / floor work pad","4b4439",.83,sheen=.15,micro=1300,grit=.20,noise=18)
        seam=h.mat("L09 · Binding for felt pad","38312a",.67,sheen=.12,micro=990)
        def flat(u,v):
            x=(u-.5)*.57;y=(v-.5)*.39
            z=.003 + .007*(abs(2*u-1)*abs(2*v-1))**7+.0015*sin(21*u+12*v)+.003*sin(pi*u)*sin(pi*v)
            return (x,y,z)
        pad=h.grid("Thin wool service pad",(0,0,0),36,28,flat,cloth)
        mod=pad.modifiers.new("Compressed felt","SOLIDIFY");mod.thickness=.009;mod.offset=-1
        border=[flat(i/30,0) for i in range(31)]+[flat(1,i/30) for i in range(1,31)]+[flat(1-i/30,1) for i in range(1,31)]+[flat(0,1-i/30) for i in range(1,31)]
        h.sweep("Woven pad binding",border,.0025,seam,7,0)
    return CAMERAS

def stage_sill(ctx):
    h=ctx.h;ctx.use("Five seated toys + two silhouettes")
    for name,y,rot in (
        ('01  •  Taro',.155,-1.31),
        ('02  •  Little bear',.579,-1.59),
        ('03  •  Mugi',1.089,-1.55),
        ('04  •  Panda',.825,-1.402),
        ('05  •  Cinnamon',1.787,-1.57),
    ):
        base=ctx.obj(name)
        ctx.clone(name,location=(base.location.x,y,base.location.z),rotation=rot)
    felts=[
        h.mat("L09 · Inclined owl / denim felt","4d4850",.73,sheen=.30,micro=1950,grit=.23,noise=46),
        h.mat("L09 · Dropped cat / gray felt","5c4e42",.76,sheen=.33,micro=1600,grit=.23,noise=34),
        h.mat("L09 · Turned-out felt pad","8f8165",.7,sheen=.38,micro=1400,grit=.19,noise=17)]
    thread=getm(ctx,'Embroidery  /  dark',felts[0])
    eye=getm(ctx,'Glass bead',thread)
    for i,(name,y,angle) in enumerate((
        ('A quiet felt owl',1.426,-1.40),('A small folded felt cat',.374,-1.70))):
        with h.group(name,(1.949,y,1.038),angle):
            bh=(.119 if i==0 else .098)
            h.sphere("Body / closed bagged felt",(0,.007,bh-.0006),(.078,.058,bh),felts[i],n=39,st=22,warp=.043,seed=37+i)
            for x in (-.052,.052):
                h.sphere("Stuffed paw seated in pile",(x,-.025,.020),(.036,.044,.0205),felts[i],n=34,st=16,warp=.057)
            for sg in (-1,1):
                h.sphere("Lofted ear seam",(sg*.051,.009,bh*2-.021),(.027,.027,.039),felts[i],(0,sg*.43,0),n=26,st=12,warp=.042)
                h.sphere("Topstitched eye patch",(sg*.026,-.044,bh*1.49),(.025,.015,.028),felts[2],n=31,st=15)
                h.sphere("Threaded black bead",(sg*.026,-.058,bh*1.49),(.008,.007,.009),eye,n=20,st=12)
            h.sphere("Padded embroidery beak",(0,-.061,bh*1.36),(.014,.007,.010),thread,n=24,st=14)
            from math import cos,sin,tau
            for j in range(29):
                t=(j+.5)*tau/29;pt=lambda a:(.076*cos(a),.007+.057*sin(a),bh-.010)
                h.rod("Running seam in wool",pt(t-.021),pt(t+.021),.00052,thread,6)

def shell_details(ctx):
    h=ctx.h
    ctx.use('Decided settei · low floor distributor')
    metal=h.mat("L09 · Service hub / stamped gray steel","777a76",.50,.67,micro=720,grit=.18,noise=9)
    rubber=getm(ctx,'Rubber  /',metal); cable=getm(ctx,'Cable  /  black PVC',rubber); brass=getm(ctx,'Brass ferrules',metal)
    with h.group("Sheet 28 · low circular fan-out box",(-.885,-1.900,0),.11):
        for sg in (-1,1):
            for sv in (-1,1):h.box("Distributor isolation foot",(sg*.078,sv*.054,.010),(.040,.030,.020),rubber,.004)
        h.cyl("Flattened stamped distributor", (0,0,.043), .129,.057,metal,n=12,w=.004)
        h.cyl("Gasket below service lid", (0,0,.0719), .118,.0043,rubber,n=32,w=.0009)
        h.cyl("Lid / aluminium crown", (0,0,.077), .113,.006,metal,n=30,w=.0020)
        h.box("Label recess 09",(0,.008,.0808),(.103,.036,.0020),rubber,.0013)
        for sx in (-1,1):
            for sy in (-1,1):h.screw((sx*.056,sy*.070,.0802),.0045,'Z',metal,True)
        for k,x in enumerate((-.079,-.030,.024,.074)):
            y=.105-abs(x)*.14
            p=V((x,y,.0418))
            h.rod("Hub keyed neck",p-V((0,.007,0)),p+V((0,.034,0)),.013 if k%2 else .016,brass,8,.0013)
            h.rod("Engaged neoprene boot",p+V((0,.030,0)),p+V((0,.055,0)),.012,rubber,16,.002)
            h.sweep("Floor breakout to left wall",[(x,y+.048,.042),(x,y+.075,.040),(x-.014,.186+.013*k,.025),
               (-.124+.025*k,.187+.017*k,.0140),(-.217+.020*k,.157+.019*k,.0143),
               (-.304+.014*k,.128+.017*k,.026),(-.338+.013*k,.106+.017*k,.041),
               (-.359,.095+.017*k,.051+.003*k)],.0095 if k%2 else .0115,cable,13,9)
        for k in range(2):
            x=(-.050,.033)[k]
            h.rod("Rubber dust cap",(x,-.109,.045),(x,-.137,.045),.015,rubber,16,.0015)
    h.box("Fan-out / entry-bay low receiver",(-1.280,-1.817,.054),(.150,.083,.104),metal,.006)
def apply(ctx):
    # Collapse the bespoke rain-room window-side cabinet and route, not merely its illumination.
    omit=[n for n in (
         'Window  /  stacked SCSI peripherals',
         'D/03  •  Exhaust  /  window return',
         'Portable  /  book computer',
         'Suspension 03  •  Exhaust  /  window return',
         'Suspension 04  •  Exhaust  /  window return',
         'Suspension 05  •  Exhaust  /  window return')
          if n in ctx.base.objects]
    ctx.drop(omit)
    omit_heads=[o for o in ctx.scene.objects
        if o.type=='EMPTY' and o.name.startswith('Hardware carton') and o.location.x>1.2]
    ctx.drop(omit_heads)
    ctx.drop_where(lambda o:o.name.startswith((
        'SCSI / seated peripheral lead','SCSI / rear adapter gasket','Loom  /  return drops'))
        or o.name in {'Cable tie.024','Tie head.024'}
        or (o.name.startswith(('Harness / seated flange','Harness / keyed body','Harness / molded tail','Strain relief / flex rib'))
        and o.location.x>1.2 and 1.4<o.location.y<2.09 and o.location.z<.17))
    # Bed remains a tangible part of the apartment but is tucked away from the new bank.
    frame=ctx.obj("Low bed  /  frame")
    ctx.use("Inferred furniture pocket")
    bed=ctx.clone(frame,location=(frame.location.x,frame.location.y-.189,frame.location.z))
    bed.scale.z*=.594
    ctx.drop([o for o in bed.children_recursive if 'Headboard' in o.name],recursive=False)
    chair=ctx.clone("Operator  /  swivel chair",location=(.195,1.735,.0),rotation=-.16)
    chair.scale.z*=.846
    stage_sill(ctx)
    model(ctx)
    shell_details(ctx)
    ctx.note("https://lainarchive.com/books/inside-restore/pages/0165.jpg",
        "Original approved sheet 28 is marked 増殖するNAVI #9; it provided the low branching floor distributor and layers of window-side hardware.",
        "Exact shell gauges and duct attachment locations cannot be measured from the drawing.")
    ctx.note("https://lainarchive.com/books/inside-restore/pages/0223.jpg ; https://lainarchive.com/books/inside-restore/pages/0224.jpg",
        "A8/A9 stamped 決定稿 support the long shallow mattress and two flush rectangular ceiling lights.",
        "A8/A9 depict the earlier household layout; the #9 gear placement follows sheet 28 and released episode frames.")
    primary,low,corridor=('09 | From the clear strip','09 | Through the equipment','09 | Toward the terminal bank')
    ctx.view(primary,*CAMERAS[primary],primary=True)
    ctx.view(low,*CAMERAS[low])
    ctx.view(corridor,*CAMERAS[corridor])
    ctx.note(REFS[0][1],"Licensed C27 informs the saturated cyan screen practical against black.",
      "Character close-up cannot establish room geometry; the layout uses the separately cited aired frames.")
    ctx.note(REFS[1][1],"Loaded foreground conduits and seven varying toy silhouettes across the bank of light.",
      "Toy species and details in silhouette, exact materials and ceiling attachments are reconstruction.")
    ctx.note(REFS[3][1],"Left raised 4:3 CRT on four low drive decks versus right dark upright with long vertical radiator ribs, leaving a low reveal between.",
      "Seat pad and unchanged apartment shell are inferred; no animation frame used as a texture.")
    ctx.note(REFS[4][1],"Spare aisle camera leaves the large hoses framing the viewer; isolated coloured status indicators remain visible.",
      "Alternate night light does not make the separate Wired overlays into physical objects.")
    ctx.note(REFS[5][1],"Published visual guide, printed p.46, cross-reference for the expanding NAVI / storyboard material.",
      "Source used as design context, not a metric floor plan.")
