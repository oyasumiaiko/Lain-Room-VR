from math import pi
from mathutils import Vector

XW,XE=-5.,2.216
YS,YN=-9.2,2.574
G=-3.10
def textured(m,colors,scale,stretch=(1,1,1),bump=.009):
 nt=m.node_tree;n=nt.nodes;l=nt.links.new
 tc=n.new('ShaderNodeTexCoord')
 v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY';l(tc.outputs['Object'],v.inputs[0]);v.inputs[1].default_value=stretch
 t=n.new('ShaderNodeTexNoise');t.inputs['Scale'].default_value=scale;t.inputs['Detail'].default_value=2.2
 l(v.outputs[0],t.inputs[0])
 r=n.new('ShaderNodeValToRGB');l(t.outputs['Fac'],r.inputs[0])
 from core import color
 for i,(pos,shade) in enumerate(colors):
  el=r.color_ramp.elements[i] if i<2 else r.color_ramp.elements.new(pos);el.position=pos;el.color=(*color(shade),1)
 p=n.get('Principled BSDF');l(r.outputs[0],p.inputs['Base Color'])
 f=n.new('ShaderNodeTexNoise');f.inputs['Scale'].default_value=122.;l(tc.outputs['Object'],f.inputs[0])
 b=n.new('ShaderNodeBump');b.inputs['Strength'].default_value=.27;b.inputs['Distance'].default_value=bump;l(f.outputs['Fac'],b.inputs['Height']);l(b.outputs[0],p.inputs['Normal'])
 return m
def sections(c,label,axis,at,start,end,zbase,ztop,t,holes,mat):
 # All solids meet on hidden side faces; visible patches have one skin.
 br=sorted({start,end,*[y for a,b,_,_ in holes for y in (a,b) if start<y<end]})
 for i,(a,b) in enumerate(zip(br,br[1:])):
  bands=[(zbase,ztop)]
  for y,w,lo,hi in holes:
   if y<(a+b)/2<w:
    nxt=[]
    for l,h in bands:
     if lo>=h or hi<=l:nxt.append((l,h))
     else:
      if l<lo:nxt.append((l,lo))
      if h>hi:nxt.append((hi,h))
    bands=nxt
  for j,(l,h) in enumerate(bands):
   if b-a<.0001 or h-l<.0001:continue
   pos=(at,(a+b)/2,(l+h)/2) if axis=='X' else ((a+b)/2,at,(l+h)/2)
   sz=(t,b-a,h-l) if axis=='X' else (b-a,t,h-l)
   c.box(f'{label} / segment {i:02}.{j}',pos,sz,mat,0)
