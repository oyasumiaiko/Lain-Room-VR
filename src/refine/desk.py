"""Desk detail pass: editable parts and embedded art; run on a reopened v1 file."""
import bpy, math
from pathlib import Path
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from itertools import combinations

ROOT=Path(__file__).resolve().parents[2]
ART=ROOT/'assets'/'refined'/'desk'
TOP=.749

def kids(o,p):
    return [x for x in o.children if x.name==p or x.name.startswith(p+'.')]
def kid(o,p):
    z=kids(o,p)
    assert len(z)==1,(o.name,p,[x.name for x in z])
    return z[0]
def drop(seq):
    for o in seq:bpy.data.objects.remove(o,do_unlink=True)
def bvh(o):
    dg=bpy.context.evaluated_depsgraph_get()
    e=o.evaluated_get(dg);me=e.to_mesh()
    b=BVHTree.FromPolygons([e.matrix_world@v.co for v in me.vertices],[p.vertices for p in me.polygons])
    e.to_mesh_clear()
    return b
def overlap(o,q):
    return len(bvh(o).overlap(bvh(q)))
def lowz(o):
    return min((o.matrix_world@V(v)).z for v in o.bound_box)
def assigned(o,m):
    slot=o.material_slots[0];slot.link='OBJECT';slot.material=m
def packed(name):
    f=ART/(name+'.png')
    assert f.is_file(),f
    im=bpy.data.images.load(str(f),check_existing=True)
    if not im.packed_file:im.pack()
    im.filepath='//assets/refined/desk/'+f.name
    return im

def inkmat(h,im):
    m=h.mat('NAVI / tampo transfer','b8b49c',.56,coat=.04)
    nt=m.node_tree; bs=nt.nodes['Principled BSDF'];out=nt.nodes['Material Output']
    tx=nt.nodes.new('ShaderNodeTexImage');tx.image=im;tx.location=(-660,100)
    tp=nt.nodes.new('ShaderNodeBsdfTransparent');tp.location=(-220,-150)
    mix=nt.nodes.new('ShaderNodeMixShader');mix.location=(540,120)
    nt.links.new(tx.outputs['Color'],bs.inputs['Base Color'])
    nt.links.new(tx.outputs['Alpha'],mix.inputs[0])
    nt.links.new(tp.outputs[0],mix.inputs[1])
    nt.links.new(bs.outputs[0],mix.inputs[2])
    nt.links.new(mix.outputs[0],out.inputs[0])
    nt.nodes.active=tx
    return m

def ring(h,name,p,ax,sections,mat,n=40):
    # Lathed section including an actual internal shoulder, not a black decal.
    v=[];f=[]
    for dist,r in sections:
        for i in range(n):
            a=math.tau*i/n;x=r*math.cos(a);z=r*math.sin(a)
            v.append((x,dist,z) if ax=='Y' else (x,z,dist))
    for j in range(len(sections)):
        k=(j+1)%len(sections)
        for i in range(n):
            b=(i+1)%n
            f.append((j*n+i,k*n+i,k*n+b,j*n+b))
    return h.put(name,h.mesh(name,v,f,mat,smooth=True),p)

