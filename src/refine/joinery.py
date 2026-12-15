"""按实物接合重做踢脚线、门框、门槛和窗外近景。"""
from math import sin,cos,pi,tau
from mathutils import Vector as V
import bpy

def number(o):
    tail=o.name.rsplit('.',1)[-1]
    return int(tail) if tail.isdigit() else 0

def existing(prefix,coll):
    return sorted([o for o in bpy.data.collections[coll].objects
                  if o.name==prefix or o.name.rsplit('.',1)[0]==prefix],key=number)

def omit(objs):
    for o in list(objs): bpy.data.objects.remove(o,do_unlink=True)

def apply(ctx):
    h=ctx.h
    built='01  •  Apartment | joinery & boards'
    entry='02  •  Entrance | threshold & switches'
    ext='04  •  Neighbourhood | sashes & rooflines'
    ctx.use('45  •  Refined room | miters, jamb and threshold')
    top=2.54; W=2.06; D=2.44
    dm=ctx.material('Trim  /  stained birch')
    trim=ctx.material('White enamel trim')
    paint=ctx.material('Painted wood  /  grayed celadon')
    brass=ctx.material('Brass ferrules'); steel=ctx.material('Steel  /  polished edge')
    rubber=ctx.material('Rubber  /  feet')
    corner_count=sum(len(existing(k,built)) for k in ['Skirting','Scotia','Picture rail','Cap molding'])
    for k in ['Skirting','Scotia','Picture rail','Cap molding']:
        omit(existing(k,built))

    # 四边沿逆时针绕行；内角每一条轮廓边按本层厚度榫切。实际展示面不共面。
    runs=[
      ('south west',(-W,-D),(-.7714,-D),True,False),
      ('south east',(.2064,-D),(W,-D),False,True),
      ('east',(W,-D),(W,D),True,True),
      ('north',(W,D),(-W,D),True,True),
      ('west',(-W,D),(-W,-D),True,True),
    ]
    caps=[('south',(-W,-D),(W,-D),True,True),*runs[2:]]
    base=[
      (.0016,.00075),(.030,.00075),(.030,.0054),(.0288,.0085),
      (.0262,.0111),(.0238,.0130),(.022,.0182),(.022,.0712),
      (.021,.0754),(.0185,.078),(.0145,.080),(.0016,.080)
    ]
    crown=[(.0012,top-.0378),(.016,top-.0378),(.020,top-.0356),(.023,top-.03),
           (.023,top-.016),(.026,top-.012),(.027,top-.004),(.026,top-.0006),(.0012,top-.0006)]
    bead=[(.0012,top-.0522),(.027,top-.0522),(.031,top-.0515),(.034,top-.0476),
          (.034,top-.045),(.0305,top-.0422),(.025,top-.0422),(.0012,top-.0422)]
    def moulding(key,a,b,sa,sb,profile,mat,idx):
        a,b=V(a),V(b); e=(b-a).normalized(); interior=V((-e.y,e.x))
        points=[]; tex=[]
        z0=profile[0][1]
        for endpoint,sg,mt in ((a,1,sa),(b,-1,sb)):
            for inset,z in profile:
                delta=(inset+.00052 if mt else 0)*sg
                pos=endpoint+inset*interior+delta*e
                points.append((pos.x,pos.y,z))
                tex.append((.137*idx+(pos-a).dot(e)/1.56,.21+idx*.077+(z-z0)/.257))
        n=len(profile)
        faces=[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
        o=h.put(key,h.mesh(key,points,faces,mat,tex),V((0,0,0)))
        return h.bevel(o,.00042,2)
    for q,r in enumerate(runs):moulding('Ash skirting / scribed '+r[0],*r[1:],base,dm,q)
    for q,r in enumerate(caps):
        moulding('Crown / return '+r[0],*r[1:],crown,trim,q)
        moulding('Picture rail / miter '+r[0],*r[1:],bead,paint,q)
    ctx.note('Corner joinery · profiled mitered returns and separate doorway butt joints',
             {'original_overlapping_pieces':corner_count,'case_return_trim_axial_candidates':18},
             {'new_profiled_runs':13,'finished_miter_reveal_mm':round(2*.00052/2**.5*1000,2),'doorway_butt_gaps_mm':.4})

    # 真门槛：斜坡、压条、止口和阳极镀层；闭门的地脚缝不再用自发光平面。
    for k in ['Casing  /  ash','Casing  /  lintel','Threshold','Hall  /  low incandescent spill']:
        omit(existing(k,entry))
    floor=ctx.material('Satin aluminum')
    felt=h.mat('Door  /  dulled felt weather strip','383332',.82,micro=1100,grit=.22,noise=21)
    aged=h.mat('Threshold  /  oxidized brass','8d7452',.45,.83,coat=.05,micro=1164,grit=.12,noise=6)
    stone=h.mat('Hall  /  old terrazzo border','6c6355',.55,metal=.03,micro=545,grit=.25,noise=21)
    for x,l in [(-.7415,'hinge'),(.1765,'strike')]:
        h.box('Door casing / '+l,(x,-2.423,1.0205),(.059,.095,2.039),dm,.0021,grain=(.86,1.75))
    h.box('Casing / lintel seated',(-.2825,-2.423,2.0725),(.977,.095,.064),(dm),.0020,grain=(-.65,1.61))
    for x,label in [(-.712,'hinge jamb'),(.146,'strike jamb')]:
        h.box('Door stop / '+label,(x,-2.474,1.028),(.019,.025,2.032),dm,.0015,grain=(.51,1.72))
        h.box('Felt leaf stop / '+label,(x,-2.462,1.027),(.013,.0028,2.022),felt,.0006)
    h.box('Door stop / head',(-.2825,-2.474,2.038),(.837,.025,.019),dm,.0013,grain=(-.51,1.72))
    h.box('Strike plate / blued brass',(.136,-2.426,.914),(.0067,.021,.058),aged,.0009)
    for z in (.895,.934): h.screw((.132,-2.426,z),.0027,'-X',m=brass)
    pr=[(-2.517,-.004),(-2.517,.0013),(-2.485,.0062),(-2.403,.0062),
        (-2.37,.0013),(-2.37,-.004)]
    lo,hi=-.705,.140
    pts=[(x,y,z) for x in (lo,hi) for y,z in pr];n=len(pr)
    fs=[tuple(reversed(range(n))),tuple(range(n,n*2))]+[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]
    sill=h.put('Threshold / extruded ramp',h.mesh('Threshold / extruded ramp',pts,fs,floor),(0,0,0))
    h.bevel(sill,.00062,2)
    for y in (-2.423,-2.443,-2.475):
        h.box('Threshold traction groove',(-.2825,y,.00651),(.815,.00066,.00072),aged,.00025)
    for x in (-.626,-.281,.063):h.screw((x,-2.448,.00625),.00345,'Z',m=steel,slotted=True)
    h.box('Hall terrazzo / warm undercut',(-.2825,-2.713,-.013),(.872,.40,.025),stone,.002)
    under=ctx.obj('Hall  /  under door')
    under.location=(-.306,-2.643,.092)
    under.rotation_mode='QUATERNION';under.rotation_quaternion=h.aim(under.location,(-.321,-2.405,.008))
    under.data=under.data.copy();under.data.energy=2.28;under.data.size_y=.028;under.data.spread=1.36
    drop=.0195-.0062
    assert .012<drop<.016
    ctx.note('Entry · toe-safe sloped threshold, real stops, lamp moved outside leaf',
             {'emissive_leak_surface':True,'light_y_before':-2.428,'hinge_was_at_casing_edge':True},
             {'ceiling_indirect_light_inside_closed_leaf':False,'opening_at_bottom_mm':round(drop*1000,1),'under_door_light_y':round(under.location.y,3),'liner_is_scuffed_brass_not_emission':True})

    # 窗外旧版把褶皱和帘本体堆成多个矩形，窗框也穿入了同一个端面。
    # 每块窗帘现在是一张连续褶皱面，固定在独立的窗洞深度上。
    ctx.use('46  •  Refined exterior | softly folded curtains')
    curtains=existing('Drapery',ext); pleats=existing('Curtain pleat',ext)
    for i,o in enumerate(curtains):
        x,y,z=o.location
        d=[max(v.co[a] for v in o.data.vertices)-min(v.co[a] for v in o.data.vertices) for a in range(3)]
        m=o.data.materials[0]
        width=d[1]*.98
        def cloth(u,v):
            vv=(v-.5)*(d[2]-.039)
            fold=.015*(.73+.27*(1-v))*cos((3.1*u+.035*sin(6*v)+.021*i)*tau)+.004*sin(12*u+8*v)
            return (fold-.015*(1-v)**2,width*(u-.5)+.003*sin(v*tau)*sin(pi*u),vv+.005*cos(5*u+1.1*i)*(1-v)**2)
        drape=h.grid('Drapery / single pleated panel',(x-.019,y,z-.003),30,14,cloth,m)
        so=drape.modifiers.new('Woven thickness','SOLIDIFY');so.thickness=.0008;so.offset=0
    omit(curtains+pleats)
    ctx.note('Windows across the street · continuous cloth replaces intersecting placeholder solids',
             {'drapery':len(curtains),'overlaid_pleat_boxes':len(pleats)},
             {'individual_continuous_panels':len(curtains),'separate_pleat_intersection':0})
    # 按原部件编号保留分体机、风扇、底座和管线的相对关系，再移动整个成套组件。
    units=existing('Outdoor unit',ext);fans=existing('Cooling fan',ext);guards=existing('Fan guard',ext)
    feet=existing('Foot',ext);lines=existing('Condenser line',ext)
    assert len(units)==len(fans)==len(lines) and len(guards)==4*len(units) and len(feet)==2*len(units)
    shifted=0
    for i in range(0,len(units),2):
        a,b=units[i:i+2]
        if abs(b.location.x-a.location.x)<.60 and abs(b.location.y-a.location.y)<.89:
            sign=1 if b.location.y>=a.location.y else -1
            dy=.89*sign-(b.location.y-a.location.y)
            k=i+1
            for o in [b,fans[k],lines[k],*guards[4*k:4*k+4],*feet[2*k:2*k+2]]:o.location.y+=dy
            assert abs(a.location.y-b.location.y)>.875
            shifted+=1
    ctx.note('Rooftop condenser units and support feet',{'shared_end_or_base_faces':True},
             {'relocated_complete_sets':shifted,'minimum_side_spacing_for_conflicts_mm':890})