def apply(c):
 c.section('D01  •  Structure | concrete, plaster and building envelope')
 paint=textured(c.mat('chalk mineral over wood lath','a59b8c',.89),[(.23,'998f84'),(.52,'a69e90'),(.79,'aea699')],6.4,bump=.0023)
 low=textured(c.mat('hall wall / warm off-white stipple','aaa293',.85),[(.24,'9e9587'),(.52,'a89f91'),(.82,'b0a79a')],5.8,bump=.0042)
 ext=textured(c.mat('aluminum ochre-grey cladding','777875',.70),[(.25,'676968'),(.52,'797b78'),(.8,'878882')],3.2,(.4,.32,6),.005)
 shadow=c.mat('sealant / recessed cladding joints','494b4c',.86)
 con=textured(c.mat('mottled cast stair core','6e6d65',.92),[(.26,'595b56'),(.53,'73736c'),(.77,'828075')],8,bump=.006)
 roof=c.mat('tar membrane / graphite slate','31383d',.85)
 frame=c.mat('blue grey anodized door casing','444f51',.58,.29)
 glass=c.mat('private glass / wired grey green','57716c',.30)
 p=glass.node_tree.nodes.get('Principled BSDF');p.inputs['Transmission Weight'].default_value=.34;p.inputs['IOR'].default_value=1.46
 sill=c.mat('pale aggregate sills','88877e',.73)
 timber=textured(c.mat('variegated stained ash wall base','615248',.66),[(.23,'453f37'),(.50,'665747'),(.76,'756651')],4,(3,8,.67),.0025)
 vinyl=textured(c.mat('fine streak upper corridor resilient floor','756d61',.74),[(.24,'596366'),(.49,'787268'),(.8,'8b7f6a')],4.7,(12,1.1,2),.006)
 terrazzo=textured(c.mat('green charcoal lobby aggregate','656c64',.86),[(.18,'444f4c'),(.43,'646961'),(.79,'999083')],41,bump=.008)
 def slab(n,x0,x1,y0,y1,lo,hi,mat):
  return c.box(n,((x0+x1)/2,(y0+y1)/2,(lo+hi)/2),(x1-x0,y1-y0,hi-lo),mat,0)
 # Stacked volume independent of the original bedroom, whose original slab remains unaltered.
 slab('Ground slab',XW,XE,YS,YN,-3.36,-3.115,con)
 slab('Ground finish',-4.92,2.208,-9.10,2.48,-3.115,-3.10,terrazzo)
 slab('Upper deck / corridor and rooms',XW,-.115,YS,-2.444,-.232,-.008,con)
 slab('Upper deck / south landing',-.115,XE,YS,-6.17,-.232,-.008,con)
 slab('Upper deck / north rim',-.115,XE,-2.70,-2.444,-.232,-.008,con)
 slab('Upper corridor flooring',-1.284,-.115,-9.11,-2.444,-.008,0,vinyl)
 slab('Upper landing flooring',-.115,2.105,-9.11,-6.17,-.008,0,vinyl)
 slab('Upper north landing finish',-.115,2.105,-2.70,-2.444,-.008,0,vinyl)
 slab('West terrace deck above storage',XW,-2.214,-2.444,YN,-.20,.047,con)
 slab('West terrace membrane',-4.933,-2.230,-2.414,2.510,.047,.056,roof)
 slab('Bedroom floor protective underdeck, below original',-2.214,XE,-2.444,YN,-.23,-.115,con)
 slab('Primary roof / apartment',XW,XE,YS,-2.444,2.575,2.785,con)
 finish=textured(c.mat('warm mineral plaster lining overhead','aba599',.89),[(.2,'9e988e'),(.5,'aaa499'),(.8,'b2aca0')],7.4,bump=.0018)
 slab('Upper hallway quiet lined ceiling',-1.281,2.052,-9.034,-2.444,2.543,2.575,finish)
 slab('Primary roof sheet / gravel cement',-5.04,2.255,-9.242,-2.444,2.785,2.821,roof)
 slab('Bedroom roof cap over existing ceiling',-2.214,XE,-2.444,YN,2.641,2.821,con)
 # Structural boundaries and stair windows. Original east bedroom finish and entire window are not covered.
 upperholes=[(-5.51,-4.55,.58,2.12)]
 lowerholes=[(-7.73,-6.57,-3.10,-.96),(-5.51,-4.55,-2.63,-1.20),(-1.35,-.24,-2.44,-1.45)]
 sections(c,'East / upper cladding','X',2.151,YS,-2.444,-.008,2.575,.130,upperholes,ext)
 sections(c,'East / lower shell','X',2.151,YS,YN,G,-.008,.130,lowerholes,ext)
 sections(c,'West / upper shell','X',-4.937,YS,-2.444,-.008,2.575,.126,[],ext)
 sections(c,'West / lower shell','X',-4.937,YS,YN,G,-.008,.126,[],ext)
 sections(c,'South elevation','Y',-9.135,-4.87,2.086,G,2.575,.130,[(-4.12,-2.45,.81,2.113)],ext)
 sections(c,'North / ground elevation','Y',2.509,-4.87,2.086,G,-.008,.130,[],ext)
 sections(c,'West terrace guard slab','Y',2.524,-4.93,-2.214,.056,.87,.101,[],ext)
 sections(c,'West terrace guard wing','X',-4.95,-2.444,2.47,.056,.87,.101,[],ext)
 sections(c,'Bedroom blank west wall conceals west terrace','X',-2.157,-2.444,2.575,.056,2.635,.108,[],ext)
 # Separate thickness for the plaster side, leaving jambs free.
 sections(c,'Upper hall east inner lining','X',2.068,YS,-2.444,-.008,2.566,.032,upperholes,paint)
 sections(c,'Lower hall east inner lining','X',2.068,YS,YN,G,-.008,.032,lowerholes,low)
 sections(c,'Upper west rooms drywall','X',-4.861,YS,-2.444,-.008,2.575,.022,[],paint)
 sections(c,'Lower west rooms drywall','X',-4.861,YS,YN,G,-.008,.022,[],low)
 sections(c,'Upper south wall pale inside','Y',-9.052,-4.849,2.052,-.008,2.575,.030,[(-4.12,-2.45,.81,2.113)],paint)
 sections(c,'Lower south wall pale inside','Y',-9.052,-4.849,2.052,G,-.008,.030,[],low)
 sections(c,'Upper corridor private partition','X',-1.33,-9.036,-2.444,0,2.575,.10,[(-4.75,-3.80,0,2.073),(-7.90,-6.90,0,2.073)],paint)
 sections(c,'Ground service door wall','X',-1.397,-9.036,2.428,G,-.232,.100,[(-8.52,-7.54,G,-1.00)],low)
 sections(c,'Upper west room back wall','Y',-2.507,-4.85,-2.21,0,2.575,.125,[],paint)
 sections(c,'Lower unused passage closing wall','Y',1.29,-1.347,2.051,G,-.232,.134,[(.37,1.42,G,-.978)],low)
 # Skirting strips segmented at thresholds and carry deeply enough to hide contact with floor.
 for n,at,a,b,zz in [
  ('Hall / west oak',-1.269,-9.033,-7.901,0),('Hall / west oak centre',-1.269,-6.90,-4.752,0),('Hall / west oak north',-1.269,-3.80,-2.483,0),
  ('Lower / service skirting',-1.338,-7.54,1.192,G),('Lower / south west skirting',-1.338,-9.04,-8.52,G),
  ('Upper east skirting',2.047,-9.035,-6.177,0),('Lower east south skirting',2.047,-9.035,-7.732,G),('Lower east middle skirting',2.047,-6.568,1.20,G)]:
  c.box(n,(at,(a+b)/2,zz+.058),(.021,b-a,.113),timber,.004)
 # Frames, glazing and safety-wired details.
 c.section('D02  •  Envelope fittings | rail, windows, rain goods and soffit')
 def win_x(name,yy,zz):
  a,b=yy;l,h=zz;mid=(a+b)/2;mx=(l+h)/2
  for k,y in enumerate((a+.038,mid,b-.038)):
   c.box(name+f' | upright {k}',(2.138,y,mx),(.119,.066,h-l-.009),frame,.006)
  for k,z in enumerate((l+.035,h-.035)):
   c.box(name+f' | deep rail {k}',(2.138,mid,z),(.120,b-a-.009,.065),frame,.006)
  for k,(A,B) in enumerate(((a+.067,mid-.034),(mid+.034,b-.067))):
   c.box(name+f' | translucent glass {k}',(2.156,(A+B)/2,mx),(.011,B-A,h-l-.124),glass,.002)
  c.box(name+' | sill and drip lip',(2.157,mid,l-.019),(.233,b-a+.096,.047),sill,.006)
  for sign in [-1,1]:
   for k in range(2):
    y=mid+sign*(.12+k*.132)
    c.bar(name+' | internal retaining rod',(2.086,y,l+.103),(2.086,y,h-.103),.004,frame,10)
 for word,yy,zz in [('Upper stair window',(-5.51,-4.55),(.58,2.12)),('Lower stair window',(-5.51,-4.55),(-2.63,-1.20)),('Passage window',(-1.35,-.24),(-2.44,-1.45))]:
  win_x(word,yy,zz)
 def south_win():
  l,h=.81,2.113; a,b=-4.12,-2.45
  for x in [a+.035,(a+b)/2,b-.035]:
   c.box('Living room / south sash upright',(x,-9.121,(l+h)/2),(.061,.122,h-l-.002),frame,.004)
  for z in [l+.035,h-.035]:
   c.box('Living room / south sash rail',((a+b)/2,-9.121,z),(b-a-.009,.115,.065),frame,.004)
  for x in [-3.689,-2.88]:
   c.box('Living room / south privacy pane',(x,-9.139,(l+h)/2),(.75,.011,h-l-.119),glass,.002)
  c.box('South sash shoulder',((a+b)/2,-9.111,l-.017),(b-a+.08,.202,.048),sill,.0025)
 south_win()
 # Eave fascia lips are offset from actual plaster exterior, not shared surfaces.
 for n,at,start,end,z in [('South',-9.218,-5.05,2.253,2.763),('South terrace band',-2.45,-5.048,-2.22,.043)]:
  c.box(n+' / rain edge',((start+end)/2,at,z),(end-start,.041,.081),shadow,.005)
 c.box('East continuous drip edge',(2.232,(-9.2+YN)/2,2.803),(.046,YN-YS,.075),shadow,.005)
 c.box('North shadow drip',(-1.003,2.587,2.801),(6.51,.039,.078),shadow,.005)
 c.box('West roof metal drip',(-5.030,-5.821,2.807),(.039,6.77,.073),shadow,.005)
 # Thin selective seams sunk into the external body and sheet molding, never laid across apertures.
 for z in [-2.95,-2.72,-2.49,-2.26,-2.03,-1.80,-1.57,-1.34,-1.11,-.88,-.65,-.42,-.19,.12,.35,.58,.81,1.04,1.27,1.50,1.73,1.96,2.19,2.42]:
  end=-2.444 if z>=0 else YN
  brakes=([(a,b) for a,b,l,h in (upperholes if z>=0 else lowerholes) if l-.009<=z<=h+.009])
  yz=sorted({YS+.021,end-.018,*[a for q in brakes for a in q]})
  for a,b in zip(yz,yz[1:]):
   if not any(A<(a+b)/2<B for A,B in brakes):
    c.box('East siding / folded shadow bead',(2.2175,(a+b)/2,z),(.004,b-a-.003,.005),shadow,.0007)
 # Stylistic drainage and power infrastructure. Lit curb edge reads weathered without giant prop clutter.
 rust=c.mat('slate zinc rain goods','454d51',.64,.23)
 c.pipe('East downspout / bent offset',[(2.26,-8.94,2.775),(2.285,-8.94,2.62),(2.285,-8.94,-2.87),(2.315,-8.94,-3.07)],.046,rust,False)
 for z in [-2.34,-1.28,-.34,.65,1.62,2.51]:
  c.cyl('Downspout clamp',(2.285,-8.94,z),.053,.030,frame,verts=20)
  c.box('Downspout fixing tab',(2.24,-8.94,z),(.048,.096,.022),frame,.0025)
 for x in [-4.44,-2.74,.96]:
  c.pipe('South facade rain service line',[(x,-9.25,2.79),(x,-9.25,-2.87),(x+.09,-9.275,-3.04)],.034,rust,False)
 for x,y in [(-4.2,-8.06),(-3.69,-7.66)]:
  c.cyl('Roof small galvanized vent stack',(x,y,2.946),.093,.252,rust)
  c.cyl('Roof vent cap',(x,y,3.086),.124,.047,frame)
 # Entry upper transom, metal trim, slider latch jambs. Opening remains fully usable.
 a,b=-7.73,-6.57
 for y in (a-.024,b+.024):
  c.box('Main entry / painted steel jamb',(2.148,y,-2.024),(.246,.055,2.15),frame,.008)
  c.box('Main entry / gasket reveal',(2.038,y,-2.016),(.025,.024,2.118),shadow,.002)
 c.box('Main entry / lintel',(2.148,(a+b)/2,-.948),(.247,b-a+.073,.079),frame,.007)
 c.box('Entry sill cap',(2.17,(a+b)/2,-3.106),(.135,b-a+.025,.012),sill,.002)
 c.box('Entry canopy / concrete underside',(2.432,(a+b)/2,-.654),(.527,1.54,.12),con,.018)
 c.box('Entry canopy / drain edge',(2.685,(a+b)/2,-.639),(.025,1.61,.088),frame,.005)
 for y in [a-.1,b+.1]:
  c.bar('Entry canopy diagonal bracket',(2.218,y,-.92),(2.59,y,-.70),.018,frame,12)
 c.box('Entry light recessed cover',(2.442,(a+b)/2,-.719),(.128,.35,.018),c.glow('Muted milky hall fixture','ffdfac',2.2),.007)
 c.area('Live entrance canopy key',(2.46,(a+b)/2,-.753),(2.6,(a+b)/2,-2.7),.38,8.7,'ffdeae',.15)
 # Weathered vents and small rain cover near public route, no oversized signage.
 for y,z in [(-8.34,-2.31),(-7.98,.93),(-6.22,1.10),(-.38,-.65)]:
  c.box('Exterior louver / stamped dark insert',(2.223,y,z),(.023,.24,.21),shadow,.007)
  for k in range(5):
   c.box('Exterior louver / folded zinc blade',(2.241,y,z+(k-2)*.032),(.019,.224,.014),rust,.002)
  for dy in [-.105,.105]:c.cyl('Vent screw',(2.249,y+dy,z+.089),.005,.005,frame,(0,pi/2,0),12,.0006)
 return dict(main_entry=(-7.73,-6.57),height=2.14,exterior_wall_x=XE)