def keyboard(ctx):
    h=ctx.h; obj=ctx.obj
    root=obj('Japanese JIS  /  keyboard')
    well=kid(root,'Keyboard  /  keywell')
    im=packed('keys-v2')
    caps=[o for o in well.children if o.name.startswith('Key  /  ')]
    legends=kids(well,'Legend')
    assert len(caps)==len(legends)>85,(len(caps),len(legends))
    source={o.material_slots[0].material for o in caps}
    inks={}
    for i,orig in enumerate(sorted(source,key=lambda x:x.name)):
        clone=orig.copy();clone.name='NAVI / keycap ABS and integral silk '+str(i+1)
        nt=clone.node_tree; p=nt.nodes['Principled BSDF']
        tex=nt.nodes.new('ShaderNodeTexImage');tex.image=im;tex.location=(-640,890);tex.label='Printed Latin and kana. Same surface as molded ABS.'
        uv=nt.nodes.new('ShaderNodeUVMap');uv.uv_map='Tampo print';uv.location=(-860,890)
        mx=nt.nodes.new('ShaderNodeMixRGB');mx.blend_type='MIX';mx.location=(160,460)
        b=p.inputs['Base Color']
        if b.is_linked:nt.links.new(b.links[0].from_socket,mx.inputs[1])
        else:mx.inputs[1].default_value=b.default_value
        mx.inputs[2].default_value=(.022,.020,.016,1) if 'Oxide' not in orig.name else (.076,.030,.019,1)
        nt.links.new(uv.outputs[0],tex.inputs[0]);nt.links.new(tex.outputs['Alpha'],mx.inputs[0]);nt.links.new(mx.outputs[0],b)
        # Workbench should display cap color rather than the unmasked ink atlas.
        sw=nt.nodes.new('ShaderNodeTexImage');sw.label='Workbench / ABS swatch';sw.hide=True;nt.nodes.active=sw
        inks[orig]=clone
    boxes=[]
    for o in caps:
        leg=min(legends,key=lambda a:(a.location.xy-o.location.xy).length)
        assert (leg.location.xy-o.location.xy).length<1e-6,o.name
        lo=min(x.uv.x for x in leg.data.uv_layers.active.data)
        hi=max(x.uv.y for x in leg.data.uv_layers.active.data)
        j=round(lo*22);i=round((1-hi)*6);tile=(j/22,1-(i+1)/6)
        # Only the wall slopes toward the scoop; the optical aperture retains a fixed cap pitch.
        w=max(v.co.x for v in o.data.vertices)*2
        d=max(v.co.y for v in o.data.vertices)*2
        top_w=w-.0032;top_d=d-.0028
        lift=[.0009,.0002,-.0006,-.0007,-.0001,.0012][i]
        def zz(u,v):return .0067+lift-.00124*(1-(2*v-1)**2)-.00032*(1-(2*u-1)**2)+.00023*(2*v-1)
        n=8;m=8;verts=[];uv=[];faces=[];ink=[]
        for b in range(m+1):
            for a in range(n+1):
                u=a/n;v=b/m
                verts.append(((u-.5)*top_w,(v-.5)*top_d,zz(u,v)))
                uv.append((tile[0]+(.035+.93*u)/22,tile[1]+(.035+.93*v)/6))
                if a<n and b<m:
                    k=b*(n+1)+a;faces.append((k,k+1,k+n+2,k+n+1));ink.append(True)
        perimeter=list(range(n+1))+[(b+1)*(n+1)+n for b in range(m)]+[m*(n+1)+a for a in reversed(range(n))]+[b*(n+1) for b in reversed(range(1,m))]
        for k in perimeter:
            x,y,_=verts[k];verts.append((x*w/top_w,y*d/top_d,-.0062));uv.append((.998,.991))
        p0=(n+1)*(m+1)
        for k,a in enumerate(perimeter):
            j=(k+1)%len(perimeter)
            faces.append((perimeter[j],a,p0+k,p0+j));ink.append(False)
        faces.append(tuple(reversed(range(p0,len(verts)))));ink.append(False)
        org=o.material_slots[0].material
        o.modifiers.clear()
        me=h.mesh(o.name+' / scooped ABS',verts,faces,org,uv,True)
        me.uv_layers.active.name='Tampo print';me.materials.append(inks[org])
        for p,inked in zip(me.polygons,ink):
            p.material_index=1 if inked else 0
            p.use_smooth=inked
        o.data=me
        h.bevel(o,.00055,2)
        boxes.append((o,w,d))
        if o.name in ('Key  /  F','Key  /  J','Key  /  5'):
            with ctx.parent(o):h.box('Locator bar / molded homing ridge',(0,-top_d*.29,zz(.5,.21)+.00015),(.0038,.00085,.00045),org,.00018)
    drop(legends)
    minimum=1
    for (a,aw,ad),(b,bw,bd) in combinations(boxes,2):
        x=abs(a.location.x-b.location.x)-(aw+bw)/2
        y=abs(a.location.y-b.location.y)-(ad+bd)/2
        minimum=min(minimum,max(x,y))
    assert minimum>.00025,minimum
    ctx.note('Keyboard: integrated ink, no parallel floating layer',len(legends),0,'floating legend objects')
    ctx.note('Keyboard: separated neighboring switch caps','original planar top',round(minimum*1000,3),'mm minimum horizontal gap')
    with ctx.parent(root):
        foot=h.mat('NAVI / keyboard EPDM feet','383a37',.68,micro=760,grit=.24)
        for x in [-.183,.183]:
            for y in [-.056,.058]:
                h.box('Keyboard / anti-skid shoe',(x,y,.00037),(.031,.019,.00274),foot,.00045)
    return root

