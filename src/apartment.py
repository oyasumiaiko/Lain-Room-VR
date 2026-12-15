# 4.12 x 4.88 m clear; origin at the center of the finished floor.
W=2.06;D=2.44;H=2.54;Y0=-.07;Y1=2.136;Z0=1.016;Z1=2.277
section('01  •  Apartment | joinery & boards')
box('Underlayment',(0,0,-.034),(4.39,5.13,.039),darkwood,.002,grain=(1,1))
step=4.12/34
for k in range(34):
    x=-W+(k+.5)*step; y=-D
    for j in range(4):
        if y>=D:break
        y1=min(D,y+([.74,1.42,1.89,.32,1.08][k%5] if not j else rr(1.64,2.11)))
        if D-y1<.29:y1=D
        box('Oak • tongue and groove %02d'%k,(x,(y+y1)*.5,-.009),(step-.001,y1-y-.001,.018),pick(oak),.00072,grain=(1.48,2.18))
        y=y1
# Exterior shell has genuine openings for the window and entrance.
box('West  /  wall',(-W-.061,0,H/2),(.122,5.15,H),plaster,grain=(2.25,2.20))
box('North  /  recessed wall',(0,D+.067,H/2),(4.28,.134,H),plaster,grain=(2.21,2.13))
box('Ceiling',(0,0,H+.05),(4.46,5.18,.10),ceiling,grain=(2.4,2.4))
for i,(a,b,z1,z2) in enumerate([(-D,Y0,0,H),(Y1,D,0,H),(Y0,Y1,0,Z0),(Y0,Y1,Z1,H)]):
    box('Window embrasure  /  '+str(i),(W+.078,(a+b)/2,(z1+z2)/2),(.156,b-a,z2-z1),plaster,grain=(2.25,2.2,(a+b)/4.5,(z1+z2)/4.4))
for a,b,z1,z2 in [(-W,-.715,0,H),(.15,W,0,H),(-.715,.15,2.045,H)]:box('West hall return',((a+b)*.5,-D-.074,(z1+z2)*.5),(b-a,.148,z2-z1),wallpatina,grain=(2.,2.))
for sign in [-1,1]:
    box('Cap molding',(sign*(W-.013),0,H-.02),(.026,4.88,.04),trim,.003)
    box('Picture rail',(sign*(W-.017),0,H-.044),(.034,4.88,.009),paint,.003)
    box('Skirting',(sign*(W-.011),0,.04),(.022,4.88,.08),darkwood,.003,grain=(-.6,2.))
    box('Scotia',(sign*(W-.021),0,.012),(.013,4.88,.024),darkwood,.003,grain=(-.4,1.9))
    box('Cap molding',(0,sign*(D-.012),H-.020),(4.12,.024,.04),trim,.003)
    box('Picture rail',(0,sign*(D-.017),H-.044),(4.12,.034,.009),paint,.003)
for y,a,b in [(D,-W,W),(-D,-W,-.71),(-D,.15,W)]:
    box('Skirting',((a+b)/2,y-(.011 if y>0 else -.011),.04),(b-a,.022,.08),darkwood,.003,grain=(-.6,2.))
# Aluminum sash / continuous wooden ledge / drain channels.
sy=(Y0+Y1)*.5;wy=Y1-Y0;sz=(Z0+Z1)/2;hz=Z1-Z0
box('Deep painted sill',(2.034,sy,1.015),(.40,wy+.153,.046),trim,.007)
box('Nosing',(1.849,sy,.987),(.028,wy+.145,.029),paint,.004)
box('Apron',(2.041,sy,.949),(.044,wy+.055,.092),paint,.003)
for y in (Y0-.018,Y1+.018):
    box('Window casing',(2.047,y,sz),(.052,.059,hz+.068),trim,.004)
    box('Weather stop',(2.121,y,sz),(.143,.045,hz),paint,.002)
box('Window header',(2.045,sy,Z1+.013),(.069,wy+.093,.052),trim,.004)
for z in (Z0+.047,Z1-.026):
    box('Track',(2.129,sy,z),(.147,wy,.049),brushed,.002)
    for k in range(4):box('Track  /  lip',(2.073+k*.029,sy,z+(.026 if z<1.6 else -.026)),(.008,wy,.011),slate,.002)
