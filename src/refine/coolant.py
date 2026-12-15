"""Second-pass mechanical assemblies for the late-1990s NAVI room.
Applies only to the packed base scene in the refinement builder.
"""
from math import sin, cos, pi, radians, atan2, sqrt, acos, tan, ceil
from mathutils import Vector, Matrix
from mathutils.kdtree import KDTree
import bpy
from math import exp

V = Vector
UP = V((0,0,1))
Z = V((0,0,0))

ROUTES = (
    ('Exhaust  /  west riser', .066, .032, 'Flex  /  black PVC', .086),
    ('Exhaust  /  processor feed', .052, .023, 'Flex  /  canvas spiral', .086),
    ('Exhaust  /  window return', .064, .031, 'Flex  /  black PVC', .092),
    ('Air  /  compressor', .053, .022, 'Flex  /  foil', .087),
    ('Return  /  main condenser', .047, .026, 'Flex  /  canvas spiral', .087),
    ('Heated line', .028, .018, 'Vulcanized rubber  /  cinnabar', .035),
)

def family(objects, name):
    return [o for o in objects if o.name == name or (o.name.startswith(name+'.') and o.name[len(name)+1:].isdigit())]

def delete(o):
    bpy.data.objects.remove(o, do_unlink=True)

def world_vertices(o):
    return [o.matrix_world @ v.co for v in o.data.vertices]

def rail(o,n):
    v = world_vertices(o)
    assert len(v) % n == 0, (o.name,len(v),n)
    return [sum(v[i:i+n], V())/n for i in range(0,len(v),n)]

def side_basis(n):
    u = n.orthogonal().normalized()
    return u, n.cross(u).normalized()

def normal(o, axis):
    return (o.matrix_world.to_3x3() @ V(axis)).normalized()

def align(n):
    return n.to_track_quat('Z','Y')

def solid_lathe(h,name,origin,n,pts,materials,material_index=None,N=64):
    # Closed annular/solid-of-revolution profile. Shared outer/inner rim;
    # actual volume thickness, not a transparent solid around a liquid solid.
    o = V(origin); nn = V(n).normalized(); u,v = side_basis(nn)
    verts = [tuple(u * (r*cos(i*2*pi/N)) + v * (r*sin(i*2*pi/N)) + nn*d) for r,d in pts for i in range(N)]
    fs=[]; mi=[]
    # Ring q -> q+1 winds outward for ascending outer/Z profile.
    for j in range(len(pts)):
        k=(j+1)%len(pts)
        for i in range(N):
            a=j*N+i; b=j*N+(i+1)%N; c=k*N+(i+1)%N; e=k*N+i
            fs.append((a,b,c,e)); mi.append(material_index[j] if material_index else 0)
    me=h.mesh(name,verts,fs,materials[0],smooth=False)
    for m in materials[1:]:me.materials.append(m)
    for i,p in enumerate(me.polygons):
        p.material_index=mi[i]; j=i//N;k=(j+1)%len(pts)
        p.use_smooth = abs(pts[j][1]-pts[k][1])>1e-5
    return h.put(name,me,o)

def ann(h,name,p,n,inner,outer,z0,z1,m,N=56,b=.0006):
    b=min(b,(outer-inner)*.37,(z1-z0)*.23)
    return solid_lathe(h,name,p,n,[(outer-b,z0),(outer,z0+b),(outer,z1-b),(outer-b,z1),(inner+b,z1),(inner,z1-b),(inner,z0+b),(inner+b,z0)],[m],N=N)

def slotted_bolt(h,p,n,r,m,slot,turn):
    n=V(n).normalized(); p=V(p); d=r*.44
    h.cyl('Fastener  /  low-profile slotted head',p+n*d*.5,r,d,m,n=24,w=r*.09,rot=align(n))
    q=align(n) @ Matrix.Rotation(turn,3,'Z').to_quaternion()
    h.box('Fastener  /  recessed index',p+n*(d+.000081),(r*1.49,r*.22,.00015),slot,.000036,rot=q)