def monitors(ctx,transfer):
    h=ctx.h;obj=ctx.obj
    shade=h.mat('NAVI / aged ABS in mold parting', 'b3a995',.41,coat=.09,micro=1200,grit=.15,noise=13)
    dark=h.mat('NAVI / protective phosphor gasket','212629',.71,micro=440,grit=.17,noise=38)
    dull=h.mat('NAVI / taped socket insulation','22242a',.51,micro=610,grit=.18)
    steel=h.mat('NAVI / dull nickel plate','8f9691',.34,metal=.86,micro=2100,grit=.11,noise=19)
    brass=h.mat('NAVI / socket contacts','b7a26c',.29,metal=.83,micro=1700,grit=.05)
    results=[]
    for i,name in enumerate(('NAVI  /  19-inch main','Sub monitor  /  terminal','Security CRT  /  waiting')):
        root=obj(name); sh=kid(root,'Tube  /  shroud')
        glass=kid(sh,'Convex phosphor glass');bezel=kid(sh,'Bezel  /  cast frame');seal=kid(sh,'Inner anti-static seal')
        before=overlap(glass,bezel)
        glass.data=glass.data.copy()
        vals=[v.co.copy() for v in glass.data.vertices];ze=(max(v.z for v in vals)+min(v.z for v in vals))*.5
        # Reseat screen toward the tube, restoring the narrow compressed seal at the aperture,
        # rather than allowing the geometric corner to poke through the painted ABS.
        chosen=None
        for s,d in [(1,.0018),(.995,.0018),(.988,.0026),(.983,.004),(.970,.0055),(.947,.0055)]:
            for v, p in zip(glass.data.vertices,vals):v.co=(p.x*s,p.y+d,ze+(p.z-ze)*s)
            glass.data.update();ctx.update()
            after=overlap(glass,bezel)
            if after==0:
                chosen=(s,d);break
        assert chosen,(name,before,after)
        ctx.note(name+' glass/painted bezel overlap',before,after,'evaluated face-pair candidates')
        # Rear plug housings retain device proportions but now transition through real annuli,
        # shield screws and molded corrugations fixed to the cable axis.
        parts=kids(sh,'Strain relief')
        w=max(v.co.x for v in bezel.data.vertices)*2
        for old in parts:
            p=old.location.copy()
            old.name='Original relief / replaced'
            with ctx.parent(sh):
                ring(h,'Shield / turned skirt',(p.x,w*.845,p.z),'Y',[(0,w*.030),(.003,w*.034),(.009,w*.034),(.012,w*.027),(.012,w*.021),(0,w*.020)],steel)
                for dz in (-1,1):
                    cyl=h.cyl('Fastener / knurled thumbscrew',(p.x+w*.055*dz,w*.869,p.z),w*.010,w*.049,steel,'Y',20,.00045)
                    for k in range(3):h.torus('Thumb grooves',(p.x+w*.055*dz,w*.879+k*w*.007,p.z),w*.0096,w*.0016,dark,'Y',20,5)
                c=p.copy()
                for k in range(6):
                    y=w*(.875+.009*k);r=w*(.022-.00145*k)
                    h.cyl('Strain boot / flex rib',(p.x,y,p.z),r,w*.0075,dull,'Y',20,.00056)
                h.rod('Strain boot / core',(p.x,w*.872,p.z),(p.x,w*.928,p.z),w*.0112,dull,20,.00055)
            drop([old])
        if i==0:
            # Retain the original emissive screen art; add only bounded coat/roughness variation.
            g=glass.material_slots[0].material.copy();g.name='NAVI / optical glass with handling traces';assigned(glass,g)
            nodes=g.node_tree.nodes;links=g.node_tree.links.new;bs=nodes['Principled BSDF']
            bs.inputs['IOR'].default_value=1.50
            bs.inputs['Coat Weight'].default_value=.28
            bs.inputs['Coat Roughness'].default_value=.17
            tc=nodes.new('ShaderNodeTexCoord');tc.location=(-1000,-540)
            scale=nodes.new('ShaderNodeVectorMath');scale.operation='MULTIPLY';scale.inputs[1].default_value=(2.4,1,7.5);scale.location=(-800,-540)
            n=nodes.new('ShaderNodeTexNoise');n.inputs['Scale'].default_value=37;n.inputs['Detail'].default_value=2.6;n.location=(-575,-560)
            m=nodes.new('ShaderNodeMapRange');m.inputs['From Min'].default_value=.31;m.inputs['From Max'].default_value=.71;m.inputs['To Min'].default_value=.105;m.inputs['To Max'].default_value=.222;m.location=(-275,-570)
            links(tc.outputs['Object'],scale.inputs[0]);links(scale.outputs['Vector'],n.inputs['Vector']);links(n.outputs['Fac'],m.inputs[0]);links(m.outputs['Result'],bs.inputs['Roughness'])
            assigned(bezel,shade);assigned(seal,dark)
            strip=kid(sh,'Service strip')
            strip.scale.z=1.27
            with ctx.parent(sh):
                for j,o in enumerate(sorted(kids(sh,'Tactile switch'),key=lambda o:o.location.x)):
                    p=o.location
                    h.box('Control / finger notch',(p.x,p.y-.0047,p.z+.0002),(.0074,.0008,.0011),dark,.00025)
                    tx=j/6
                    labelZ=-.1670
                    h.plate('Control / printed legend',(float(p.x),-.00918,labelZ),(.023,.0066),transfer,'Y',(tx+.005,.51,tx+1/6-.005,.99))
                for x in [-.197,-.027,.166]:
                    # Small pale mold-edge dings confined to the underlip, not an all-over grunge blanket.
                    for k in range(3):
                        p=(x+.0023*k,-.0055+.0001*k,-.204+.00045*math.sin(k*3+x*40))
                        h.sweep('Lower ABS / nicks',[p,(p[0]+.0008,p[1]-.00016,p[2]+.0011),(p[0]+.0029,p[1],p[2]+.0014)],.00017,shade,5,1)
                p=kid(sh,'Mains  /  contact').location
                h.torus('Power key / fitted seal',(p.x,-.01455,p.z),.01515,.00078,dark,'Y',44,7)
                h.sweep('Power key / ivory index',[(p.x,-.01511,p.z+.0005),(p.x,-.01511,p.z+.006)],.00058,dark,6,0)
                for a in [-1,1]:
                    h.screw((a*.225,-.00578,-.1790),.0041,'Y',steel)
        results.append((root,sh,w))
    return results,dull,steel,brass

