from math import pi
from mathutils import Vector
from shell import textured
G=-3.10
R=3.1/18
GO=.272
S=-6.17
N=S+8*GO
TURN=-1.55
def apply(c):
 c.section('D03  •  Switchback | faced concrete, treads and stair rails')
 concrete=textured(c.mat('stair grey cement and worn aggregates','72716a',.88),[(.2,'535852'),(.47,'6c7169'),(.79,'86877e')],22,(1,1,1),.004)
 tread=textured(c.mat('stair skid surface / jade cement wash','777d71',.85),[(.21,'626c64'),(.54,'777d71'),(.78,'92958a')],39,(.84,1,.79),.0066)
 nosing=c.mat('stair nosing / pale zinc','93978d',.55,.19)
 rubber=c.mat('stair / traction graphite bands','343c3c',.83)
 steel=textured(c.mat('painted stair baluster charcoal green','434946',.70,.19),[(.25,'35463f'),(.53,'48534e'),(.79,'54625a')],5.2,(2.1,2.1,.6),.002)
 wood=textured(c.mat('oil rubbed ash rail','86694c',.59),[(.2,'4d4237'),(.47,'8b6d51'),(.82,'9b8165')],4.5,(17,1.1,2),.003)
 def slab(n,a,b,y0,y1,lo,hi,m):
  return c.box(n,((a+b)/2,(y0+y1)/2,(lo+hi)/2),(b-a,y1-y0,hi-lo),m,.003)
 for n,x1,x2,y0,d,base in [('Lower stair flight',1.09,2.052,S,1,G),('Upper stair flight',-.115,.948,N,-1,TURN)]:
  pp=[(0,0)]
  for j in range(8):
   pp.extend([(j*GO,(j+1)*R),((j+1)*GO,(j+1)*R)])
  pp.extend([(8*GO,8*R-.145),(0,-.155)])
  m=len(pp);v=[(x,y0+d*y,base+z) for x in [x1,x2] for y,z in pp]
  f=[tuple(range(m)),tuple(reversed(range(m,2*m)))]+[(i,(i+1)%m,(i+1)%m+m,i+m) for i in range(m)]
  if d<0:f=[tuple(reversed(q)) for q in f]
  c.mesh(n+' / monolithic sloped underside',v,f,concrete,bevel=.003)
  for j in range(8):
   a=y0+d*(j*GO+.007);b=y0+d*((j+1)*GO-.004);z=base+(j+1)*R
   slab(n+f' / stone finish {j+1:02}',x1+.007,x2-.007,min(a,b),max(a,b),z-.003,z+.006,tread)
   cap=y0+d*(j*GO+.012)
   c.box(n+f' / profile nosing {j+1:02}',((x1+x2)/2,cap,z+.003),(x2-x1-.024,.031,.015),nosing,.002)
   for k in range(2):
    c.box(n+f' / tread rubber band {j+1:02}.{k}',((x1+x2)/2,cap+d*(.002+k*.009),z+.011),(x2-x1-.034,.005,.0034),rubber,.001)
  # stamped flight number on the side riser at the top and bottom.
  for j in [0,7]:
   y=y0+d*j*GO-d*.001
   c.label(n+' / black stair number',str(j+1),((x1+x2)/2,y,base+(j+.55)*R),.023,rubber,face='-Y' if d>0 else '+Y')
 slab('Landing | suspended monolithic deck',-.115,2.052,N,-2.704,TURN-.212,TURN-.009,concrete)
 slab('Landing | textured cement finish',-.107,2.046,N+.003,-2.708,TURN-.01,TURN,tread)
 c.box('Landing / north fire wall',(1.00,-2.729,-1.487),(2.219,.089,2.99),concrete,.003)
 plaster=textured(c.mat('Stair north enclosure / hand rolled biscuit','8e897c',.85),[(.2,'847f75'),(.5,'90897b'),(.8,'9b9587')],5.7,bump=.0038)
 c.box('Upper stair enclosure north / sealed landing headwall',(1.138,-2.727,1.275),(1.846,.094,2.547),plaster,.009)
 c.box('North stair / exposed cap separation',(1.126,-2.778,.005),(1.862,.020,.072),steel,.005)
 c.box('Stair headwall / wayfinding backplate',(1.151,-2.786,1.273),(.533,.026,.209),steel,.012)
 c.box('Stair headwall / ivory printed plate',(1.151,-2.804,1.273),(.490,.014,.165),nosing,.005)
 c.label('Stair headwall / floor lettering','02 / LANDING',(1.151,-2.813,1.287),.048,rubber)
 c.label('Stair headwall / second line','01  EXIT',(1.151,-2.813,1.229),.030,rubber)
 for x in [.916,1.386]:
  c.cyl('Stair headwall / brushed fixing',(x,-2.812,1.32),.006,.008,steel,(pi/2,0,0),12)
 c.pipe('Stair headwall / surface electrical conduit',[(1.834,-2.789,2.544),(1.834,-2.789,1.858),(1.872,-2.789,1.827),(1.987,-2.789,1.827)],.012,steel,False)
 c.box('Stair headwall / equipment backplate',(1.989,-2.79,1.827),(.109,.031,.084),steel,.006)
 # Round metal posts are bolted to the structure with raised base plates and caps.
 def post(n,x,y,z,h):
  c.box(n+' / base plate',(x,y,z+.008),(.096,.082,.018),steel,.004)
  c.cyl(n+' / steel spindle',(x,y,z+h/2),.018,h,steel,verts=18,bevel=.002)
  for dx in [-.027,.027]:
   c.cyl(n+' / bolt',(x+dx,y,z+.021),.008,.017,nosing,verts=6,bevel=.001)
 def runrail(n,x,y0,d,base,h=.914,woodcap=True):
  for j in (0,3,6,8):
   y=y0+d*(j*GO+(.053 if j<8 else .058))
   z=base+min(j+1,9)*R
   post(n+f' / socket {j}',x,y,z,h)
  for j in range(8):
   y=y0+d*(j*GO+.19);z=base+(j+1)*R
   c.cyl(n+' / slender guard spindle',(x,y,z+.419),.010,.82,steel,verts=10,bevel=.0016)
  a=(x,y0-d*.074,base+R+h-.022);b=(x,y0+d*(8*GO+.117),base+9*R+h+.017)
  c.bar(n+' / continuous handrail',a,b,.032 if woodcap else .026,wood if woodcap else steel,24)
  for frac in (.29,.63):
   aa=(a[0],a[1],a[2]-h*frac);bb=(b[0],b[1],b[2]-h*frac)
   c.bar(n+' / braced infill rail',aa,bb,.013,steel,14)
 runrail('Upper rail / center',.919,N,-1,TURN)
 runrail('Lower rail / center',1.111,S,1,G)
 # Wall-mounted east rail on the lower run keeps the side opening clear and reliable at eye height.
 z1=G+R+.879; z2=TURN+.899
 c.bar('Lower east rail / oak palm piece',(1.993,S-.21,z1),(1.993,N+.29,z2),.031,wood,24)
 for j in [0,2,5,8]:
  y=S+j*GO+.068;z=z1+(z2-z1)*(j/8)-.022
  c.bar('Lower east rail / bracket anchor',(1.999,y,z),(2.047,y,z-.074),.011,steel,16)
  c.cyl('Lower east rail / wall plate',(2.050,y,z-.074),.031,.014,steel,(0,pi/2,0),20)
 # Hall-side guard from upper level, plus mid-turn protected inside and underflight boundaries.
 for j in range(15):
  y=-6.111+j*.237
  post('Upper hall well rail',-.080,y,0,1.045)
 for z in [.22,.65,1.045]:
  c.bar('Upper hall / well edge rail',(-.08,-6.14,z),(-.08,-2.737,z),.028 if z>1 else .014,wood if z>1 else steel,20)
 for j in range(5):
  y=N+.061+j*.229
  post('Shared landing west fall guard',-.085,y,TURN,.982)
 for z in [.22,.59,.97]:
  c.bar('Landing west handrail',(-.085,N+.034,TURN+z),(-.085,-2.794,TURN+z),.021,steel)
 # Utility cage closes the low underflight rather than advertises a walkable but head-clipping space.
 cage=c.mat('stair cage / oxidised gray-green enamel','484f46',.78,.16)
 c.box('Underflight / steel service panel',(.421,-6.007,-2.329),(1.01,.075,1.49),cage,.013)
 c.box('Underflight / left jamb',(-.105,-6.032,-2.307),(.072,.083,1.58),steel,.003)
 for j in range(7):
  c.box('Underflight / stamped air slot',(.423,-6.049,-1.868-j*.044),(.677,.023,.018),rubber,.004)
 c.box('Underflight / tag backing',(.421,-6.05,-2.535),(.293,.023,.131),steel,.005)
 c.label('Underflight / tag','SERVICE',(.42,-6.064,-2.535),.037,nosing)
 c.cyl('Utility latch plate',(.787,-6.061,-2.287),.033,.022,nosing,(pi/2,0,0),20)
 # Carefully fitted sliding-gate intermediate rails, broad flat landing edge and wall protection.
 c.box('Watch the step / upper protection plate',(.424,-6.181,-.066),(1.066,.035,.082),nosing,.002)
 c.box('Watch the step / lower protection plate',(1.563,-6.184,G+.009),(.948,.033,.014),nosing,.002)
 c.section('D04  •  Stair light fixtures | shared late-night lamps')
 bright=c.glow('ribbed cream opal stair luminaires','fee1b3',2.65);rim=c.mat('stair light bases / old bronze plastic','6c6254',.61)
 for x,y,z,t in [(1.72,-5.19,2.521,(.38,-5.11,.37)),(.47,-6.76,2.516,(.42,-6.41,.18)),(1.91,-2.86,.428,(.41,-3.70,-1.57)),(1.85,-6.03,-.341,(1.59,-6.36,-2.8))]:
  if z>.6:
   c.box('Stair ceiling / anodised backplate',(x,y,z+.017),(.267,.653,.051),rim,.013)
   c.box('Stair ceiling / opaline diffuser',(x,y,z-.022),(.219,.589,.047),bright,.029)
   for j in range(8):
    c.box('Stair ceiling / satin diffuser ladder',(x,y+(j-3.5)*.069,z-.048),(.198,.005,.005),rim,.0015)
   c.area('Stair ceiling local soft source',(x,y,z-.067),t,.53,11.8,'ffe0ae',.25)
  else:
   yy=-2.794 if y>-3 else y
   if y>-3:
    c.box('Landing opal utility sconce',(x,yy,z),(.217,.085,.306),rim,.018)
    c.box('Landing opal utility lens',(x,yy-.051,z+.015),(.173,.058,.238),bright,.039)
   c.area('Lower rail / diffuse light pool',(x,yy-.086,z),t,.26,8.3,'eddbbe',.17)
 return dict(rise=R,go=GO,flight_rises=9,turn_height=TURN)