# Only the glass is optically thin; no opaque blue billboard in the opening.
pane=mat('Window  /  smudged glazing','586a79',.14)
pn=pane.node_tree.nodes;pl=pane.node_tree.links.new
bs=pn['Principled BSDF'];trans=pn.new('ShaderNodeBsdfTransparent');trans.inputs[0].default_value=(.82,.92,1,1);trans.location=(310,300)
mix=pn.new('ShaderNodeMixShader');mix.location=(710,190);mix.inputs[0].default_value=.895
pl(bs.outputs[0],mix.inputs[1]);pl(trans.outputs[0],mix.inputs[2]);pl(mix.outputs[0],pn['Material Output'].inputs[0])
g=pn.new('ShaderNodeTexImage');g.image=img(P/'grime.png',True);g.location=(-315,220);rng=pn.new('ShaderNodeMapRange');rng.location=(14,217);rng.inputs[3].default_value=.04;rng.inputs[4].default_value=.46;pl(g.outputs[0],rng.inputs[0]);pl(rng.outputs[0],bs.inputs['Roughness'])
for k in (0,1):
    x=2.103+.047*k;ya=Y0+.025+(wy*.5-.031)*k;yb=sy+.007+(wy*.5-.033)*k
    for y in (ya,yb):
        box('Sash stile',(x,y,sz),(.043,.037,hz-.067),brushed,.002)
        box('Gasket',(x-.01,y+(.018 if y==ya else -.018),sz),(.018,.012,hz-.09),rubber,.002)
    for z in (Z0+.078,Z1-.061):box('Sash rail',(x,(ya+yb)/2,z),(.043,yb-ya,.043),brushed,.002)
    plate('Quiet glass',(x,(ya+yb)*.5,sz),(yb-ya-.024,hz-.11),pane,'-X')
    for y in (ya,yb):
        for z in (Z0+.12,Z1-.095):screw((x-.022,y,z),.0036,'-X')
box('Crescent fastener',(2.068,sy,1.507),(.019,.039,.104),nickel,.004)
cyl('Latch barrel',(2.054,sy,1.505),.021,.025,steel,'X',24,.002)
sweep('Window latch',[(2.052,sy,1.51),(2.019,sy-.005,1.525),(2.012,sy-.038,1.549),(2.019,sy-.066,1.548)],.008,brushed)
# Roller blind stowed above the casement.
cyl('Roller blind',(1.994,sy,2.324),.039,wy+.066,trim,'Y',36,.003)
for y in (Y0-.031,Y1+.031):
    box('Blind saddle',(2.022,y,2.324),(.083,.026,.102),paint,.005)
    cyl('Roller spindle',(1.99,y,2.324),.015,.032,slate,'Y',24,.003)
sweep('Pull cord',[(1.971,Y0-.014,2.31),(1.968,Y0-.017,1.835),(1.968,Y0-.019,1.672),(1.975,Y0-.028,1.65),(1.99,Y0-.029,1.672),(2.002,Y0-.019,1.89),(2.003,Y0-.015,2.308)],.0023,wire3,7,6)
# Sliding wardrobe fills the wall behind the original desk.
for k in range(4):
    x=-.848+(k+.5)*.689
    panel=paint if k in (0,3) else trim
    box('Folding wardrobe  /  recessed shadow',(x,2.404,1.161),(.683,.054,2.26),slate,.009)
    for sx in [-1,1]:box('Folding wardrobe  /  stile',(x+.314*sx,2.326,1.159),(.054,.074,2.264),panel,.003)
    for z,h in [(.093,.126),(1.052,.093),(2.217,.143)]:box('Folding wardrobe  /  rail',(x,2.326,z),(.588,.074,h),panel,.003)
    for z0,z1,n0 in [(.150,1.014,16),(1.097,2.15,20)]:
        for j in range(n0):
            z=z0+(j+.5)*(z1-z0)/n0
            box('Louver  /  angled slat',(x,2.344,z),(.588,.026,.057),panel,.0021,(deg(-31),0,0),2)
    for z in (.26,1.02,2.095):
        if k%2==1:cyl('Wardrobe  /  hinge',(x-.344,2.288,z),.006,.065,brass,n=12)
    sx=[1,-1,1,-1][k];cx=x+.278*sx
    cyl('Knob foot',(cx,2.281,1.05),.021,.027,brushed,'Y',24,.003)
    sphere('Porcelain handle',(cx,2.257,1.05),(.025,.021,.025),cream)