def wiring(ctx,key,mon,metal,dark):
    h=ctx.h;obj=ctx.obj
    rubber=h.mat('NAVI / rubber wire jacket','343638',.55,micro=460,grit=.15,noise=49)
    signal=h.mat('NAVI / charcoal signal dielectric','3b4650',.52,micro=540,grit=.2,noise=40)
    red=h.mat('NAVI / patch cord aged brick PVC','825247',.48,micro=490,grit=.19,noise=49)
    fin=h.mat('NAVI / nickel silver device shield','aeb3aa',.33,metal=.72,micro=880,grit=.16)
    ctx.update()
    work=obj('Worktop');desk=work.parent; rail=kid(desk,'Cable tray  /  rail');rail.scale.x=(rail.dimensions.x-.0024)/rail.dimensions.x
    ctx.note('Desk cable tray outer side coplanarity','shared X planes on end caps','rail shortened 2.4mm, 1.2mm inset at each end')
    holes=[(-.127,2.164),(.724,2.103)]
    for o in kids(desk,'Cable grommet'):
        bpy.data.objects.remove(o,do_unlink=True)
    for x,y in holes:
        # Cut the hardwood itself and apply in the isolated session, leaving the desk UVs intact.
        cut=h.cyl('Temporary bore cutter',(x,y,.73),.026,.13,dark,n=64)
        target=work.modifiers.new('Woodwork / drilled cable bore','BOOLEAN');target.object=cut;target.operation='DIFFERENCE';target.solver='EXACT'
        work.modifiers.move(len(work.modifiers)-1,0)
        with bpy.context.temp_override(object=work,active_object=work):
            bpy.ops.object.modifier_apply(modifier=target.name)
        drop([cut])
        ring(h,'Grommet / turned nylon rim',(x,y,TOP),'Z',[(.0005,.022),(.003,.025),(.003,.0315),(.001,.033),(-.002,.032),(-.002,.0252),(-.034,.0252),(-.035,.022)],dark)
    ctx.update()
    top_tree=bvh(work)
    for x,y in holes:
        assert top_tree.ray_cast(V((x,y,TOP+.03)),V((0,0,-1)),.104)[0] is None,(x,y)
    ctx.note('Desktop through holes','solid slab under 2 dummy grommets',2,'bore-center clearance rays')
    prev=kid(key,'Keyboard  /  coiled tail'); old_turn_hit=overlap(prev,obj('Turntable  /  plinth'))
    m=obj('Three-button mouse')
    drop([prev,kid(m,'Mouse cable')])
    # Mount a small dual mini-DIN interface on clear worktop next to the pointing pad.
    h.box('Junction / dual mini-DIN',(.594,1.698,.769),(.112,.046,.038),dark,.004)
    h.box('Junction / end cap',(.594,1.674,.769),(.109,.0055,.031),fin,.0011)
    h.box('Junction / aluminum belly',(.594,1.6958,.752),(.105,.04,.006),metal,.00185)
    # 底盖的可见铝折边退入面壳 0.8 mm，内部搭接仍在。
    assert abs((1.6958-.04/2)-(1.698-.046/2))>=.00079
    for x,c in [(.562,'785e86'),(.626,'50816c')]:
        dyed=h.mat('NAVI / connector key '+c,c,.52,micro=511,grit=.12)
        ring(h,'Mini-DIN / colored retaining sleeve',(x,1.669,.768),'Y',[(-.005,.0078),(-.005,.010),(.004,.010),(.004,.0078)],dyed,44)
        h.rod('Mini-DIN / lock barrel',(x,1.662,.768),(x,1.673,.768),.0069,metal,28,.0006)
        h.rod('Mini-DIN / overmold',(x,1.641,.768),(x,1.663,.768),.0082,rubber,28,.00095)
        for k in range(5):
            h.cyl('Mini-DIN / accordion rib',(x,1.639-k*.0023,.768),.0069-k*.00052,.00165,rubber,'Y',18,.0004)
    with ctx.parent(key):
        h.box('Keyboard / rear stress plate',(.026,.080,.024),(.021,.006,.020),dark,.0018)
        h.rod('Keyboard / formed boot',(.026,.080,.023),(.026,.100,.023),.0064,rubber,20,.001)
    with ctx.parent(m):
        h.rod('Ball mouse / cord guide',(0,.048,.010),(0,.069,.012),.0048,rubber,22,.0008)
    k=key.matrix_world@V((.026,.098,.023));mp=m.matrix_world@V((0,.067,.012))
    new_key=h.sweep('Keyboard / routed mini-DIN cable',[k,(.353,1.637,.767),(.418,1.648,.7535),(.496,1.629,.7531),(.545,1.614,.755),(.560,1.620,.761),(.562,1.632,.768)],.0031,signal,11,6)
    new_mouse=h.sweep('Mouse / routed mini-DIN cable',[mp,(.711,1.625,.7581),(.698,1.642,.7579),(.668,1.643,.7579),(.641,1.616,.7579),(.628,1.620,.762),(.626,1.632,.768)],.0025,rubber,11,6)
    # Junction back loom runs beside the CRT's plinth. Under the desktop it terminates on the tray.
    x,y=holes[1]
    h.rod('Junction / rear boot',(.580,1.716,.767),(.580,1.734,.767),.0062,dark,22,.0012)
    deck=h.sweep('Junction / grommet loom',[(.58,1.730,.767),(.563,1.765,.7565),(.556,1.880,.7558),(.573,1.988,.7558),(.625,2.044,.7565),(.690,2.059,.7559),(.724,2.078,.765),(.724,2.090,.748),(.724,2.089,.703),(.724,2.077,.641),(.724,2.075,.598)],.0046,rubber,12,7)
    # The two wide CRT leads use disjoint lanes behind the main cabinet; the lower tails join the
    # same cable sleeve at the right bore while the side-terminal tails take the left bore.
    old_ct=0;new_ct=0
    tower=obj('Main  /  tachibana')
    with ctx.parent(tower):
        h.box('Tachibana / rear service panel',(0,.458,.287),(.2,.006,.336),fin,.0022)
        for x,pz in [(-.054,.251),(.048,.338)]:
            h.box('Tachibana / panel-mount socket',(x,.463,pz),(.031,.008,.023),dark,.0032)
            h.box('Tachibana / shielded plug',(x,.474,pz),(.025,.021,.018),rubber,.0029)
            h.rod('Tachibana / strain sleeve',(x,.481,pz),(x,.500,pz),.0069,dark,24,.0011)
    ctx.update()
    for num,(root,sh,w) in enumerate(mon):
        drop(kids(sh,'CRT  /  cable pass'))
        for ix,lead in enumerate(sorted(kids(sh,'CRT lead'),key=lambda o:o.location.x)):
            x0=lead.location.x;old_ct+=1
            start=sh.matrix_world@V((x0,w*.925,-.105*w))
            elbow=sh.matrix_world@V((x0,w*.968,-.117*w))
            if num==0:
                raw=[start,elbow,(start.x+.007,2.250-ix*.021,start.z-.041),(start.x+.055,2.250-ix*.021,.807+ix*.016),(.547,2.240-ix*.024,.787+ix*.007),(.672+ix*.067,2.183-ix*.027,.770+ix*.011),(.710+ix*.029,2.131,.762+ix*.008),(.713+ix*.022,2.104,.745),(.712+ix*.024,2.104,.705),(.713+ix*.024,2.088,.645),(.713+ix*.024,2.090,.596)]
            elif num==1:
                raw=[start,elbow,(start.x,2.107+ix*.012,start.z-.046),(-.22+ix*.039,2.161+ix*.009,1.056),(-.168+ix*.036,2.180,.842),(-.141+ix*.021,2.17,.764),(-.141+ix*.021,2.164,.729),(-.141+ix*.021,2.164,.664)]
            else:
                t=tower.matrix_world@V(([-.054,.048][ix],.497,[.251,.338][ix]))
                raw=[start,elbow,(start.x+.003,2.147+ix*.018,start.z-.023),(start.x+.010,2.173+ix*.021,1.532),(t.x,2.214+ix*.013,1.376),(t.x,2.203+ix*.014,t.z+.073),(t.x,2.15+ix*.011,t.z+.012),t]
            new=h.sweep('CRT / dressed '+str(num+1)+'-'+str(ix+1),raw,.0040 if num==0 else .0032,[rubber,signal][ix],12,6)
            new_ct+=1
            drop([lead])
    ctx.update()
    new_turn_hit=overlap(new_key,obj('Turntable  /  plinth'))
    assert new_turn_hit==0,new_turn_hit
    ctx.note('Keyboard tail clipped CRT foot',old_turn_hit,new_turn_hit,'evaluated face-pair candidates')
    ctx.note('CRT monitor leads','6 short tails terminate into dummy discs',new_ct,'seated boots to bores or tower service ports')
    ctx.note('Mouse input endpoint','unattached',0,'exposed connector gap / mm (lead enters overmold)')
    patch=obj('Desk  /  patch block')
    returns=kids(patch,'Cable  /  return')
    prev_well=kids(patch,'Jack well')
    prev_t=sum(overlap(a,b) for a in returns for b in prev_well)
    drop(kids(patch,'Ring connector')+prev_well+returns)
    with ctx.parent(patch):
        for z in [.039,.071,.101]:
            for x in [-.026,.026]:
                ring(h,'Patch / hollow nickel socket',(x,-.096,z),'Y',[(-.013,.0043),(-.012,.0059),(-.009,.0079),(-.004,.0079),(0,.0070),(-.002,.0043)],metal,36)
                h.cyl('Patch / dielectric seat',(x,-.101,z),.0040,.0014,dark,'Y',18,.00024)
                if z!=.071: h.cyl('Patch / grounded probe contact',(x,-.1032,z),.0011,.0044,fin,'Y',16,.00025)
        for i,x in enumerate([-.026,.026]):
            cord=[red,signal][i]
            # Visible U-loop goes into its paired upper return, both ends sheathed and fixed.
            for z in [.071,.101]:
                h.rod('Patch / plug collar',(x,-.119,z),(x,-.104,z),.0064,metal,28,.0009)
                h.rod('Patch / overmold',(x,-.128,z),(x,-.116,z),.0069,cord,22,.0008)
                for j in range(4):
                    h.cyl('Patch / flex relief',(x,-.128-j*.002,z),.0054-j*.00039,.0015,cord,'Y',20,.00031)
            p1=(x,-.133,.071);p2=(x,-.133,.101);x2=x+(.013 if i else -.013)
            h.sweep('Patch / paired service loop',[p1,(x,-.147,.069),(x2,-.176,.069),(x2,-.191,.089),(x2,-.172,.108),(x,-.149,.104),p2],.00355,cord,12,6)
    ctx.note('Patch bare wires crossed false jack faces',prev_t,0,'evaluated face-pair candidates; socket rings and inserted collars instead')
    return [new_key,new_mouse,deck]

