from math import pi
from shell import textured
from pathlib import Path
import bpy,random
def apply(c):
 c.section('D05  •  Upper approach | loose objects, fittings and electrical')
 curr=c.mat('dark chocolate lacquer','4b453d',.59,.12)
 brass=c.mat('hand rubbed zinc hall hardware','817b61',.53,.29)
 ins=c.mat('Hall sign ivory textured enamel','c0b69a',.72)
 ink=c.mat('Hall sign / black ink','323335',.73)
 warm=c.glow('warm fluorescent corridor diffuser','ffdeac',2.38)
 cool=c.glow('greenish blue bulkhead river glass','c9ddd5',1.48)
 velvet=textured(c.mat('hall dark rattan floor mat','544940',.91),[(.2,'403e39'),(.5,'655448'),(.8,'736654')],34,(1.4,1.2,1),.006)
 wood=textured(c.mat('worn cedar slats / latch case','7b6046',.64),[(.2,'4e463b'),(.52,'806449'),(.83,'9c7e58')],5,(3,6,.6),.004)
 font=None
 # Avoid external font resources, keep compact ASCII lettering as a faithful older wayfinding convention.
 for yy,lbl in [(-3.47,'202'),(-6.62,'UTILITY')]:
  c.box('Upper corridor unit plaque',(-1.271,yy,1.585),(.025,.205,.098),curr,.012)
  c.box('Upper corridor / plastic label insert',(-1.256,yy,1.585),(.008,.173,.069),ins,.008)
  c.label('Upper corridor / stencilled label',lbl,(-1.250,yy,1.584),.038,ink,face='+X')
  for z in [1.556,1.614]:
   for y in [yy-.080,yy+.080]:c.cyl('Unit sign pin',(-1.251,y,z),.004,.007,brass,(0,pi/2,0),12,.0005)
 for yy,detail in [(-3.58,'doorbell'),(-5.18,'stair rocker'),(-6.88,'hall rocker')]:
  c.box('Corridor '+detail+' / molded switch plate',(-1.264,yy,1.168),(.027,.070,.107),ins,.014)
  c.box('Corridor '+detail+' / rocker half',(-1.245,yy,1.166),(.021,.039,.050),curr,.005)
  for z in [1.131,1.204]:c.cyl('Fitted switch screw',(-1.246,yy,z),.0031,.0043,brass,(0,pi/2,0),10,.0003)
 # Mats are flat, edge-restrained, and not placed in the door's sweep.
 c.box('Flat corridor rug / textured coir field',(-.715,-4.307,.009),(.678,.582,.018),velvet,.008)
 for sign in [-1,1]:
  c.box('Coir woven bound edge',(-.715+sign*.332,-4.307,.013),(.012,.566,.014),curr,.0025)
  c.box('Coir woven bound edge',(-.715,-4.307+sign*.284,.013),(.648,.011,.014),curr,.0025)
 # Toggle notification board and a cedar strip below at hip height, held to plaster.
 c.box('Unit notices / stained cedar frame',(-1.259,-5.435,1.495),(.042,.58,.426),wood,.014)
 plank=c.mat('Notice backing / faded cork','968561',.93);paper=c.mat('Notice backing / fibrous paper','c6ba9e',.90)
 c.box('Unit notices / fibre pinboard',(-1.233,-5.435,1.495),(.021,.537,.382),plank,.005)
 for i,(y,z,width,height) in enumerate([(-5.549,1.545,.115,.166),(-5.367,1.55,.117,.145),(-5.455,1.420,.23,.075)]):
  c.box('Pinned paper / hand cut from community circular',(-1.219,y,z),(.0032,width,height),paper,.002)
  c.cyl('Brass drawing pin',(-1.216,y,z+height*.44),.006,.009,brass,(0,pi/2,0),12,.0007)
  c.label('Printed notice title',['CLEANING','FIRE CHECK','NO BICYCLES'][i],(-1.216,y,z+height*.24),.015 if i<2 else .019,ink,face='+X')
  for j in range(4 if i<2 else 1):
   c.box('Letterpress fine body line',(-1.216,y+(.001*j),z-.016-j*.021),(.0008,width*(.56+.05*(j%3)),.003),curr,0)
 c.box('Mechanical cable trunking',(-1.264,-5.714,2.48),(.046,6.64,.038),curr,.007)
 for i in range(16):
  c.box('Conduit strap to wall',(-1.241,-8.882+i*.421,2.48),(.049,.025,.059),brass,.005)
 # End of the approach: weathered service pin, inset emergency chart and shallow dust channel.
 c.box('South landing / lockable access panel',(1.316,-9.021,1.080),(.488,.027,.669),curr,.010)
 c.box('South landing / enamel inner access field',(1.316,-9.002,1.080),(.443,.018,.619),wood,.007)
 c.box('South landing / clipped inspection placard',(1.316,-8.989,1.116),(.268,.013,.236),ins,.007)
 c.label('South landing / inspection text','INSPECTION',(1.316,-8.980,1.189),.036,ink,face='+Y')
 for i in range(5):
  c.box('South landing / old stamp line',(1.316,-8.981,1.14-i*.025),(.171,.003,.004),ink,.001)
 c.cyl('South landing / old cylinder lock',(1.498,-8.983,.974),.021,.019,brass,(pi/2,0,0),18,.003)
 # Upper corridor ceiling fixtures and tired ballast light. Each emits locally instead of flooding all of the corridor.
 for i,(y,gleam,col,pow) in enumerate([(-3.17,warm,'f3d4a6',13.9),(-5.21,cool,'c4d5ce',10.5),(-7.38,warm,'f1dbbd',10.7),(-8.58,warm,'ead7be',7.)]):
  c.box('Upper corridor / brass backplate',(-.773,y,2.523),(.22,.605,.039),curr,.012)
  c.box('Upper corridor / padded opal diffuser',(-.773,y,2.487),(.169,.542,.05),gleam,.021)
  for k in [0,1]:
   c.box('Upper corridor / diffuser end cap',(-.773,y+(.26 if k else -.26),2.487),(.176,.028,.051),brass,.009)
  c.area('Upper corridor / bounced ceiling light',(-.774,y,2.437),(-.50,y-.28,.62),.54,pow,col,.20)
 # The upper south room remains walkable; building service strip stays east.
 for yy,z in [(-8.90,2.14),(-6.87,1.76)]:
  c.box('Upper wayfinding / enameled frame',(2.039,yy,z),(.028,.44,.161),curr,.010)
  c.box('Upper wayfinding / pale lettering field',(2.022,yy,z),(.013,.404,.127),ins,.008)
  c.label('Upper wayfinding / old stair lettering','STAIR  1F', (2.013,yy,z+.006),.053,ink,face='-X')
 # Low-profile grounded extinguishing gear on the lower level outside the public walking strip.
 c.section('D06  •  Back passage | covered utilities and secondary fittings')
 fire=c.mat('fire extinguisher old vermilion enamel','913c32',.46,.10)
 black=c.mat('fittings / matte hard rubber','31312e',.77)
 c.cyl('Building extinguisher / cylinder',(1.724,-1.17,-2.79),.081,.50,fire,verts=36,bevel=.016)
 c.cyl('Building extinguisher / attached valve',(1.724,-1.17,-2.519),.038,.071,brass,verts=24)
 c.box('Building extinguisher / carrying hinge',(1.723,-1.17,-2.463),(.11,.031,.034),black,.008)
 c.pipe('Building extinguisher / reinforced hose',[(1.70,-1.16,-2.50),(1.645,-1.23,-2.52),(1.62,-1.25,-2.69),(1.708,-1.238,-2.778)],.013,black)
 c.box('Wall carried extinguisher warning plate',(1.717,-1.29,-2.32),(.166,.015,.119),fire,.008)
 c.label('Wall carried extinguisher wording','FIRE',(1.717,-1.30,-2.32),.041,ins)
 c.box('Closed ground rear electrical cupboard leaf',(.895,1.304,-2.00),(.961,.057,2.16),curr,.015)
 for i in range(8):
  c.box('Closed electrical cabinet intake slat',(.896,1.269,-2.274-i*.053),(.616,.024,.019),black,.004)
 c.box('Meter cabinet / satin face plate',(.895,1.263,-1.728),(.29,.017,.12),ins,.006)
 c.label('Rear utility ID','METER',(.895,1.25,-1.724),.040,ink)
 c.area('Ground passage / borrowed window light',(1.93,-1.03,-1.56),(.37,-2.44,-2.79),.49,5.2,'9db9cc',.23)
 return {'status':'unit plaques, notices, warm practicals, utility closet and floor dressing, door swing clear'}