box('Transom',(.53,2.352,2.395),(2.87,.173,.21),plaster,.002,grain=(1.9,1.8))
for x in [-.871,1.938]:box('Closet lining',(x,2.35,1.17),(.055,.17,2.341),trim,.003)
# Entrance door with warm leakage from the hall; other side never open to infinity.
section('02  •  Entrance | threshold & switches')
for x in [-.738,.173]:box('Casing  /  ash',(x,-2.411,1.035),(.066,.083,2.07),darkwood,.004,grain=(.86,1.75))
box('Casing  /  lintel',(-.2825,-2.411,2.073),(.982,.083,.067),darkwood,.004,grain=(-.65,1.61))
box('Threshold',(-.2825,-2.448,-.001),(.87,.141,.014),brushed,.002)
box('Hall  /  bounce',(-.285,-2.912,1.16),(1.8,.040,2.41),plaster,.001,grain=(1.4,1.37))
box('Hall  /  low incandescent spill',(-.286,-2.54,.013),(.84,.032,.021),lumen,.003)
with group('Flush ash door',(-.2825,-2.436,1.027),pi):
    box('Door slab',(0,0,0),(.846,.051,2.015),lightwood,.004,grain=(1.42,2.026,.24,.5))
    for s in [-1,1]:
        box('Inset  /  vertical',(s*.359,-.027,0),(.009,.007,1.86),darkwood,.002,grain=(.62,2.03))
        box('Inset  /  rail',(0,-.027,s*.932),(.721,.007,.009),darkwood,.002,grain=(-.61,1.54))
    for h in [-.805,0,.805]:
        cyl('Radial hinge',(.424,-.023,h),.006,.093,brass,n=16,w=.001)
        box('Hinge leaf',(.402,-.027,h),(.035,.003,.093),brass,.0007)
        for j in [-1,1]:screw((.402,-.029,h+j*.026),.0032)
    for z in [-.113,-.027]:
        cyl('Door rose',(-.347,-.032,z),.028,.012,brushed,'Y',32,.003)
        cyl('Knob sleeve',(-.347,-.055,z),.013,.044,nickel,'Y',24,.002)
    sphere('Passage knob',(-.347,-.089,-.113),(.039,.033,.039),brushed)
    box('Privacy turn',(-.347,-.074,-.027),(.009,.017,.035),brass,.003)
def outlet(name,p,rot=0,switch=False):
    with group(name,p,rot):
        box('Recessed junction',(0,0,0),(.074,.016,.124),ash,.004)
        box('Ivory wall plate',(0,-.009,0),(.069,.006,.119),ivory,.003)
        for s in (-1,1):
            box('Toggle' if switch else 'Polarized socket',(0,-.015,.018*s),(.047,.011,.031),cream,.003,(-.12 if switch else .0,0,0))
            if not switch:
                for b in (-1,1):box('Contact slot',(.007*b,-.021,.018*s),(.0022,.002,.0082),void,.0004)
            screw((0,-.013,.049*s),.0032,slotted=True)
outlet('Hall light  /  tumbler',(.315,-2.435,1.214),pi,True)
outlet('Mains  /  desk',(1.899,2.264,.235))
outlet('Mains  /  bed',(2.052,-2.071,.34),-pi/2)
outlet('Mains  /  rack',(-2.054,-1.513,.272),pi/2)
# Plain ivory circular ceiling light with its shadow gap and starter.
cyl('Ceiling medallion',(.11,-.22,2.516),.26,.045,paint,n=64,w=.008)
cyl('Light fixture  /  reflector',(.11,-.22,2.489),.245,.035,trim,n=64,w=.006)
torus('Light fixture  /  rim',(.11,-.22,2.474),.234,.011,brushed,n=64)
sphere('Opal glass  /  switched off',(.11,-.22,2.48),(.225,.225,.054),ivory,n=48)
sweep('Switch pull',[(.305,-.22,2.47),(.301,-.219,2.325),(.301,-.218,2.177)],.0017,wire3,6,3)
cyl('Switch toggle',(.301,-.218,2.157),.006,.041,cream,w=.001)