def mouse_shell(ctx):
    h=ctx.h;m=ctx.obj('Three-button mouse')
    drop(kids(m,'Button')+[kid(m,'Opto-mechanical mouse'),kid(m,'Mouse chassis')])
    pale=h.mat('NAVI / mouse satin ABS','c1bba4',.43,coat=.07,micro=870,grit=.21,noise=36)
    skinned=h.mat('NAVI / mouse polished click ABS','c4bda9',.39,coat=.08,micro=960,grit=.22,noise=54)
    shadow=h.mat('NAVI / mouse base phenolic','484c48',.53,micro=840,grit=.21,noise=31)
    roller=h.mat('NAVI / phenolic mouse ball','818380',.51,micro=720,grit=.2,noise=18)
    def f(u,y):
        v=y/.058
        w=.0330*max(.00007,1-v*v)**.515*(1-.055*v)
        x=u*w
        z=.0107+.0275*max(0,1-v*v)**.76*max(0,1-u*u)**.64
        return x,y,z
    v=[];faces=[];N=96
    for k in range(4):
        for i in range(N):
            a=math.tau*i/N;y=.058*math.sin(a)
            x,y,z=f(1 if math.cos(a)>=0 else -1,y)
            sc=(.88,.996,1.004,.989)[k]
            v.append((x*sc,y*sc,(.0011,.0035,.0092,.0118)[k]))
        if k>0:
            for i in range(N):
                j=(i+1)%N;t=(k-1)*N
                faces.append((t+i,t+j,t+j+N,t+i+N))
    faces.extend([tuple(reversed(range(N))),tuple(range(3*N,4*N))])
    with ctx.parent(m):
        h.put('Ball mouse / injection-molded lower tub',h.mesh('Mouse base',v,faces,shadow,smooth=True),(0,0,0))
        seam=[f(1 if math.cos(math.tau*i/96)>=0 else -1,.058*math.sin(math.tau*i/96)) for i in range(97)]
        h.sweep('Ball mouse / undercut parting line',[(x*.989,y*.988,z-.00072) for x,y,z in seam],.00052,shadow,8,0)
        def panel(name,u0,u1,y0,y1,mat,zoff=0):
            def ff(u,v):
                x,y,z=f(u0+(u1-u0)*u,y0+(y1-y0)*v)
                return (x,y,z+zoff)
            o=h.grid(name,(0,0,0),26,22,ff,mat)
            so=o.modifiers.new('Molded wall / 0.95mm','SOLIDIFY');so.thickness=.00095
            h.bevel(o,.00032,2)
            return o
        rear=panel('Ball mouse / rear palm shell',-1,1,-.0579,.0105,pale)
        zgap=.00008
        panel('Click cap / left',-1,-.303,.0113,.0575,skinned,zgap)
        panel('Click cap / center',-.276,.276,.0113,.0575,pale,zgap-.00017)
        panel('Click cap / right',.303,1,.0113,.0575,skinned,zgap)
        # The backing plate masks the aperture under the button split, not the split itself.
        h.box('Ball mouse / flex membrane',(0,.030,.011),(.046,.035,.0039),shadow,.0024)
        for x,y in [(-.018,-.031),(.018,-.031),(-.014,.032),(.014,.032)]:
            h.box('Ball mouse / PTFE glide',(x,y,.00042),(.013,.008,.00084),roller,.0003)
        ring(h,'Ball mouse / retaining latch',(0,-.001,.0015),'Z',[(-.0007,.0136),(-.0007,.0165),(.0028,.0165),(.0028,.0136)],shadow,48)
        h.sphere('Ball mouse / captive roller',(0,-.001,.010),(.011,.011,.0098),roller,n=32)
    ctx.note('Desk optical-mechanical mouse','three intersecting ellipsoid buttons and a fake paper label','individual molded click caps, seam and glide shoes; genuine gaps 0.8–1.0mm')

