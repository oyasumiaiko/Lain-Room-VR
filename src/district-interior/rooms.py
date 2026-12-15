"""Upper living and utility rooms, independent of street and stair."""
import math, random
from mathutils import Euler
P=math.pi
def apply(c):
    R=random.Random(683)
    C=c.cyl; B=c.box; A=c.area; T=c.pipe; M=c.mat
    # Chosen to survive mixed 2700–6500 K practicals, no film texture.
    wall=M('Rooms | gypsum • faded rice', 'c0b6a7',.93)
    warmplaster=M('Rooms | ochre old plaster', 'a58e76',.92)
    oak=M('Rooms | russet oak face', '8a634b',.56)
    dark=M('Rooms | brown ash end grain', '4c3e36',.69)
    edge=M('Rooms | split brown moulding', '635040',.63)
    veneer=M('Rooms | waxed dowel birch','967955',.51)
    skin=M('Rooms | ivory scratched laminate','b9b5a3',.61)
    grate=M('Rooms | pressed slate enamel','5b666a',.62)
    teal=M('Rooms | grey-green powdercoat','606b63',.64)
    ink=M('Rooms | faded black appliance','262a2d',.54)
    tin=M('Rooms | satin stainless','b0b8b6',.34,.63)
    foil=M('Rooms | softened aluminium','929fa1',.48,.53)
    bronze=M('Rooms | dark stove iron','55514d',.56,.47)
    rubber=M('Rooms | gray gasket','464441',.91)
    glass=M('Rooms | smoked glass grille','666b6b',.25,.13)
    blue=M('Rooms | stoneware prune-indigo','515f74',.51)
    red=M('Rooms | terracotta bowl','915f57',.52)
    moss=M('Rooms | old cotton woven green','777d68',.95)
    cloth=M('Rooms | nubby barley cotton','baab98',.92)
    paper=M('Rooms | ivory paper','b6afa1',.90)
    eggshell=M('Rooms | ceramic enamel','c6c8b8',.46)
    grout=M('Rooms | aged grout','808e87',.90)
    clay=[M('Rooms | glaze shade %02d'%i,v,.68) for i,v in enumerate(('a2aaa2','a7aea4','b0b5ab','a7ada1','b0b9b1','aab3a5'))]
    boards=[M('Rooms | oak board %02d'%i,v,.56) for i,v in enumerate(('85674f','94735a','937457','8f7154','9e7b5b','9b7357','8c694e'))]
    whites=[M('Rooms | bath stone %02d'%i,v,.73) for i,v in enumerate(('abb2a4','b1b6aa','aeb4a7','b8bdb4','a6afa8'))]
    def patina(m,scale,strength):
        nd=m.node_tree.nodes; link=m.node_tree.links.new
        bs=nd.get('Principled BSDF'); co=nd.new('ShaderNodeTexCoord');co.location=(-750,30)
        mapping=nd.new('ShaderNodeVectorMath');mapping.operation='MULTIPLY';mapping.inputs[1].default_value=scale
        mapping.location=(-560,30);link(co.outputs['Object'],mapping.inputs[0])
        tx=nd.new('ShaderNodeTexNoise');tx.inputs['Detail'].default_value=2.4;tx.inputs['Scale'].default_value=1.0;tx.location=(-360,30)
        link(mapping.outputs[0],tx.inputs['Vector'])
        ra=nd.new('ShaderNodeValToRGB');ra.location=(-120,80)
        color=bs.inputs['Base Color'].default_value[:]
        a,b=ra.color_ramp.elements;a.position=.15;b.position=.84
        a.color=tuple(v*(1-strength) for v in color[:3])+(1,)
        b.color=tuple(v*(1+strength) for v in color[:3])+(1,)
        link(tx.outputs['Fac'],ra.inputs[0]);link(ra.outputs[0],bs.inputs['Base Color'])
        bn=nd.new('ShaderNodeBump');bn.location=(120,-145);bn.inputs['Strength'].default_value=.12;bn.inputs['Distance'].default_value=.003
        link(tx.outputs['Fac'],bn.inputs['Height']);link(bn.outputs[0],bs.inputs['Normal'])
    for m in boards:patina(m,(47.,2.2,39.),.31)
    for m in (oak,dark,veneer):patina(m,(7.2,13.4,94.),.23)
    for m in (moss,cloth):patina(m,(460.,320.,290.),.21)
    for m in (wall,warmplaster):patina(m,(7.5,6.8,5.5),.09)
    rx=(P/2,0,0); ry=(0,P/2,0)
    def rect(n,x,y,z,sx,sy,sz,m,b=.012):return B(n,(x,y,z),(sx,sy,sz),m,b)
    def cyl(n,p,r,d,m,rot=None,v=32):
        if rot is None:return C(n,p,r,d,m,verts=v)
        return C(n,p,r,d,m,rot=rot,verts=v)
    def pipe(n,pts,r,m):return T(n,pts,r,m)
    c.section('INTERIOR  |  30 Upper kitchen / fabric and wood')
    rect('Kitchen / solid underlay at wood joints',-3.08,-4.12,-.039,3.60,3.06,.025,dark,.001)
    for j in range(19):
        x=-4.88+(j+.5)*3.60/19
        mark=[-5.65,-5.65+.35+(j%3)*.30,-4.05+(j%4)*.173,-2.59]
        for a,b in zip(mark,mark[1:]):
            rect('Laid floorboard / staggered cut',x,(a+b)/2,-.012,3.60/19-.002,b-a-.0015,.024,R.choice(boards),.0014)
    rect('Kitchen / west lining',-4.845,-4.115,1.29,.070,3.07,2.58,wall,.005)
    rect('Kitchen / north lining',-3.063,-2.624,1.29,3.50,.088,2.58,warmplaster,.006)
    rect('Kitchen utility divider',-3.063,-5.62,1.29,3.50,.060,2.58,wall,.005)
    rect('Kitchen / mineral ceiling',-3.08,-4.116,2.556,3.60,3.068,.048,wall,.004)
    for y in (-2.679,-5.561):
        rect('Kitchen / base shoe',-3.080,y,.044,3.52,.026,.088,edge,.005)
        rect('Kitchen / rail shadow',-3.080,y,2.26,3.48,.012,.023,dark,.003)
    rect('Kitchen / side base shoe',-4.786,-4.118,.042,.040,2.852,.084,edge,.005)
    c.section('INTERIOR  |  31 Kitchenette & functional hardware')
    # North termination refrigerator, then backsplash cooker / sink / drainer.
    rect('Refrigerator / molded compact case',-4.498,-2.996,.644,.602,.560,1.260,skin,.044)
    for z,h in ((.393,.743),(.995,.424)):
        rect('Refrigerator / foam door gasket',-4.185,-2.993,z,.032,.511,h,rubber,.023)
        rect('Refrigerator / separate enamel door',-4.158,-2.993,z,.042,.528,h-.012,skin,.025)
        for _y in (-3.146,-2.884):
            cyl('Refrigerator / handle boss',(-4.130,_y,z+.095),.015,.045,tin,ry)
        pipe('Refrigerator / offset pull',[(-4.126,-3.164,z+.095),(-4.099,-3.124,z+.095),(-4.099,-2.903,z+.095),(-4.126,-2.868,z+.095)],.012,foil)
    for _i in range(12):
        rect('Refrigerator / toe breath slot',-4.174,-3.204+_i*.037,.054,.018,.026,.012,ink,.003)
    for i,(y,s) in enumerate([(-5.018,.855),(-4.178,.803),(-3.496,.553)]):
        rect('Base cabinet / fitted rear board',-4.749,y,.470,.042,s-.009,.680,oak,.010)
        rect('Base cabinet / full bottom shelf',-4.475,y,.123,.590,s-.013,.036,dark,.008)
        for yc in (y-s*.475,y+s*.475):
            rect('Base cabinet / separated carcass sides',-4.475,yc,.432,.582,.026,.701,oak,.010)
        rect('Base cabinet / recessed plinth',-4.448,y,.052,.50,s-.020,.102,dark,.006)
        for k in (-1,1):
            yy=y+k*s*.246
            for z,h,m in ((.357,.559,oak),(.704,.122,veneer)):
                rect('Offset drawer or shaker panel',-4.161,yy,z,.037,s*.47,h,m,.015)
                rect('Beveled inset border dark',-4.139,yy,z,.005,s*.365,h*.72,edge,.004)
                rect('Recessed laminate infill',-4.135,yy,z,.007,s*.340,h*.66,m,.006)
                xx=-4.112
                pipe('Cabinet bent wire pull',[(xx-.019,yy-.069,z+h*.30),(xx+.006,yy-.060,z+h*.30),(xx+.006,yy+.058,z+h*.30),(xx-.019,yy+.068,z+h*.30)],.008,foil)
    # Split counter physically forms a recess rather than covering a sink.
    rect('Sink counter / southern heater top',-4.449,-4.951,.836,.643,.976,.058,tin,.012)
    rect('Sink counter / north drain plate',-4.450,-3.509,.836,.646,.574,.058,tin,.012)
    yy=-4.114
    for x in (-4.731,-4.164):
        rect('Sink counter / folded sink lip',x,yy,.835,.085,.706,.054,tin,.009)
    for x in (-4.705,-4.197):
        rect('Sink bowl / pressed side',x,yy,.779,.032,.636,.111,foil,.009)
    for y in (-4.418,-3.809):
        rect('Sink bowl / pressed end',-4.454,y,.782,.506,.028,.106,foil,.007)
    rect('Sink bowl / basin',-4.452,yy,.728,.524,.640,.022,tin,.023)
    cyl('Sink / punched drain',(-4.447,-4.168,.742),.034,.005,ink)
    for i in range(6):
        a=i*P/3; cyl('Sink / drain perforation',(-4.447+.021*math.sin(a),-4.168+.021*math.cos(a),.746),.0036,.003,foil,v=12)
    for i in range(9):rect('Drainboard / formed rib',-4.450,-3.749+.052*i,.867,.490,.012,.010,tin,.004)
    cyl('Mixer / chrome mounted body',(-4.737,-4.061,.888),.048,.069,tin)
    pipe('Mixer / downturned neck',[(-4.737,-4.061,.905),(-4.734,-4.062,1.09),(-4.703,-4.061,1.124),(-4.56,-4.061,1.124),(-4.535,-4.061,1.085)],.012,tin)
    cyl('Mixer / aerator',(-4.535,-4.061,1.081),.016,.019,foil)
    rect('Mixer / flat pulse handle',-4.702,-4.06,.906,.117,.025,.015,foil,.005)
    rect('Porcelain stove / two-ring deck',-4.456,-5.032,.892,.501,.565,.058,grate,.023)
    for y,r in ((-5.181,.112),(-4.945,.088)):
        cyl('Gas burner / enamel seat',(-4.465,y,.927),r,.018,bronze)
        cyl('Burner / perforated crown',(-4.465,y,.943),r*.62,.021,ink)
        for i in range(8):
            a=i*P/4; rr=r*.89
            B('Burner / split pan support',(-4.465+rr*math.cos(a),y+rr*math.sin(a),.95),(.049,.013,.022),bronze,.004,rot=(0,0,a))
    for y in (-5.182,-4.977):cyl('Stove / rotary ridged control',(-4.191,y,.895),.024,.035,rubber,ry)
    # Hand-thrown bowl rings use actual open sides rather than solid cylinders.
    def bowl(n,p,r,h,m):
        k=48
        prof=[(.40,.0),(.46,.04),(.55,.14),(.70,.33),(.84,.55),(.94,.77),(.995,.965),(.995,.990),(.980,1.),(.956,.979),(.945,.92),(.89,.73),(.78,.52),(.65,.34),(.52,.215),(.40,.175)]
        vs=[(p[0]+r*a*math.cos(i*P/24),p[1]+r*a*math.sin(i*P/24),p[2]+h*z) for a,z in prof for i in range(k)]
        fs=[tuple(reversed(range(k))),tuple(range((len(prof)-1)*k,len(prof)*k))]
        fs +=[(j*k+i,j*k+(i+1)%k,(j+1)*k+(i+1)%k,(j+1)*k+i) for i in range(k) for j in range(len(prof)-1)]
        o=c.mesh(n+' / continuous thrown and glazed walls',vs,fs,m)
        for q in list(o.data.polygons)[2:]:q.use_smooth=True
    cyl('Kettle / spun zinc body',(-4.468,-4.948,.985),.092,.09,foil)
    cyl('Kettle / domed lid',(-4.468,-4.948,1.04),.064,.026,tin)
    cyl('Kettle / insulated button',(-4.468,-4.948,1.062),.019,.020,ink)
    pipe('Kettle / raised handle',[(-4.548,-4.95,1.0),(-4.554,-4.95,1.126),(-4.48,-4.95,1.174),(-4.386,-4.95,1.108),(-4.386,-4.95,1.)],.010,ink)
    pipe('Kettle / tapered sprout',[(-4.47,-5.023,.984),(-4.467,-5.062,1.00),(-4.461,-5.105,1.045)],.018,tin)
    bowl('Blue rice bowl',(-4.414,-3.605,.873),.085,.052,blue)
    bowl('Rust porcelain bowl',(-4.375,-3.457,.873),.069,.049,red)
    rect('Chopping block / bamboo',-4.478,-4.569,.876,.427,.199,.026,veneer,.012)
    for x in (-4.607,-4.558,-4.507,-4.471):
        rect('Cutting board / inlay strip',x,-4.568,.891,.002,.175,.001,edge,.0004)
    rect('Dish towel / folded body',-4.701,-3.382,.873,.158,.219,.022,cloth,.013)
    for j in range(12):rect('Towel / folded warp',-4.764+j*.0115,-3.382,.886,.002,.186,.0016,moss,.0004)
    for y in [-5.525+j*.125 for j in range(18)]:
        for j in range(6):
            rect('Hand laid kitchenette backsplash',-4.797,y,.895+j*.105,.022,.122,.102,R.choice(clay),.003)
    rect('Hood / slim painted enclosure',-4.534,-5.064,1.651,.535,.650,.163,grate,.017)
    for i in range(16):rect('Hood / removable grease grille',-4.491,-5.357+i*.038,1.565,.349,.013,.013,ink,.003)
    for y in (-4.244,-3.630):
        rect('Cupboard / wall-hung plywood case',-4.622,y,1.85,.293,.577,.477,oak,.017)
        rect('Cupboard / separate door',-4.455,y,1.85,.055,.557,.451,veneer,.026)
        rect('Cupboard / flat inset',-4.425,y,1.85,.012,.461,.359,oak,.011)
        cyl('Cupboard brass pull',(-4.401,y+.162,1.735),.021,.031,bronze,ry)
    c.section('INTERIOR  |  32 Dining alcove / textiles, crockery, dated lived-in items')
    desk=(-2.530,-3.240)
    cyl('Rounded dining table / birch top',(*desk,.715),.444,.059,veneer)
    cyl('Rounded dining table / recessed apron',(*desk,.667),.369,.043,dark)
    for j in range(4):
        a=(j+.5)*P/2;u,v=math.cos(a),math.sin(a)
        pipe('Dining table / turned splayed leg',[(desk[0]+.275*u,desk[1]+.275*v,.670),(desk[0]+.324*u,desk[1]+.324*v,.052),(desk[0]+.325*u,desk[1]+.325*v,.012)],.028,oak)
    bowl('Dining / green tea cup',(-2.407,-3.202,.748),.051,.068,teal)
    pipe('Tea cup / rough thumb loop',[(-2.360,-3.205,.785),(-2.333,-3.205,.799),(-2.321,-3.205,.778),(-2.336,-3.205,.759),(-2.360,-3.205,.77)],.005,teal)
    cyl('Dining / cork tea mat',(-2.407,-3.202,.751),.076,.008,dark)
    rect('Dining / folded municipal notice leaf',-2.678,-3.317,.752,.189,.238,.004,paper,.001)
    for i in range(10):rect('Municipal notice / type rule',-2.681,-3.404+i*.013,.755,.078+(i%3)*.024,.0014,.0008,ink,.0003)
    for j in range(3):
        rect('Dining table / chopstick paper sleeve',-2.45+j*.013,-3.42,.751,.006,.175,.005,paper,.001)
    for x,y,s in [(-2.476,-2.835,1),(-2.542,-3.733,-1)]:
        rect('Compact dining chair / seat',x,y,.410,.392,.355,.052,oak,.032)
        rect('Compact dining chair / woven pad',x,y,.447,.325,.300,.043,cloth,.030)
        for k in [-1,1]:
            for q in [-1,1]:
                pipe('Dining chair / hardwood bent post',[(x+k*.151,y+q*.127,.397),(x+k*.162,y+q*.140,.017)],.020,oak)
            pipe('Dining chair / elongated back side',[(x+k*.150,y+s*.134,.364),(x+k*.148,y+s*.159,.685),(x+k*.147,y+s*.183,.823)],.020,oak)
        rect('Dining chair / curved horizontal backrest',x,y+s*.181,.782,.346,.046,.097,veneer,.024)
    rect('Upholstered bench / plinth case',-2.684,-5.269,.208,1.661,.558,.375,oak,.036)
    rect('Bench / unbleached cotton back pad',-2.680,-5.496,.523,1.575,.115,.447,cloth,.052)
    for i in range(3):
        x=-3.21+.524*i
        rect('Bench / individual stuffed seat',x,-5.230,.423,.510,.486,.105,moss,.047)
        rect('Bench / matching piped welt',x,-4.988,.418,.462,.009,.009,cloth,.004)
    rect('Bench / folded period magazine',-3.075,-5.194,.485,.212,.142,.024,paper,.009)
    for j in range(6):rect('Bench / periodical print dash',-3.071,-5.244+j*.018,.499,.140-((j%3)*.024),.0018,.0014,red,.0003)
    for z in (1.49,1.75):
        rect('Narrow display shelf / alder',-2.610,-5.539,z,.801,.174,.037,oak,.007)
        for x in (-2.929,-2.279):rect('Display shelf / angled mount',x,-5.552,z-.070,.037,.110,.114,dark,.005)
    for i,w in enumerate((.038,.024,.062,.041,.059)):
        rect('Paperbacks / lived-in shelf',-2.902+i*.058,-5.518,1.602,w,.106,.173-.012*(i%3),[ink,blue,red,paper,teal][i],.007)
    rect('Wall radio / brown bakelite case',-2.365,-5.530,1.899,.276,.129,.240,dark,.016)
    rect('Wall radio / woven grille frame',-2.404,-5.459,1.889,.179,.015,.159,grate,.014)
    for i in range(12):rect('Wall radio / slotted grille',-2.404,-5.450,1.823+i*.012,.135,.003,.003,ink,.0006)
    cyl('Wall radio / tuning knob',(-2.276,-5.44,1.88),.025,.024,foil,rx)
    c.section('INTERIOR  |  33 Utility vestibule, washroom and laundry')
    rect('Utility / compacted tile bed',-3.08,-7.305,-.022,3.60,3.29,.024,grout,.005)
    sx=3.60/14;sy=3.29/13
    for i in range(14):
        for j in range(13):
            rect('Washroom / glazed squares and grout',-4.88+(i+.5)*sx,-8.95+(j+.5)*sy,-.008,sx-.0033,sy-.0033,.016,R.choice(whites),.0015)
    rect('Utility south lining',-3.08,-8.912,1.29,3.60,.076,2.58,wall,.005)
    rect('Utility west lining',-4.841,-7.305,1.29,.078,3.214,2.58,wall,.005)
    rect('Utility ceiling / gypsum with return',-3.08,-7.305,2.555,3.60,3.29,.050,wall,.005)
    # Bath privacy divider, centered separate door opening y=-7.72 across 0.88 m.
    for a,b in ((-8.95,-8.182),(-7.28,-5.65)):
        rect('Washroom / acoustic partition',-3.333,(a+b)/2,1.29,.090,b-a,2.58,warmplaster,.005)
    rect('Washroom / raised lintel',-3.333,-7.731,2.308,.090,.904,.544,warmplaster,.005)
    for y in (-8.182,-7.28):rect('Washroom / sealed jamb',-3.333,y,1.018,.120,.027,2.035,edge,.004)
    rect('Washroom / limed threshold',-3.333,-7.731,.006,.183,.875,.012,edge,.003)
    # Vertical wet-zone small squares with recessed mortar; functional raised bath pan.
    for j in range(13):
        for k in range(13):
            rect('Bath / glaze along west',-4.792,-8.864+j*.148,.088+k*.147,.024,.145,.143,R.choice(clay),.0024)
    for y in (-8.803,-8.117):
        rect('Bath / molded skirt and return',-4.151,y,.263,1.162,.071,.506,eggshell,.028)
    for x in (-4.696,-3.608):
        rect('Bath / molded skirt ends',x,-8.462,.263,.067,.655,.506,eggshell,.023)
    # Cut-away shape of actual tub rather than single sealed lid: separate side walls.
    for y in (-8.802,-8.117):
        rect('Bath / rounded rolled rim',-4.156,y,.535,1.144,.084,.073,eggshell,.029)
    for x in (-4.690,-3.625):
        rect('Bath / end return to rim',x,-8.463,.535,.081,.68,.074,eggshell,.027)
    # Upper bowl is recessed from rim with bottom safe-for-bath height.
    rect('Bath / drainage well bottom',-4.156,-8.456,.161,1.098,.659,.038,clay[2],.018)
    cyl('Bath / floor drain',(-3.761,-8.56,.185),.033,.005,foil)
    cyl('Bath / spout stem',(-4.668,-8.612,.581),.025,.098,tin)
    pipe('Bath / hook spigot',[(-4.667,-8.61,.61),(-4.664,-8.61,.706),(-4.58,-8.61,.706),(-4.542,-8.61,.675)],.012,tin)
    pipe('Bath / live shower feed',[(-4.757,-8.643,.688),(-4.731,-8.643,.81),(-4.741,-8.641,1.62),(-4.652,-8.643,1.698)],.010,tin)
    cyl('Bath / shower head',(-4.64,-8.643,1.67),.042,.041,foil,ry)
    cyl('Bath / wooden wash bucket',(-4.386,-7.936,.078),.125,.15,veneer)
    cyl('Bath / two wet rails',(-4.386,-7.936,.111),.129,.017,foil)
    rect('Utility / laundry machine body',-4.461,-6.249,.453,.679,.685,.892,skin,.035)
    rect('Utility / split top-loading enamel',-4.459,-6.249,.906,.632,.639,.048,eggshell,.036)
    rect('Utility / smoked hatch insert',-4.459,-6.189,.934,.571,.472,.021,glass,.049)
    rect('Utility / raised control fascia',-4.463,-5.980,.939,.567,.098,.038,teal,.015)
    for j in range(11):cyl('Washing / period membrane key',(-4.696+.044*j,-5.983,.962),.008,.007,paper,v=16)
    cyl('Washing / stepped dial',(-4.272,-5.983,.965),.028,.019,skin)
    pipe('Laundry / fixed water feed',[(-4.797,-5.996,1.12),(-4.728,-5.996,1.079),(-4.720,-5.942,1.01),(-4.728,-6.033,.907)],.010,rubber)
    rect('Laundry / wet zone storage case',-2.752,-5.875,.446,1.008,.393,.875,oak,.024)
    rect('Laundry / washstand folded laminate',-2.755,-5.905,.919,1.039,.484,.071,skin,.025)
    bowl('Laundry / hand basin',(-2.777,-5.934,.952),.185,.132,eggshell)
    pipe('Laundry / narrow tap',[(-2.776,-5.762,.949),(-2.774,-5.761,1.119),(-2.774,-5.821,1.152),(-2.774,-5.869,1.115)],.012,tin)
    for x in (-3.018,-2.523):
        rect('Laundry / under-vanity door',x,-6.084,.486,.458,.029,.692,veneer,.018)
        cyl('Laundry / round vanity hardware',(x+.142,-6.11,.672),.018,.025,foil,rx)
    rect('Laundry / pull-down tiny mirror backing',-2.759,-5.694,1.592,.682,.045,.602,edge,.029)
    rect('Laundry / oxidized silver mirror face',-2.759,-5.722,1.592,.631,.012,.553,glass,.007)
    for i in range(6):rect('Laundry / counter storage folded washcloth',-2.475,-5.894,.962+i*.015,.145,.166,.016,[cloth,moss,paper][i%3],.007)
    for i in range(3):
        rect('Storage / offset veneered shelving',-1.960,-8.650,.412+i*.462,.691,.529,.029,oak,.012)
    for x in (-2.307,-1.606):rect('Storage / load-bearing sides',x,-8.650,.849,.035,.506,1.69,oak,.009)
    for i in range(6):
        v=i/6.;rect('Storage / contained carton',-2.17+.114*(i%4),-8.655,.503+.461*(i//4),.102,.340,.153,[paper,edge,teal,skin,red,moss][i],.009)
    for i,(x,y) in enumerate([(-1.83,-8.09),(-1.67,-8.045)]):
        rect('Vestibule / grounded house slipper sole',x,y,.016,.097,.231,.021,rubber,.013)
        rect('Vestibule / slipper cloth upper',x,y+.055,.044,.091,.114,.045,blue,.025)
    # Everyday printed and stamped lettering stays editable Blender text.
    c.label('Laundry / shallow molded brand','NATIONAL',(-4.120,-6.205,.784),.038,ink,'+X')
    c.label('Fridge / silk screened logo','MATSUSHITA',(-4.134,-2.977,1.12),.024,ink,'+X')
    c.label('Vent / stamped fan dial','LOW     HIGH',(-4.263,-4.996,1.654),.019,eggshell,'+X')
    rect('Gas cooker / separate enamel manual card',-3.684,-5.582,1.589,.407,.012,.238,paper,.004)
    c.label('Gas caution / printed 1997 fascia','GAS  /  1997',(-3.684,-5.575,1.652),.033,ink,'+Y')
    for j in range(5):
        rect('Gas caution / typographic rules',-3.692,-5.574,1.609-.024*j,.307-j%3*.027,.0015,.003,edge,.0004)
    for x,y in [(-1.535,-5.579),(-2.289,-8.862)]:
        rect('Switch / screw-mounted cream escutcheon',x,y,1.183,.082,.022,.133,skin,.008)
        rect('Switch / Bakelite toggle',x,y+.013,1.183,.029,.015,.045,teal,.005)
    for y in (-4.170,-3.955):
        cyl('Utensil rail / fastened end',(-4.769,y,1.441),.020,.040,foil,ry)
    pipe('Utensil rail / chrome',[(-4.758,-4.190,1.441),(-4.741,-4.177,1.441),(-4.741,-3.949,1.441),(-4.758,-3.937,1.441)],.008,tin)
    for y,h in [(-4.163,.226),(-4.065,.186),(-3.986,.243)]:
        pipe('Utensils / looped hanger and shaft',[(-4.739,y,1.433),(-4.714,y-.003,1.430),(-4.713,y+.008,1.385),(-4.721,y+.014,1.433-h)],.005,foil)
        cyl('Utensils / small hook handles',(-4.719,y+.014,1.417-h),.027,.013,foil,ry)
    rect('Bath / shampoo inset shelf',-4.736,-8.697,1.161,.134,.340,.036,eggshell,.019)
    for y,r,h,m in [(-8.803,.025,.162,teal),(-8.712,.029,.113,blue),(-8.619,.038,.087,skin)]:
        cyl('Bath / shampoo and soap bottle',(-4.728,y,1.181+h*.5),r,h,m)
        cyl('Bath / individually molded bottle cap',(-4.728,y,1.182+h),r*.63,.019,foil)
    pipe('Bath / mounted cotton towel rail',[(-3.417,-8.584,1.109),(-3.479,-8.578,1.107),(-3.479,-8.330,1.107),(-3.419,-8.325,1.109)],.010,tin)
    rect('Bath / hanging folded cotton towel',-3.479,-8.455,.980,.047,.216,.259,cloth,.015)
    c.section('INTERIOR  |  34 Small locally motivated room practicals')
    rect('Kitchen / hanging oblong phosphor fixture',-3.075,-4.112,2.466,1.097,.142,.100,skin,.019)
    rect('Kitchen / fluorescent opal diffuser',-3.075,-4.112,2.407,1.044,.119,.032,c.glow('Rooms | warm opal phosphor','f2dcb4',1.7),.014)
    rect('Utility / clouded glass ceiling lamp',-2.831,-7.055,2.461,.502,.194,.096,skin,.028)
    rect('Utility / white blue diffuser',-2.831,-7.055,2.403,.464,.148,.022,c.glow('Rooms | cool opal phosphor','dbe5fa',1.6),.010)
    A('Kitchen / warm-aged hanging fluorescent',(-3.074,-4.108,2.387),(-2.979,-4.180,.595),.84,21.0,'f7d4a5',.15)
    A('Kitchen / under hood practical',(-4.399,-5.062,1.534),(-4.452,-5.061,.841),.47,4.2,'ffe0a1',.12)
    A('Kitchen / fine warm bounced cabinetry',(-3.350,-3.261,1.87),(-4.508,-3.932,.994),.65,4.1,'e6cbb4',.32)
    A('Utility / cool frosted ceiling',(-2.832,-7.045,2.397),(-2.725,-6.742,.505),.485,25.5,'cedafb',.18)
    A('Utility / soft reflected floor and plaster',(-2.275,-7.570,2.24),(-3.153,-7.988,.716),.40,5.4,'e8dfc8',.19)
    # Slim period fixture above the cabinet. Lens glows; downlight is aimed to miss the doorway.
    rect('Vanity / frosted lamp metal backplate',-2.760,-5.701,1.980,.476,.085,.086,skin,.016)
    rect('Vanity / illuminated opal strip',-2.760,-5.751,1.973,.425,.032,.053,c.glow('Rooms | warm vanity phosphor','f2d8b8',1.55),.012)
    A('Vanity / small localized basin pool',(-2.758,-5.845,1.928),(-2.765,-5.969,1.017),.416,10.0,'e5d8bd',.113)
    A('Bath / backwash against wet ceramics',(-4.16,-7.520,2.383),(-4.399,-8.256,.61),.37,9.4,'d7d7b5',.235)
    return {'program':'Kitchenette and dining, laundry with private bath and entry storage','east_clear':['-4.75…-3.80','-7.90…-6.90'],'entry_routes':[[(-1.28,-4.275),(-2.28,-4.275),(-3.57,-4.289)],[(-1.28,-7.40),(-2.13,-7.44),(-2.76,-7.66),(-3.32,-7.72),(-3.90,-7.73)]],'no_external_textures':True}