def port(ctx,name,seat,n,r,kind='air',has_bolts=True):
    h=ctx.h; p=V(seat); n=V(n).normalized()
    brushed=ctx.material('Satin aluminum'); nickel=ctx.material('Nickel')
    slate=ctx.material('Gunmetal  /  rack'); brass=ctx.material('Brass ferrules')
    seal=ctx.material('Rubber  /  feet'); void=ctx.material('Recesses')
    u,v=side_basis(n)
    axial=.097 if r>.04 else .067
    body=(brass if kind=='fluid' else nickel)
    # Spigot below the casing is deliberately hidden. Gasket, rounded flange,
    # folded seam, band and worm-drive block never share drawn faces.
    ann(h,name+'  /  gasket',p,n,r*.66,r*1.35,-.0009,.0032,seal,b=.0011)
    ann(h,name+'  /  bulkhead',p,n,r*.69,r*1.47,.0022,.0104,slate if kind=='fluid' else brushed,b=.0012)
    ann(h,name+'  /  formed spigot',p,n,r*.745,r*.888,.0089,axial+.0083,body,b=.0014)
    ann(h,name+'  /  locknut',p,n,r*.869,r*1.08,.0134,.0248,brass if kind=='fluid' else slate,N=8 if kind=='fluid' else 12,b=.0011)
    # Full 8+ mm hidden engagement with the open-ended flexible sleeve.
    collar=r*1.126
    ann(h,name+'  /  swaged ferrule',p,n,r*.967,collar,axial-.0066,axial+.0245,body,b=.0011)
    ann(h,name+'  /  hemmed band',p,n,collar-.0005,collar+.0018,axial+.0121,axial+.0217,brushed,b=.00061)
    h.torus(name+'  /  rolled bead',p+n*(axial+.0251),collar-.0001,.00125,brushed,rot=align(n),n=52,s=8)
    q=align(n)
    if kind!='fluid':
        d=u*cos(.42)+v*sin(.42)
        worm=p+n*(axial+.0172)+d*(collar+.0027)
        h.box(name+'  /  clamp bridge',worm,(.013,.009,.008),nickel,.0011,rot=q)
        sw=q@Matrix.Rotation(pi/2,3,'X').to_quaternion()
        h.cyl(name+'  /  worm',worm+u*.0061,.0035,.0064,brushed,n=20,w=.0007,rot=sw)
    if has_bolts:
        for k in range(4):
            a=pi/2*k+pi/4
            slotted_bolt(h,p+n*.0104+(u*cos(a)+v*sin(a))*r*1.26,n,r*.076,nickel,void,k*.69+.23)
    return p+n*axial, n, axial

def filleted(parts,r,label):
    P=[V(p) for p in parts]; result=[P[0]]; radii=[]
    for i in range(1,len(P)-1):
        prev,p,nxt=P[i-1:i+2]
        d0=(prev-p).length;d1=(nxt-p).length
        u=(prev-p)/d0;v=(nxt-p)/d1
        angle=acos(max(-1.,min(1.,u.dot(v))))
        if angle>3.138:
            result.append(p); continue
        radius=r*2.6
        # Greedy nonoverlap of the adjacent fillets' tangent runs. A near
        # cubic join can deform the inside corrugations; circular arcs bound
        # maximum curvature everywhere, including the rigid end spigots.
        k=tan(angle*.5)
        d=min(radius/max(k,1e-7),.485*d0,.485*d1)
        radius=d*k
        a=p+u*d;b=p+v*d
        center=p+(u+v).normalized()*(radius/max(sin(angle*.5),1e-7))
        e=(a-center).normalized(); end=(b-center).normalized()
        q=(end-e*e.dot(end)).normalized()
        turn=pi-angle
        num=max(4,int(ceil(turn*radius/.004)))
        result.extend(center+(e*cos(turn*j/num)+q*sin(turn*j/num))*radius for j in range(num+1))
        radii.append((radius,i))
    result.append(P[-1])
    print('FILLET',label,sorted((round(k,4),i) for k,i in radii)[:5],flush=True)
    return result,radii

def outer_gap(a,ra,b,rb):
    t=KDTree(len(b))
    for i,p in enumerate(b):t.insert(p,i)
    t.balance()
    return min(t.find(p)[2] for p in a)-ra-rb

def target_loc(o,local):
    return o.matrix_world @ V(local)

def square_panel_mount(ctx, name, loc, n, size, material):
    h = ctx.h; p=V(loc); n=V(n)
    q=align(n)
    # Existing cabinet deck remains editable and closed. A separate breathing
    # module has a perforation: annular transitions capture its open duct bore.
    return h.box(name,p-n*.002,(size,size,.0052),material,.002,rot=q)