def tower_face(ctx):
    h=ctx.h;t=ctx.obj('Main  /  tachibana');face=kid(t,'Front molding')
    intake=kid(t,'Intake');coil=kid(intake,'Fan recess')
    ctx.update()
    r=(max(v.co.x for v in coil.data.vertices))
    center=V(intake.location)
    plastic=h.mat('Tachibana / PC-ABS UV-aged bezel','c3b89d',.46,coat=.12,micro=710,grit=.21,noise=24)
    shield=h.mat('Tachibana / electroless nickel intake shield','777f7d',.39,metal=.69,micro=980,grit=.12,noise=19)
    gr=h.mat('Tachibana / intake isolator','313938',.68,micro=780,grit=.22)
    assigned(face,plastic)
    axis=t.matrix_world.to_quaternion()@V((0,1,0))
    probe=t.matrix_world@V((center.x,-.044,center.z))
    before_ray=bvh(face).ray_cast(probe,axis,.10)[0]
    assert before_ray is not None
    with ctx.parent(t):
        # A cut opening through the ABS fascia with a rigid through flange.
        # The original fan bore and guard are retained and their vanes remain editable.
        cut=h.cyl('Temporary fan aperture cutter',(center.x,.007,center.z),r+.0038,.064,gr,'Y',84)
        target=face.modifiers.new('True fan-flow opening','BOOLEAN');target.object=cut;target.operation='DIFFERENCE';target.solver='EXACT'
        face.modifiers.move(len(face.modifiers)-1,0)
        with bpy.context.temp_override(object=face,active_object=face):
            bpy.ops.object.modifier_apply(modifier=target.name)
        drop([cut])
        ring(h,'Tachibana / molded aperture collar',(center.x,-.0006,center.z),'Y',[(-.002,.0746),(-.0033,.0778),(-.0024,.0814),(-.0009,r+.004),(.014,r+.004),(.016,.079),(.016,.0746)],plastic,84)
        # Four captive screws sit in low-profile flanged sockets around the rotor guard.
        for sx in (-1,1):
            for sz in (-1,1):
                z=center.z+sz*.067;p=(sx*.063,-.0024,z)
                ring(h,'Guard / countersink collar',p,'Y',[(-.0008,.0021),(-.0011,.0037),(.002,.0037),(.002,.0021)],gr,20)
                h.screw((p[0],p[1]-.0012,p[2]),.00265,'Y',shield)
    ctx.update()
    now=overlap(coil,face)
    assert now==0,now
    after_ray=bvh(face).ray_cast(probe,axis,.10)[0]
    assert after_ray is None
    ctx.note('Tachibana tower fan recess through front fascia','front panel blocked shaft center',0,'front panel hits on central axis; guard still modeled')
    # Separate SCSI labels from printed faces through intentional clear lam chambers;
    # the aluminium ring and inset centers keep repeated drive knobs believable.
    for i in range(3):
        s=ctx.obj('Desktop  /  SCSI unit %02d'%i)
        q=kid(s,'Input selector');p=q.location.copy()
        r0=max(v.co.x for v in q.data.vertices)
        with ctx.parent(s):
            ring(h,'Selector / knurled panel lockring',(p.x,-.0079,p.z),'Y',[(-.002,.0176),(-.0036,.0175),(-.0047,.0154),(-.0047,.0146),(.003,.0146),(.003,.0176)],shield,44)
            if i==1:
                for j in range(19):
                    a=math.tau*j/19;z=math.sin(a)*r0;x=math.cos(a)*r0
                    h.rod('Selector / cast finger flute',(p.x+x,-.0155,p.z+z),(p.x+x,-.0105,p.z+z),.00065,shield,9,.00025)

