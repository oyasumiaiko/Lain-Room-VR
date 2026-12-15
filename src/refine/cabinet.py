"""Physical openings, mounted hardware and period-service wiring for the left banks.
Patch operations are localized to an isolated, reopened scene. All additions remain editable.
"""
import bpy
import math
from mathutils import Vector
from mathutils.bvhtree import BVHTree

def apply(ctx):
    h=ctx.h; get=ctx.obj; mat=ctx.material
    steel=mat('Steel  /  polished edge'); nickel=mat('Nickel'); brushed=mat('Satin aluminum')
    dark=mat('Gunmetal  /  rack'); shut=mat('Recesses'); gasket=mat('CRT  /  aperture mask')
    brass=mat('Brass ferrules'); copper=mat('Copper  /  heat bloom'); ivory=mat('ABS  /  old ivory')
    pvc=mat('Cable  /  black PVC'); bakelite=mat('Bakelite'); enamel=mat('Enamel  /  anthracite')
    red=mat('Vulcanized rubber  /  cinnabar'); umber=mat('Ochre heat-shrink'); grey=mat('Cable  /  unbleached')
    etch=mat('Copper  /  lacquer')
    def base(o, s): return o.name==s or (o.name.startswith(s+'.') and o.name[len(s)+1:].isdigit())
    def in_group(o,s,recur=False): return [p for p in (o.children_recursive if recur else o.children) if base(p,s)]
    def remove(*objs):
        for o in objs: bpy.data.objects.remove(o,do_unlink=True)
    def only(obj,n):
        r=in_group(obj,n); assert len(r)==1,(obj.name,n,len(r)); return r[0]
    def stamp(target,cutter):
        # Evaluate the cut itself but keep the outer edge bevel live so all faces stay editable.
        ctx.update()
        if target.data.users>1: target.data=target.data.copy()
        m=target.modifiers.new('Punched clearance','BOOLEAN'); m.operation='DIFFERENCE'; m.solver='EXACT'; m.object=cutter
        bpy.context.view_layer.objects.active=target
        if len(target.modifiers)>1: bpy.ops.object.modifier_move_to_index(modifier=m.name,index=0)
        bpy.ops.object.modifier_apply(modifier=m.name)
        remove(cutter)
    def bounds(o,frame):
        M=frame.matrix_world.inverted() @ o.matrix_world
        pts=[M@v.co for v in o.data.vertices]
        return [[fn(p[i] for p in pts) for i in range(3)] for fn in (min,max)]
    def penetrations(rod,targets):
        dg=bpy.context.evaluated_depsgraph_get()
        a=BVHTree.FromObject(rod,dg)
        out=0
        for t in targets:
            M=rod.matrix_world.inverted() @ t.matrix_world
            ev=t.evaluated_get(dg); m=ev.to_mesh()
            try:
                b=BVHTree.FromPolygons([M @ v.co for v in m.vertices], [tuple(p.vertices) for p in m.polygons])
                out+=len(a.overlap(b))
            finally:ev.to_mesh_clear()
        return out
    def ring_clear(o,px,pz,axis_coord,frame,dist):
        me=o.evaluated_get(bpy.context.evaluated_depsgraph_get())
        inv=me.matrix_world.inverted()
        src=inv @ (frame.matrix_world @ Vector((px,axis_coord,pz)))
        d=inv.to_3x3() @ (frame.matrix_world.to_3x3() @ Vector((0,1,0)))
        return not me.ray_cast(src,d.normalized(),distance=dist)[0]

    # West twin cabinets: front door, gasket, fan frame and body all have actual
    # concentric openings, not painted wells on top of solid panels.
    ctx.use('V2  •  14 | punched intakes and guard mounts')
    west=get('West  /  free-standing units')
    fans=in_group(west,'Host cooler')
    assert len(fans)==4
    original_faces=[]; final_faces=[]; airflow=0
    blades_proof=[]; uncut_proof=0; cut_proof=0
    for fan in fans:
        x,y,z=fan.location
        idx=int(x>0); door=get('Access door'+('.001' if idx else '')); frame=get('Access frame'+('.001' if idx else ''))
        case=get('Host cabinet'+('.001' if idx else '')); body=only(fan,'Die-cast body')
        bo=bounds(body,west); do=bounds(door,west)
        original_faces.append(round(abs(bo[1][1]-do[1][1])*1000,6))
        assert not ring_clear(door,x,z,-.04,west,.057)
        uncut_proof+=1
        with ctx.parent(west):
            for obj,r,center,depth in [(door,.126,.002,.053),(frame,.128,.012,.055),(case,.131,.061,.124)]:
                stamp(obj,h.cyl('Temporary round punch',(x,center,z),r,depth,shut,'Y',80))
            assert ring_clear(door,x,z,-.04,west,.057)
            assert ring_clear(frame,x,z,-.037,west,.074)
            assert ring_clear(case,x,z,-.04,west,.129)
            cut_proof+=3
            # Black backer well, visible only through the darkened rotor to stop the eye at the heat sink.
            h.cyl('Air path  /  recessed backing disk',(x,.098,z),.129,.005,shut,'Y',56,.0016)
            for i in range(11):
                s=(i-5)*.0185; d=2*math.sqrt(.123**2-s**2)
                h.box('Heat exchanger  /  folded fin',(x+s,.089,z),(.00175,.02,d),dark,.00055)
        # Shift panel bore plate forwards 3 mm; a narrow front seal keys the casting to the door.
        body.location.y-=.003
        with ctx.parent(fan):
            stamp(body,h.cyl('Temporary bore punch',(0,.006,0),.123,.068,shut,'Y',80))
            assert ring_clear(body,0,0,-.04,fan,.073)
            cut_proof+=1
            rv=only(fan,'Fan recess')
            remove(rv)
            # Retain the rings but replace diagonal strokes with four guarded, genuinely mounted stays.
            remove(*in_group(fan,'Guard strut'))
            for i in range(4):
                a=math.tau*(i+.50)/4
                u,v=math.cos(a),math.sin(a)
                h.sweep('Guard  /  anchored radial stay',[(u*r,p,v*r) for r,p in
                    ((.028,-.027),(.106,-.027),(.123,-.022),(.131,-.014),(.139,-.009))],
                    .00145,nickel,9,5)
                h.box('Guard  /  folded mounting ear',(u*.139,-.008,v*.139),(.013,.0044,.012),brushed,.0024)
                h.screw((u*.139,-.011,v*.139),.00265,'Y',nickel,slotted=True)
            h.torus('Casting  /  seated seal',(0,.002,0),.126,.0019,gasket,'Y',72,8)
            h.torus('Guard  /  heavy perimeter wire',(0,-.022,0),.121,.00135,nickel,'Y',64,8)
            for o in fan.children:
                if any(base(o,k) for k in ('Pressed blade','Fan hub','Fan label')) or o.name.startswith('Silk • 11'):
                    o.location.y+=.006
            ctx.update()
            blades_proof.append(min(bounds(o,fan)[0][1] for o in in_group(fan,'Pressed blade')))
            final_faces.append(round(abs(bounds(body,west)[1][1]-do[1][1])*1000,4))
            assert final_faces[-1]>=2.9
            airflow+=1
    assert all(y>-.013 for y in blades_proof)
    ctx.note('Four West intake doors and castings had overlapping/coplanar back faces. Stamped intake holes through fascia / gasket / cabinet; pierced castings and fitted removable 4-point guard posts over recessed rotors.',
             {'full_face_pair_count':4,'face_separation_mm':original_faces,'center_ray_blocked_fascias':uncut_proof},
             {'face_separation_mm':final_faces,'clear_component_ray_tests':cut_proof,'intake_paths':airflow,'minimum_blade_to_perimeter_guard_mm':round((min(blades_proof)+.022-.00135)*1000,2)})

    # Open controller: physically recess the side shell and mount every visible card with hardware.
    ctx.use('V2  •  13 | H-02 exposed service bay')
    H=get('H-02  /  monitor base')
    rails=in_group(H,'Card guide')+in_group(H,'Service rail')
    old_drains=[get('Copper  /  side drain'+s) for s in ('','.001')]
    before_cross=[penetrations(o,rails) for o in old_drains]; assert all(n>0 for n in before_cross),before_cross
    press=only(H,'Pale presswork')
    with ctx.parent(H):
        stamp(press,h.box('Temporary service bay punch',(.304,.344,.466),(.199,.572,.601),shut))
        remove(only(H,'Chassis cavity'))
        turbine=only(H,'Main turbine')
        foundation=only(H,'Blower  /  foundation')
        # A real rotor opening stops in a molded plenum. Centre was formerly occupied
        # by two overlapping blind black cylinders and several millimetres of the body.
        remove(only(H,'Blower  /  darkness'),only(turbine,'Fan recess'))
        for o,r,cy,d in [(foundation,.234,-.040,.100),(only(H,'Enclosure  /  face'),.229,.004,.100),
                         (only(H,'Enclosure  /  gasket'),.229,.014,.096),(press,.223,.051,.146)]:
            stamp(o,h.cyl('Temporary turbine bore punch',(0,cy,.481),r,d,shut,'Y',84))
        assert ring_clear(only(H,'Enclosure  /  face'),0,.481,-.032,H,.081)
        # Build an actual thin-walled duct sleeve, open from front to rear.
        sp=[]; sf=[]; N=72
        for r,y in [(.218,-.014),(.2223,-.014),(.2223,.112),(.218,.112)]:
            sp.extend((r*math.cos(i*math.tau/N),y,.481+r*math.sin(i*math.tau/N)) for i in range(N))
        for k in range(4):
            for i in range(N):
                a=k*N+i; b=k*N+(i+1)%N; d=((k+1)%4)*N+i; c=((k+1)%4)*N+(i+1)%N
                sf.append((a,d,c,b))
        h.put('Main air plenum  /  hollow rolled shroud',h.mesh('Rolled steel duct lip',sp,sf,dark,smooth=True),(0,0,0))
        h.cyl('Main air plenum  /  rear wall',(0,.117,.481),.221,.014,shut,'Y',72,.0014)
        for z in [.315,.359,.404,.449,.494,.539,.584,.629]:
            width=2*math.sqrt(.205**2-(z-.481)**2)
            h.box('Turbine  /  deep plenum vane',(0,.101,z),(width,.016,.0058),dark,.0015)
        h.box('Card bay  /  grounded darkened backing',(.224,.344,.466),(.017,.557,.585),enamel,.003)
        for y in [.064,.628]:
            h.box('Open bay  /  pressed shell return',(.26,y,.467),(.119,.010,.597),brushed,.002)
        for z in [.165,.767]:
            h.box('Open bay  /  upper and lower rebate',(.263,.345,z),(.112,.572,.012),dark,.002)
        for y in [.055,.638]:
            for z in [.172,.458,.749]:
                # Caged mounting brackets simultaneously pin rails and ground the outer shell.
                h.box('Rail angle  /  clinched terminal',(.328,y,z),(.059,.034,.029),brushed,.0018)
                h.cyl('Rail  /  shoulder washer',(.360,y,z),.0057,.0012,nickel,'X',16)
        for y in [.206,.483]:
            for z in [.313,.603]:
                for dy in [-.117,.117]:
                    for dz in [-.1185,.1185]:
                        h.rod('PCB  /  brass hex standoff',(.233,y+dy,z+dz),(.329,y+dy,z+dz),.0043,brass,6,.00055)
        for iy,y in enumerate([.109,.485]):
            for z in [.252,.802]:
                if z<.5:
                    h.box('Drain manifold  /  grounded spacer',(.264,y,z),(.100,.072,.045),dark,.003)
                h.box('Drain manifold  /  gasket',(.316,y,z),(.006,.079,.049),gasket,.002)
                h.box('Drain manifold  /  panel seat',(.326,y,z),(.015,.076,.043),brushed,.0025)
                for f in [-1,1]: h.screw((.335,y+f*.026,z),.0033,'X',steel,True)
                h.rod('Bulkhead neck',(.332,y,z),(.355,y,z),.0149,nickel,18,.00175)
                h.rod('Compression nut',(.346,y,z),(.363,y,z),.0181,brass,6,.001)
                h.rod('Compression olive',(.36,y,z),(.367,y,z),.013,nickel,32,.00075)
                # Tag and panel share a physical mounting flange, not a floating decal.
                zz=z-.030
                h.box('Drain ID  /  scored serial plate',(.331,y,zz),(.004,.064,.018),enamel,.0018)
                h.label((.33314,y,zz),.056,21 if iy==0 else 1,'X')
                for s in [-1,1]: h.cyl('Drain ID  /  peened rivet',(.3332,y+s*.029,zz),.00125,.0011,nickel,'X',12)
        new_drains=[]
        for i,y in enumerate([.109,.485]):
            x=.407+i*.018
            p=[(.361,y,.252),(.386,y,.252),(x-.005,y,.269),(x,y,.298),
               (x,y,.384),(x,y,.53),(x,y,.687),(x,y,.762),
               (x-.006,y,.786),(x-.021,y,.799),(.380,y,.802),(.361,y,.802)]
            r=.0093
            drain=h.sweep('Annealed copper  /  keyed drain',p,r,copper,18,7)
            new_drains.append(drain)
            for z in [.311,.698]:
                h.box('Stand-off  /  folded copper support',((.354+x)*.5,y+.014,z),(x-.312,.012,.015),dark,.0011)
                h.torus('Drain saddle  /  EPDM liner',(x,y,z),.0096,.0014,gasket,'Z',24,6)
                h.torus('Drain saddle  /  tin strap',(x,y,z),.0112,.00105,brushed,'Z',24,6)
                h.screw((.372,y+.014,z+.0081),.0031,'Z',nickel)
        ctx.update()
        clear_cross=[penetrations(o,rails) for o in new_drains]
        assert clear_cross==[0,0],clear_cross
    remove(*old_drains,get('Ferrule.022'),get('Ferrule.023'))
    assert not any(base(o,'Copper  /  side drain') for o in bpy.context.scene.objects)
    ctx.note('Copper drains penetrated H-02 guide and ended without fittings. Replaced with permanently supported returns ending 6 mm inside seated compression fittings above/below rails.',
        {'mesh_overlap_candidate_pairs_per_old_drain':before_cross,'properly_seated_drains':0},
        {'mesh_overlap_candidate_pairs_per_new_drain':clear_cross,'seated_ends':4,'supported_tube_locations':4})

    leads=[get('Inspection leads'+s) for s in ('','.001','.002','.003')]
    with ctx.parent(H):
        for i in range(4):
            y=.172+i*.032
            h.box('Instrumentation strip  /  plated carrier',(.362,y,.455),(.011,.030,.023),dark,.0012)
            h.cyl('Diagnostic jack  /  bulkhead',(.371,y,.455),.008,.010,brushed,'X',18,.0009)
            h.cyl('Diagnostic plug  /  keyed end',(.377,y,.455),.0061,.012,bakelite,'X',14,.0007)
            h.rod('Diagnostic plug  /  soft boot',(.382,y,.455),(.393,y,.455),.0049,pvc,14,.0011)
            h.box('Terminal board  /  socket strip',(.351,y+.016,.233),(.022,.025,.018),ivory,.002)
            h.box('Terminal board  /  lock plug',(.365,y+.016,.233),(.015,.012,.01),enamel,.001)
            h.rod('Inspection lower plug  /  strain relief',(.369,y+.016,.233),(.381,y+.016,.233),.0039,pvc,12,.0008)
            xx=.400+(1-(i-1.5)**2/2.3)*.019
            path=[(.379,y+.016,.233),(.392,y+.016,.233),(xx,y+.013,.251),
                  (xx,y+.009,.288),(xx,y-.006,.339),(xx,y-.011,.408),
                  (xx-.004,y-.005,.443),(.396,y,.455),(.389,y,.455)]
            pp=h.catmull(path,14)
            h.sweep('Shielded lead  /  keyed diagnostics',pp,.00315,[red,pvc,umber,grey][i],11,0)
            k=min(range(len(pp)),key=lambda j:abs(pp[j].z-.393))
            h.rod('Diagnostic ID  /  heatshrink sleeve',pp[k-1],pp[k+1],.00382,grey,14,.00055)
        h.box('Terminal board  /  bracket',(.336,.237,.218),(.027,.167,.017),brushed,.002)
        for y in [.158,.317]:h.screw((.35,y,.218),.0033,'X',steel)
    remove(*leads)
    ctx.note('H-02 diagnostic leads were free ends; each now connects keyed bulkhead-to-board with flexible boots.',0,8,'seated connector ends')

    # PCB artwork is part of the geometry. Miter contiguous traces and keep adjacent copper lanes
    # distinct. Take physically anchored extraction tabs and local calibration and silkscreen cues.
    boards=in_group(H,'Blower  /  control board')
    assert len(boards)==4
    for k,bd in enumerate(boards):
        old=only(bd,'Copper  /  signal tracks'); remove(old)
        with ctx.parent(bd):
            # One joined strip per lane, alternating asymmetrically between the card pairs.
            v=[];f=[]
            for j in range(7):
                q=j*.0029
                sign=1 if not k%2 else -1
                p=[(sign*(.031+q),-.098),(sign*(.031+q),-.063+q),
                   (sign*(.055+q),-.039+q),(sign*(.055+q),.064)]
                a=len(v)
                for u,(x,z) in enumerate(p):
                    # Exact perpendicular offset miter for right-angle to 45-degree segments.
                    def side(aa,bb):
                        dx=bb[0]-aa[0];dz=bb[1]-aa[1]; d=math.hypot(dx,dz)
                        return Vector((-dz/d,dx/d))
                    n0=side(p[u-1],p[u]) if u else side(p[0],p[1])
                    n1=side(p[u],p[u+1]) if u<len(p)-1 else n0
                    N=(n0+n1).normalized(); N*=.000172/max(.5,N.dot(n1))
                    v.extend([(x-N.x,-.00158,z-N.y),(x+N.x,-.00158,z+N.y)])
                    if u:f.append((a+2*u-2,a+2*u,a+2*u+1,a+2*u-1))
                    if u==0 or u==len(p)-1:
                        h.torus('Tinned through-via',(x,-.00162,z),.00065,.00017,brass,'Y',12,5)
            h.put('Copper  /  joined non-stacked signal paths',h.mesh('True miter PCB traces',v,f,etch),(0,0,0))
            for q in [-1,1]:
                x=q*.112
                h.box('Card ejector  /  hinge mount',(x,-.004,.072),(.013,.009,.044),brushed,.0012)
                h.sweep('Card ejector  /  folding handle',[(x,-.005,.081),(x,-.016,.084),(x,-.024,.076),
                        (x,-.023,.057),(x,-.013,.051),(x,-.005,.055)],.0029,enamel,9,4)
                h.cyl('Ejector  /  pivot pin',(x,-.008,.082),.0020,.016,nickel,'X',14)
            # Different populations, not repeated copies of an identical circuit board.
            if k in [0,3]:
                for i in range(3+k%2):
                    x=-.015+i*.009
                    h.box('Hand-fitted ceramic capacitor',(x,-.006,-.071),(.006,.006,.012),umber,.0015)
                    for z in [-.075,-.067]:h.box('Ceramic capacitor terminal',(x,-.0028,z),(.004,.003,.0023),nickel,.0005)
            else:
                for i in range(5):
                    x=-.019+i*.009
                    h.rod('Wire-wound calibration resistor',(x,-.006,.071),(x,-.006,.084),.0016,enamel,12)
                    for z in [.071,.084]:h.cyl('Axial resistor lead',(x,-.0038,z),.0005,.004,nickel,'Y',8)
            h.label((-.066,-.00162,.087),.043,28)
            h.label((.044,-.00163,.093),.044,18 if k%2 else 19)
    ctx.note('H-02 board service work: true recess, card standoffs, non-layered joined copper, populated component variants, extraction pivots.',{'serviceable_cards':0}, {'serviceable_cards':len(boards),'joined_traces':28,'new_vias':56})

    # Detached service tray floor PC: real card sockets, covered back I/O and a punched PSU guard.
    ctx.use('V2  •  42 | service tray internals')
    pc=get('PC  /  open chassis'); back=only(pc,'Patch panel'); psu=only(pc,'Power supply')
    mother=only(pc,'Motherboard'); card_b=only(mother,'Phenolic laminate')
    assert abs(bounds(card_b,pc)[1][2]-.0333)<.0001
    xs=[o.location.x for o in in_group(pc,'Expansion card')]
    assert len(xs)==3
    def card_slot_clear(t,x,z):
        return ring_clear(t,x,z,.175,pc,.056)
    old_count=sum(not card_slot_clear(back,x,.100) for x in xs)
    source_gaps=[]
    ctx.update()
    for j,x in enumerate(xs):
        card=min(in_group(pc,'Expansion card'), key=lambda a:abs(a.location.x-x))
        old=min(in_group(pc,'Bracket'), key=lambda a:abs(a.location.x-x))
        source_gaps.append((bounds(old,pc)[0][1]-bounds(card,pc)[1][1])*1000)
        remove(old)
    remove(*in_group(pc,'Internal loom'))
    with ctx.parent(pc):
        for i,x in enumerate(xs):
            stamp(back,h.box('Temporary I/O rectangle',(x,.216,.102),(.028,.06,.097),shut,.0014))
            # Grounded slot blank inserted into the punched aperture and screwed at the top.
            h.box('Expansion  /  curved stainless I/O bracket',(x,.206,.104),(.025,.006,.118),brushed,.0012)
            h.box('Expansion  /  folded captive ear',(x,.193,.165),(.026,.035,.0045),brushed,.0012)
            h.screw((x,.19,.168),.0028,'Z',steel)
            h.box('Expansion  /  rear external socket',(x,.220,.105),(.018,.034,.033),ivory if i==1 else bakelite,.0018)
            h.box('Board  /  bracket restraint',(x+.004,.180,.113),(.013,.052,.011),dark,.0014)
            h.box('Gold fingers  /  PCB tongue',(x,.027,.0423),(.003,.118,.0073),etch,.00045)
            h.box('ISA  /  keyed bus connector',(x,.027,.0387),(.010,.122,.0105),ivory,.0012)
            for sign in [-1,1]:
                for k in range(17):
                    h.box('ISA  /  contact tooth',(x+sign*.0022,-.025+k*.0063,.044),(.0015,.00125,.0036),brass,.00015)
        h.box('Rear chassis  /  card retention rail',(-.075,.206,.169),(.168,.018,.009),dark,.0014)
        stamp(psu,h.cyl('Temporary PSU case punch',(.125,.120,.176),.042,.070,shut,'Z',56))
        PSUfan=only(pc,'PSU  /  fan')
        remove(only(PSUfan,'Fan recess'))
        h.cyl('PSU  /  black well backplate',(.125,.120,.153),.041,.008,shut,'Z',48)
        for sx in [-1,1]:
            for sy in [-1,1]:h.screw((.125+sx*.040,.120+sy*.040,.191),.0024,'Z',nickel)
        h.box('PSU cable exit  /  pressed grommet',(.066,.103,.112),(.010,.057,.033),gasket,.005)
        h.box('Board power  /  paired keyed socket',(.018,-.100,.037),(.049,.017,.009),ivory,.0012)
        h.box('Board power  /  latched plug',(.018,-.101,.045),(.042,.015,.010),ivory,.0012)
        for i in range(7):
            # Cable ends inserted inside both grommet and latched plug, fan keep-out is unoccupied.
            x=.002+i*.0053; y=.082+i*.0069
            h.sweep('PSU  /  dressed 5 V power wire',[(.069,y,.112),(.053,y,.114),
                    (.038+i*.004,-.006,.126),(.019+i*.004,-.061,.088),(x,-.101,.053),(x,-.101,.047)],
                    .00186,[red,pvc,umber,pvc,grey,pvc,red][i],8,6)
        h.box('Harness  /  nylon restraint',(.049,-.015,.120),(.045,.007,.005),enamel,.0012)
        ctx.update()
        post=sum(card_slot_clear(back,x,.100) for x in xs)
        assert old_count==post==3
    ctx.note('Open PC tray: seated expansion PCBs, punched I/O openings, retaining rail, actual matched PSU cable sockets.',
        {'blocked_slot_axes':old_count,'card_bracket_air_gap_mm':[round(i,4) for i in source_gaps],'connected_psu_ends':0},
        {'open_slot_axes':post,'expansion_cards_supported':3,'connected_psu_ends':14})

    # The narrow host tower has removable stamped vent cartridges rather than black
    # rectangles floating on the face. Leave its controls/badges in their original position.
    ctx.use('V2  •  14 | tower filter cartridges')
    tower=get('Host  /  node C')
    fs=only(tower,'Front molding'); cs=only(tower,'Case'); seam=only(tower,'Front seam')
    vents=in_group(tower,'Intake'); assert len(vents)==2
    vent_proof=0
    with ctx.parent(tower):
        for vg in vents:
            x,_,z=vg.location
            remove(*list(vg.children)); remove(vg)
            for o,sw,sh,cy,dy in [(fs,.057,.093,.008,.064),(seam,.059,.095,.019,.063),(cs,.060,.096,.047,.132)]:
                stamp(o,h.box('Temporary tower intake cartridge punch',(x,cy,z),(sw,dy,sh),shut,.0023))
                assert ring_clear(o,x,z,-.030,tower,.128)
                vent_proof+=1
            h.box('Tower intake  /  ink-black recessed return',(x,.080,z),(.061,.005,.096),shut,.0015)
            # A slim rubber weather lip runs below a stamped, unpainted horizontal louver cassette.
            for sd in [-1,1]:
                h.box('Tower intake  /  gasket side',(x+sd*.029,-.003,z),(.0035,.003,.095),gasket,.0009)
                h.box('Tower intake  /  cartridge jamb',(x+sd*.026,-.005,z),(.0065,.012,.095),dark,.0011)
                for zs in [-1,1]:
                    h.screw((x+sd*.025,-.011,z+zs*.043),.0019,'Y',steel,True)
                h.box('Tower intake  /  folded hem',(x,-.005,z+sd*.047),(.059,.012,.0044),dark,.001)
            for j in range(10):
                zz=z+(j-4.5)*.00845
                h.box('Tower intake  /  stamped louver',(x,-.001,zz),(.051,.012,.0037),ivory,.00078,rot=(.35,0,0))
                h.box('Tower intake  /  mesh backing slat',(x,.006,zz-.002),(.053,.0015,.0018),dark,.00032)
    ctx.note('Narrow west host tower now has two seated louver cartridges with genuinely recessed airflow paths.',{'open_component_rays':0},{'open_component_rays':vent_proof,'seated_cartridges':2})

    # Minor but visible: modest folded witness labels and captive retaining bolts on storage rack fronts.
    ctx.use('V2  •  12 | rack indexing and captive rails')
    rack=get('North  /  storage rack')
    # Folded shelf nose ends now stop inside the vertical extrusion lips; captive rack
    # ears above provide the mechanical bridge without another exposed coplanar face.
    e=in_group(rack,'Folded  /  front edge')
    lips=[o for o in in_group(rack,'Extrusion  /  lip') if o.location.y<0]
    assert len(e)==5 and len(lips)==2
    ends=[]
    ctx.update()
    low=bounds(min(lips,key=lambda q:q.location.x),rack)[1][0]
    high=bounds(max(lips,key=lambda q:q.location.x),rack)[0][0]
    for o in e:
        bb=bounds(o,rack); before=(bb[0][0]-low,high-bb[1][0])
        o.scale.x*=.756/.824
        ctx.update()
        bb=bounds(o,rack); after=(bb[0][0]-low,high-bb[1][0])
        assert before[0]<0 and min(after)>.01
        ends.append({'before_mm':[round(d*1000,3) for d in before],'after_mm':[round(d*1000,3) for d in after]})
    ctx.note('Eliminated five coplanar shelf-face/extrusion-lip overlaps by leaving real reveal at each end.',[i['before_mm'] for i in ends],[i['after_mm'] for i in ends])
    with ctx.parent(rack):
        for j,z in enumerate([.069,.655,1.249,1.642,2.053]):
            for x in [-.404,.404]:
                h.box('Folded shelf  /  captive rack ear',(x,-.022,z),(.026,.007,.034),dark,.0023)
                h.cyl('Rack ear  /  fiber isolation washer',(x,-.0265,z),.0065,.0025,gasket,'Y',16)
                # Captive original fastener remains; the folded ear is stamped around it.
            if j<4:
                h.box('Peened rack identification plate',(.289,-.030,z),(.128,.003,.022),nickel,.0015)
                h.label((.289,-.03164,z),.073,[3,5,18,6][j])
                for x in [.233,.345]:h.cyl('Rack ID  /  rivet',(x,-.032,z),.0015,.002,nickel,'Y',12,.00035)
    ctx.update()