def apply(ctx):
    h=ctx.h
    mats={k:ctx.material(v) for k,v in {
        'brushed':'Satin aluminum','nickel':'Nickel','steel':'Steel  /  polished edge','brass':'Brass ferrules',
        'oxide':'Copper  /  heat bloom','slate':'Gunmetal  /  rack','rubber':'Rubber  /  feet','black':'Bakelite',
        'glass':'Borosilicate','coolant':'Coolant  /  translucent','paper':'Paper  /  aged linen',
        'oxred':'Paint  /  vermilion','void':'Recesses','shell':'Epoxy  /  petrol blue',
        'wire':'Cable  /  charcoal','tape':'Packing tape',
    }.items()}
    bpy.context.view_layer.update()
    C20=next(c for c in bpy.data.collections if c.name.startswith('20  •'))
    C21=next(c for c in bpy.data.collections if c.name.startswith('21  •'))
    C22=next(c for c in bpy.data.collections if c.name.startswith('22  •'))
    C43=next(c for c in bpy.data.collections if c.name.startswith('43  •'))
    original={n:rail(ctx.obj(n),16) for n,*_ in ROUTES}
    # This check covers exact originals, failing rather than silently patching
    # the wrong Blender asset after regeneration/moving underlying objects.
    assert len(C20.objects)>150 and len(family(list(C21.objects),'Crimp ring'))==30
    ctx.use('20R  •  Chiller refinement | pressure vessel & controls')
    tank=ctx.obj('CH-04  /  water return')
    inner=.07765; glassR=.081; gap=.00027
    for o in list(C20.objects):
        if o.parent==tank and o.name.startswith(('Expansion bottle','Sight  /  reservoir','Steel band','End cap','Seal','Ferrule','Sight division','Compression nut','Rubber seal')):
            # Front regulator circuit has physically distinct ferrules.
            if o.name.startswith(('Ferrule','Compression nut','Rubber seal')) and o.location.z<.95:continue
            delete(o)
    # Two independently filled pressure sight bottles, supported on the
    # perforated shelf by steel saddles instead of coincident part boundaries.
    with ctx.parent(tank):
        for i,x in enumerate([-.099,.099]):
            label='CH-04 %s' % ('RETURN','SUPPLY')[i]
            p=V((x,0,0)); zu=(.827,.861)[i]
            ann(h,label+'  /  borosilicate cylinder',p,UP,inner,glassR,.6045,.9157,mats['glass'],N=96,b=.00049)
            fluid=mats['coolant'].copy(); fluid.name=label+'  /  glycol'
            pn=fluid.node_tree.nodes.get('Principled BSDF')
            for k,val in [('Base Color',(.137,.288,.255,1)),('Transmission Weight',.91),('IOR',1.367),('Roughness',.105),('Coat Weight',.05)]:
                pn.inputs[k].default_value=val
            fluid.diffuse_color=(.137,.288,.255,1)
            rf=inner-gap; assert glassR>inner>rf
            # Thin concave meniscus, real head space. Axis face closes without
            # degenerate zero-radius lathe rings.
            top=[(rf,zu),(rf-.00082,zu-.00155),(rf-.00288,zu-.00268),(rf-.0084,zu-.00306)]
            solid_lathe(h,label+'  /  coolant volume',p,UP,[(rf-.001,.6057),(rf,.6067)]+top+[(.00048,zu-.00306),(.00048,.6057)],[fluid],N=96)
            h.cyl(label+'  /  meniscus center plug',p+UP*(zu-.00403),.00091,.00186,fluid,n=16)
            for d in (1,-1):
                z=.914 if d>0 else .605
                h.cyl(label+'  /  spun cap',p+UP*(z+d*.0043),.088,.0234,mats['slate'],n=72,w=.0032)
                ann(h,label+'  /  Viton seat',p,UP,.079,.0846,z-.005 if d>0 else z+.004,z+.007 if d>0 else z+.012,mats['rubber'],b=.00052)
                ann(h,label+'  /  rolled lip',p,UP,.083,.089,z+d*.004-.003,z+d*.004+.003,mats['brushed'],b=.00072)
                pos=p+UP*(z+d*.0278)
                h.cyl(label+'  /  threaded gland',pos,.0269,.033,mats['brass'],n=8,w=.00165)
                h.cyl(label+'  /  gland stub',p+UP*(z+d*.0387),.0185,.051,mats['oxide'],n=48,w=.002)
            # Saddle extends to rear mounting bar and locks to the support.
            for z in (.665,.867):
                ann(h,label+'  /  lower wrap strap',p,UP,.08081,.084,z-.0074,z+.0074,mats['brushed'],b=.00051)
                h.box(label+'  /  strap bridge',(x,.098,z),(.053,.036,.025),mats['slate'],.002)
                for sx in (-1,1):
                    slotted_bolt(h,(x+sx*.019,.08,z),(0,-1,0),.0034,mats['steel'],mats['void'],.238*float(sx))
            for j in range(11):
                z=.643+j*.0203
                face=-sqrt(glassR**2-.009**2)-.00062
                h.box(label+'  /  ceramic graduation', (x-.013 if i else x+.013,face,z),(.020 if j%5==0 else .010,.00053,.0016),mats['paper'],.00011)
            # Bleed/return flange at top is continuous through the shelf.
            h.cyl(label+'  /  deck pass-through',(x,0,.970),.030,.028,mats['slate'],n=42,w=.002)
            ann(h,label+'  /  deck gasket',(x,0,0),UP,.025,.033,.9807,.9882,mats['rubber'])
        for z in (.665,.867):
            h.box('CH-04  /  angle section behind straps',(0,.158,z),(.419,.028,.044),mats['slate'],.0026)
            for x in (-.196,.196):
                h.box('CH-04  /  strap back bracket',(x,.194,z),(.024,.062,.036),mats['slate'],.002)
                slotted_bolt(h,(x,.142,z),(0,-1,0),.0049,mats['nickel'],mats['void'],z*.54)
    # A real optical face for each gauge, clear of original raised indices
    # and shadow rim. Mount case on column instead of a tiny floating rod.
    gauge_housings=family(list(C20.objects),'Manometer')
    cover=mats['glass'].copy();cover.name='Instrument  /  hardened gauge window'
    cp=cover.node_tree.nodes.get('Principled BSDF')
    cp.inputs['Base Color'].default_value=(.914,.943,.961,1)
    cp.inputs['Transmission Weight'].default_value=.972
    cp.inputs['Roughness'].default_value=.045
    for ob in gauge_housings:
        with ctx.parent(ob):
            h.cyl('Manometer  /  glass window',(0,-.0211,0),.0621,.00108,cover,axis='Y',n=72,w=.00028)
            h.torus('Manometer  /  retaining bezel',(0,-.0205,0),.0616,.0021,mats['steel'],axis='Y',n=72,s=9)
            h.cyl('Manometer  /  threaded takeoff',(0,.0185,0),.0151,.029,mats['brass'],axis='Y',n=8,w=.0011)
    assert len(gauge_housings)==2
    with ctx.parent(tank):
        # Move the original open tube ends off the glass to the machined
        # metal end caps. Front instrument tees feed from the bottom cap,
        # so no pipe crosses the tensile glass wall or its free meniscus.
        for stem in ('Brazed riser','Regulator line','Cutoff riser'):
            for o in family(list(tank.children),stem):delete(o)
        for i,x in enumerate([-.099,.099]):
            sign=-1 if i==0 else 1
            rear=[
                (x,.187,.397),(x,.206,.468),(x,.216,.550),(x,.216,.792),
                (x,.204,.867),(x,.174,.909),(x,.134,.918),(x,.091,.918),
            ]
            h.sweep('CH-04  /  brazed copper to upper gland',rear,.0136,mats['oxide'],28,10)
            h.rod('CH-04  /  upper soldered elbow',(x,.0816,.918),(x,.1142,.918),.0194,mats['brass'],8,.0011)
            gx=(i-.5)*.214
            for points,nm,rad in [
                ([(gx,-.208,.792),(gx,-.164,.792),(gx,-.147,.783),(gx,-.147,.716),(gx,-.147,.636)],'standpipe to gauge',.0138),
                ([(gx,-.147,.636),(gx,-.147,.617),(gx,-.141,.601),(x,-.102,.600),(x,-.083,.600)],'curved sweep to lower gland',.0143)
            ]:
                h.sweep('CH-04  /  '+nm,points,rad,mats['oxide'],24,9)
            h.rod('CH-04  /  lower cap braze',(x,-.1008,.600),(x,-.0808,.600),.019,mats['brass'],8,.001)
            h.rod('CH-04  /  gauge union',(gx,-.185,.792),(gx,-.204,.792),.018,mats['brass'],8,.001)
        for o in list(C20.objects):
            if (o.parent==tank and o.location.y>.16 and .64<o.location.z<.74
               and o.name.startswith(('Ferrule','Compression nut','Rubber seal'))):
                o.location.x=.099 if o.location.x>0 else -.099
                o.location.y=.216
        # Attached service plaques on the front flange and valve standpipes.
        h.box('CH-04  /  serial plate',(.043,-.25964,.969),(.143,.0016,.0202),mats['brushed'],.00045)
        h.label((.043,-.26052,.969),.0705,1)
        h.box('CH-04  /  inspection date foil',(-.137,-.2597,.967),(.047,.0021,.0128),mats['tape'],.0004,rot=(0,.074,0))
        h.label((-.136,-.26086,.9673),.038,17,rot=(pi/2,.074,0))
        for ix,x in enumerate([-.099,.099]):
            h.box('CH-04  /  valve direction plate',(x,-.1638,.710),(.038,.0025,.0132),mats['slate'],.00044)
            h.label((x,-.1652,.710),.036,21+ix)
    ctx.note('CH-04 sight glass wall / free liquid head space', 'Two intersecting full solids; liquid height 368 mm', '3.35 mm true annular glass wall; 0.27 mm air gap to glycol; distinct liquid surfaces at 827/861 mm; positive captured rim and 54–89 mm headspace')
    # A single tagged enclosure carries each swaged connector and duct so a
    # user can move/inspect either endpoint, fastener, or hose in isolation.
    ctx.use('21R  •  Conduit refinement | capture rings, unions & supports')
    for ob in list(C21.objects):
        if ob.name.startswith(('Crimp ring','West feed adapter','Intake plate','Threaded drop','Sling')) or (ob.name.startswith('Plate') and ob.location.z>2.42):
            delete(ob)
    for ob in family(list(C22.objects),'Crimp ring'):delete(ob)
    rack = ctx.obj('North  /  storage rack')
    west = ctx.obj('Array  /  additional disk.003')
    bridge = ctx.obj('Bridge  /  storage 4')
    scsi = ctx.obj('External SCSI  /  05')
    cold=ctx.obj('H-02  /  monitor base')
    near=ctx.obj('West  /  free-standing units')
    base_ports=[target_loc(rack,(-.308+.19*i,.116,2.0722)) for i in range(4)]
    for inv in ('Water  /  union','Union gasket'):
        for o in family(list(rack.children),inv):delete(o)
    # Termination seats derive from related cabinets' local decks, not from
    # hand-matched points in midair. Tilt plane covariant with cabinet turn.
    end_ports=[
        (target_loc(west,(+.158,.307,.1002)),UP,'WB/1  •  exhaust plenum'),
        (target_loc(bridge,(+.073,.156,.0862)),UP,'BR/4  •  insulated branch'),
        (target_loc(scsi,(+.166,.361,.1132)),UP,'WIN/5  •  rear cooling takeoff'),
        (target_loc(cold,(+.085,.576,.8562)),UP,'H-02  •  compressor takeoff'),
        (target_loc(tank,(-.099,0,.9834)),UP,'CH/04  •  cold deck bulkhead'),
        (target_loc(near,(-.409-.3847,.225,.227)),normal(near,(-1,0,0)),'WEST  •  hot side inlet'),
    ]
    # Make window manifold a proper load-spreading bent angle. The flange
    # is close to the flange edge on this model; the backing plate and rear
    # leg carry it to the drive's upper shield where a shim would not.
    with ctx.parent(scsi):
        h.box('WIN/5  /  takeoff platform',(.141,.327,.1113),(.248,.181,.0076),mats['slate'],.0026)
        h.box('WIN/5  /  turned deck return',(.134,.402,.085),(.228,.012,.046),mats['slate'],.002)
        h.box('WIN/5  /  seat shim',(.164,.361,.1169),(.204,.136,.0032),mats['rubber'],.00064)
        for x in (.035,.175):
            for z in (.073,.095):
                slotted_bolt(h,(x,.4081,z),(0,1,0),.0042,mats['brushed'],mats['void'],x*25.+z*32.)
        h.label((.141,.409,.082),.082,18,ax='-Y')
    end_ports[2]=(target_loc(scsi,(+.166,.361,.11865)),UP,end_ports[2][2])
    source_ports=[(p,UP,'NORTH rack %02d  •  roof takeoff'%(i+1)) for i,p in enumerate(base_ports)]+[
        (target_loc(west,(-.116,.273,.1002)),UP,'WB/0  •  insulated return'),
        (target_loc(tank,(+.099,0,.9834)),UP,'CH/04  •  hot deck bulkhead'),
    ]
    # Maintain the expressive asymmetrical late-09 silhouette, but make the
    # hot service line drop along the chassis service side, not across a fan.
    knobs=[
        [(-1.843,1.704,2.328),(-1.812,1.558,2.400),(-1.800,1.280,2.409),(-1.746,.876,2.282),(-1.659,.593,2.090),(-1.663,.456,2.049)],
        [(-1.631,1.657,2.387),(-1.532,1.496,2.370),(-1.229,1.371,2.251),(-.879,1.332,1.941),(-.611,1.414,1.867),(-.387,1.571,2.046),(-.200,1.761,2.154),(-.031,1.931,2.159)],
        [(-1.301,1.918,2.418),(-.851,1.892,2.425),(-.399,1.779,2.366),(.214,1.676,2.314),(.621,1.695,2.248),(.899,1.908,2.254),(1.244,2.085,2.279),(1.535,2.064,2.191),(1.667,1.976,1.961),(1.696,1.956,1.553),(1.722,1.917,1.148),(1.751,1.881,.903)],
        [(-1.095,1.600,2.353),(-1.007,1.565,2.189),(-.956,1.551,1.939),(-.946,1.417,1.598),(-.895,1.344,1.366),(-.837,1.305,1.167)],
        [(-1.678,.066,2.244),(-1.815,-.053,2.310),(-1.856,-.391,2.277),(-1.843,-.879,2.233),(-1.818,-1.186,2.261),(-1.812,-1.319,2.204),(-1.814,-1.440,1.714),(-1.809,-1.471,1.324)],
        [(-1.511,-1.332,1.168),(-1.470,-1.229,1.031),(-1.485,-1.127,.762),(-1.520,-1.061,.482),(-1.556,-1.101,.309),(-1.568,-1.080,.228)],
    ]
    radius_maps={}; final_lines={}
    old_clear=[]; new_clear=[]
    strain=[]
    all_gaps=[]
    min_radii=[]
    for k,(name,r,pitch,mat,amp) in enumerate(ROUTES):
        A,na=source_ports[k][:2]; B,nb=end_ports[k][:2]
        old=ctx.obj(name)
        # Capture cap original position before deleting only this named mesh.
        before=(float((original[name][0]-A).length),float((original[name][-1]-B).length))
        delete(old)
        with h.group('D/%02d  •  %s'%(k+1,name)):
            # Switch mechanical scale on water loop and mount local hot inlet.
            ca,na,oa=port(ctx,source_ports[k][2],A,na,r,'fluid' if k>=4 else 'air',has_bolts=(k<4))
            cb,nb,ob=port(ctx,end_ports[k][2],B,nb,r,'fluid' if k>=4 else 'air',has_bolts=(k!=4))
            kick=.119 if k==3 else (.097 if k<5 else .076)
            pa=ca+na*kick;pb=cb+nb*kick
            pts,fillets=filleted([ca,pa]+knobs[k]+[pb,cb],r,name)
            min_r=min(q for q,i in fillets)
            assert min_r>r*(1+amp)*1.14,(name,min_r,r*(1+amp))
            min_radii.append((name,round(min_r*1000,2),round(r*(1+amp)*1000,2)))
            # Remove accidentally coincident bend keys that form pinched rings.
            pts=[q for i,q in enumerate(pts) if not i or (q-pts[i-1]).length>1e-5]
            # Ensure clear geometric end bores. A short smooth rubber cuff is
            # buried under the ferrule; the corrugations have no capped faces.
            o=h.sweep(name,pts,r,ctx.material(mat),32,0,pitch,amp,cap=False)
            o['Diameter (mm)']=round(r*2000,2);o['Anchors']=source_ports[k][2]+' → '+end_ports[k][2]
            o['Joint overlap (mm)']=8.3; o['Standard']='Raised spiral hose with captured splice | painted steel pan, gasketed collar and sleeve'
        # Measure actual swept mesh rings in world space, and linkage to CAD
        # plane. Floating-point tolerance corresponds to sub-micrometer gaps.
        bpy.context.view_layer.update()
        live=rail(o,32); final_lines[name]=live; radius_maps[name]=r*(1+amp)
        err=max((live[0]-ca).length,(live[-1]-cb).length)
        taua=(live[1]-live[0]).normalized().dot(na)
        taub=(live[-2]-live[-1]).normalized().dot(nb)
        assert err<2e-6 and min(taua,taub)>.9988 and min(oa,ob)>.05,(name,err,taua,taub)
        strain.append({'name':name,'center_deviation_mm': round(err*1000,6),'gland_engagement_mm':8.3,
                       'axis_alignment_degrees': round(57.2958*max(0.,1-min(taua,taub))**.5*2**.5,4)})
        old_clear.append(before)
        new_clear.append((round((live[0]-A).dot(na),4),round((live[-1]-B).dot(nb),4)))
    # Four original drops were drawn axis-aligned and ended *inside* the
    # middle of each hose. Replace with tangent-conforming two-piece saddles.
    seats=[
        (0,(-1.784,1.068,2.35)), (1,(-1.424,1.445,2.34)),
        (2,(-.736,1.88,2.411)),(2,(.598,1.696,2.251)),(2,(1.434,2.078,2.229)),
        (4,(-1.849,-.482,2.282)),(4,(-1.838,-.908,2.219)),
    ]
    saddle_results=[]
    for i,(k,target) in enumerate(seats):
        name,r,_,_,a=ROUTES[k]; pts=final_lines[name]; ref=V(target)
        ix=min(range(3,len(pts)-3),key=lambda j:(pts[j]-ref).length)
        p=pts[ix];t=(pts[ix+2]-pts[ix-2]).normalized(); rad=r*(1+a)
        zup=(UP-UP.dot(t)*t).normalized()
        u=t.cross(zup).normalized()
        top=p+zup*(rad+.0062)
        screw_base=V((top.x,top.y,2.54))
        assert 2.54-top.z>.015 and p.z>2.0,(i,p,top)
        with h.group('Suspension %02d  •  %s' % (i+1,name)):
            for d in (-1,1):
                a0 = (0.033 if d>0 else pi+.033)
                a1 = (pi-.033 if d>0 else 2*pi-.033)
                ann_pts = [p+(u*cos(a0+(a1-a0)*k/28)+zup*sin(a0+(a1-a0)*k/28))*(rad+.0012) for k in range(29)]
                # The 3 mm lining sits on corrugation crowns, with a 22 mm
                # wide sheet clamp and finished rolled edges.
                for mat0,width,thick in ((mats['rubber'],.017,.0019),(mats['slate'],.023,.0042)):
                    vv=[];ff=[]
                    for q in ann_pts:
                        R=(q-p).normalized()
                        vv += [tuple(q-R*.0005-t*width/2),tuple(q+R*thick-t*width/2),
                               tuple(q+R*thick+t*width/2),tuple(q-R*.0005+t*width/2)]
                    for j in range(len(ann_pts)-1):
                        for w in range(4):ff.append((4*j+w,4*j+(w+1)%4,4*j+4+(w+1)%4,4*j+4+w))
                    ff+= [(3,2,1,0),(len(vv)-4,len(vv)-3,len(vv)-2,len(vv)-1)]
                    h.put('Saddle / formed '+('liner' if mat0==mats['rubber'] else 'steel'),h.mesh('Split saddle',vv,ff,mat0,smooth=True),Z)
            h.rod('Clevis pin',top-u*.017,top+u*.017,.0071,mats['nickel'],24,.001)
            h.rod('Isolating threaded drop',top,screw_base,.0064,mats['brushed'],32,.0009)
            for j in range(6):
                h.torus('Visible thread crest',top+UP*(.011+j*.0021),.00634,.00071,mats['nickel'],n=24,s=6)
            h.cyl('Ceiling saddle plate',screw_base-UP*.0057,.046,.0104,mats['slate'],n=44,w=.0016)
            h.cyl('Drop nut',screw_base-UP*.0121,.013,.0136,mats['nickel'],n=8,w=.0011)
            for s in (-1,1):
                slotted_bolt(h,screw_base+V((s*.028,0,-.0109)),(0,0,-1),.0042,mats['brushed'],mats['void'],i*.47+s*.36)
                pr=p+u*s*(rad+.0092)
                h.box('Split-saddle ear',pr,(.023,.024,.006),mats['slate'],.0012,rot=align(zup))
                slotted_bolt(h,pr+zup*.003,zup,.0040,mats['brushed'],mats['void'],i*.67)
        saddle_results.append((name,tuple(round(v,4) for v in p),round((screw_base-top).length*1000,2)))
    # Clear the actual old overhead looms around the new duct runs. Each
    # individual flex retains its cross section, varied slack and material.
    # Transform from world space because these source sweeps have their
    # own unshared local origins; explicitly copy if that ever changes.
    def gaussian(t,mu,sigma):
        return exp(-.5*((t-mu)/sigma)**2)
    def handle_signal(o,lo,dy=0):
        if o.data.users>1:o.data=o.data.copy()
        W=o.matrix_world.copy(); I=W.inverted()
        for v in o.data.vertices:
            q=W@v.co; q+=lo(q); v.co=I@q
        o.data.update()
    def walltray(q):
        g=gaussian(q.y,.80,.19)*gaussian(q.z,2.17,.25)
        return V((-.069*g,0,-.138*g))
    def backplane(q):
        g=gaussian(q.y,.75,.22)*gaussian(q.z,2.15,.28)
        j=gaussian(q.y,1.37,.14)*gaussian(q.z,2.01,.25)
        return V((.167*g,0,.019*g-.150*j))
    def loop(q):
        g=gaussian(q.x,-1.098,.239)*gaussian(q.y,1.685,.33)*gaussian(q.z,2.059,.33)
        return V((0,.193*g,-.017*g))
    for name,move in [('Loom  /  wall tray',walltray),('Loom  /  overhead backplane',backplane),('Slack  /  service loop',loop)]:
        for o in family(list(C22.objects),name):handle_signal(o,move)
    handle_signal(ctx.obj('Slack  /  service loop'),
        lambda q:V((0,.047*gaussian(q.x,-1.284,.082)*gaussian(q.y,1.818,.115)*gaussian(q.z,2.16,.141),0)))
    cant=ctx.obj('Cantilever.003')
    assert abs(cant.location.y-.815)<.001
    cant.scale.x*=.237/.303
    cant.location.x-=.033
    handle_signal(ctx.obj('Angle brace.003'),lambda q:V((-.046*max(0,min(1,(q.x+2.025)/.255)),0,0)))
    for stem in ['Cable tie','Tie head']:
        for i,o in enumerate(sorted(family(list(C22.objects),stem),key=lambda x:(x.name.split('.')+['000'])[1])):
            p=o.matrix_world.translation
            if i<6:o.location+=walltray(p)
            elif i<11:o.location+=backplane(p)
    handle_signal(ctx.obj('Side bank  /  feed.004'),
        lambda q:V((-.105*gaussian(q.y,.115,.122)*gaussian(q.z,1.935,.186),0,-.080*gaussian(q.y,.115,.122))))
    # Move just the bend of the inner copper return. Hand-tooled unions at
    # front/sill ends stay fixed; near the large west flare it tracks along rail.
    handle_signal(ctx.obj('Wall  /  pipe.001'),
        lambda q:V((-.037*gaussian(q.y,1.739,.097)*gaussian(q.z,2.222,.25),0,0)))
    bpy.context.view_layer.update()
    for a in range(len(ROUTES)):
        name,rr0,_,_,aa=ROUTES[a]
        for b in range(a):
            nb,rb,_,_,ab=ROUTES[b]
            before=outer_gap(original[name],rr0*(1+aa),original[nb],rb*(1+ab)); after=outer_gap(final_lines[name],radius_maps[name],final_lines[nb],radius_maps[nb])
            all_gaps.append(after)
            if min(before,after)<.052:
                ctx.note('Duct envelope pair: '+name+' & '+nb, round(1000*before,2),round(1000*after,2),'mm nominal surface clearance (negative = overlap)')
    assert min(all_gaps)>.008, ('Duct radius envelopes too close',min(all_gaps))
    ctx.note('All six main duct envelopes and inside bend radii',
        'Original interpolating splines included tighter local turns and loose seats',
        {'minimum nominal pairwise surface clearance (mm)':round(min(all_gaps)*1000,2),'verified inner clearance of circular fillets (name; bend radius, max outer radius; mm)':min_radii})
    ctx.note('Hose terminations, measured from actual mesh end rings',{'base distance from case seats (m)':old_clear},{'normal offsets from seat (m)':new_clear,'actual engagement':strain})
    ctx.note('Ceiling/hose support','4 centered drops with fixed X-facing rim, one-end cuts through the duct wall',{'7 closed assemblies with path-normal saddles':saddle_results})
    # Blank the obsolete front return, leave the three floor return sockets.
    ctx.use('43R  •  Mechanical service closers')
    boot_candidates=['Pipe  /  reinforced boot','Ferrule','Compression nut','Rubber seal','M • pan-head','Slot','Cross']
    for o in list(C43.objects):
        if any(o.name.startswith(n) for n in boot_candidates) and abs(o.location.y+.535)<.04 and abs(o.location.z-.134)<.044 and abs(o.location.x+1.316)<.059:
            delete(o)
    blank=h.box('WEST  /  blank for former axial outlet',(-1.3447,-.535,.134),(.0162,.087,.075),mats['shell'],.0028)
    for dy in (-.031,.031):
        for dz in (-.026,.026):
            slotted_bolt(h,(-1.3363,-.535+dy,.134+dz),(1,0,0),.0040,mats['nickel'],mats['void'],dy*23+dz*8)
    # Shim the cable clamp away from the coplanar lip face of the bridge
    # uprights, with a positive offset attachment. Original screw heads stay.
    clamps=family(list(C43.objects),'Bridge ledge clamp')
    assert len(clamps)==6
    for o in clamps:
        old=o.location.copy()
        o.location.x+=.0017 if old.x>0 else -.00155
        h.box('Bridge  /  clamp isolating shim',old+V((.0,.0043,0)),(.0351,.0172,.0184),mats['rubber'],.0011)
    ctx.note('Bridge ledge clamp vs bridge upright','3 detected coplanar face pairs at x=1.1215 m','1.7 mm positive x offset on right clamps; each original elongated bridge screw still seats on clamp face; elastomer underlay')
    ctx.note('08 Service-side diagonal hot return','Swept across open chassis, detached lid and fan view','Vertical service-side descent; case-side bulkhead seals into short straight sleeve; old front port capped')