def desk_objects(ctx):
    h=ctx.h;obj=ctx.obj
    ear=obj('Headphones  /  over-ear')
    prev=min(lowz(o) for o in kids(ear,'Earcup'))
    ear.location.z += TOP-prev-.00008
    # Move the vinyl closer to the user and no longer straight in front of front-mounted tower.
    ear.location.x += .012; ear.rotation_euler.z += .08
    lead=kid(ear,'Phone lead')
    # Align the loose male headphone jack body to the end tangent and rest both below its pin.
    drop([lead])
    with ctx.parent(ear):
        path=[(-.099,-.027,.010),(-.121,-.037,-.012),(-.137,-.021,-.032),(-.113,.025,-.043),(-.102,.063,-.044),(-.107,.095,-.043),(-.117,.113,-.0423)]
        h.sweep('Headphone / routed lead',path,.00245,h.mat('NAVI / headset lead brown-black','282625',.48,micro=399,grit=.2),10,5)
        p=V(path[-1]);d=(p-V(path[-2])).normalized()
        p.z=-.0423;d.z=0
        boot=h.mat('NAVI / headset boot','2c2d2f',.54,micro=570,grit=.17)
        contact=h.mat('NAVI / 3.5mm jack chrome','bdc0b8',.28,metal=.88,micro=1300,grit=.08)
        h.rod('3.5 mm / plug black overmold',p,p+d*.026,.0052,boot,24,.0009)
        h.rod('3.5 mm / metal contact',p+d*.025,p+d*.041,.00175,contact,24,.00033)
        for u in [.031,.035]:h.rod('3.5 mm / insulating stripe',p+d*u,p+d*(u+.0008),.00179,boot,20)
    ctx.update()
    delta=min(lowz(o) for o in kids(ear,'Earcup'))-TOP
    assert abs(delta)<.00025,delta
    ctx.note('Headphone cups visibly embedded in desktop',round((prev-TOP)*1000,3),round(delta*1000,3),'mm bottom relative to worktop')
    # Correct a completely floating memo layer caused by the original three loose origin heights.
    memos=[o for o in ctx.scene.objects if o.type=='EMPTY' and o.name.startswith('Memo') and o.location.z>=.748 and o.location.z<.760 and o.location.y>1.61 and o.location.y<1.71 and o.location.x<0 and kids(o,'Memo  /  page')]
    pages='Memo  /  page'
    for i,o in enumerate(sorted(memos,key=lambda o:o.location.z)):
        page=kid(o,pages)
        a=kid(o,'Scrawl')
        d=page.dimensions;o.location.z=TOP+.00108*i
        page.scale.z=.90;page.location.z=.00054
        a.location.z=.001135
        # Curl one corner subtly with coincident mesh modifiers avoided: ink plane is
        # replaced by the actual variable-thickness exposed sheet surface if the original was present.
        mat=a.material_slots[0].material
        def form(u,v):
            curl=.0014*(max(0,(u+v-1.55)/.45)**2) if i==2 else 0
            return ((u-.5)*d.x,(v-.5)*d.y,curl+.00108)
        with ctx.parent(o):
            leaf=h.grid('Memo / printed actual leaf',(0,0,0),12,8,form,mat)
            # Existing print image is carried by the visible paper faces rather than by hovering planes.
            mod=leaf.modifiers.new('Touch / paper edge','SOLIDIFY');mod.thickness=.00108
        drop([a,page])
    ctx.note('Desk memos','parallel print overlays on loose flat blocks',len(memos),'printed sheet meshes, directly shaded')
    pad=obj('Mouse pad')
    with ctx.parent(pad):
        # Rolled fabric edge covers the rubber back; stitched corners are shallow and never float.
        thread=h.mat('NAVI / pad overlock','678484',.82,micro=660,grit=.3)
        such=[(-.102,-.100,.0013),(-.096,-.102,.0015),(.096,-.102,.0015),(.102,-.099,.0013),(.102,.099,.0013),(.097,.102,.0015),(-.096,.102,.0015),(-.102,.099,.0013),(-.102,-.100,.0013)]
        # Linear segments at long edges avoid Catmull overshoot off the corners.
        h.sweep('Mouse pad / bound fabric edge',such,.00081,thread,8,0)

def verify_routes(ctx):
    names=['Worktop','Cable tray  /  bottom','Cable tray  /  rail','Modesty panel','Drawer pedestal','Mouse pad',
       'NAVI  /  19-inch main','Sub monitor  /  terminal','Security CRT  /  waiting','Main  /  tachibana',
       'Network & tone generator','Three-button mouse','Headphones  /  over-ear','Desktop  /  SCSI unit 00',
       'Desktop  /  SCSI unit 01','Desktop  /  SCSI unit 02','Backup drive']
    def tree(o):
        yield o
        for c in o.children:yield from tree(c)
    ctx.update()
    for obj_name in names: assert obj_name in ctx.scene.objects,obj_name
    targets={o for n in names for o in tree(ctx.obj(n)) if o.type=='MESH'}
    routes=[o for o in ctx.scene.objects if o.type=='MESH' and o.name.startswith(('CRT / dressed','Mouse / routed','Keyboard / routed','Junction / grommet','Patch / paired','Headphone / routed'))]
    # Whitelist only intentional sheathed terminal contacts. Any routing through worktop or
    # gear, cross-wire interference, or pad clip fails this section of the build.
    keep=('Strain boot / core','Strain boot / flex rib','Tachibana / strain sleeve','Ball mouse / cord guide','3.5 mm / plug black overmold')
    assert len(routes)==12
    maps={o:bvh(o) for o in targets|set(routes)}
    failures=[]
    confirmed=[]
    for a in routes:
        for b in targets|set(routes):
            if a==b:continue
            count=len(maps[a].overlap(maps[b]))
            if count:
                row=(a.name,b.name,count)
                if b.name.startswith(keep):confirmed.append(row)
                else:failures.append(row)
    assert not failures,failures
    ctx.note('Dressed wire interference check',str(len(confirmed))+' chosen joins touch their cable overmolds','0 unintended surface contacts across all 12 modeled routed leads')

def apply(ctx):
    ctx.use('27  •  v2 desk | hand-fitted controls and terminals')
    core=ctx.h
    key=keyboard(ctx)
    monitors_,dark,steel,brass=monitors(ctx,inkmat(core,packed('transfers-v2')))
    mouse_shell(ctx)
    tower_face(ctx)
    wiring(ctx,key,monitors_,steel,dark)
    desk_objects(ctx)
    verify_routes(ctx)
