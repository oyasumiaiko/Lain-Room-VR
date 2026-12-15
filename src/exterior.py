# Real geometry beyond the glass: opposing roof ridges, transformer and catenaries.
section('03  •  After the rain | beyond the window')
WN=S.world.node_tree.nodes;wl=S.world.node_tree.links.new
env=WN.new('ShaderNodeTexEnvironment');env.image=img(T/'qwantani_dusk_2_puresky_2k.hdr',False);env.location=(-700,50)
coord=WN.new('ShaderNodeTexCoord');coord.location=(-1310,50);mp=WN.new('ShaderNodeMapping');mp.location=(-1040,50)
mp.inputs['Rotation'].default_value[2]=1.72
wl(coord.outputs['Generated'],mp.inputs['Vector']);wl(mp.outputs['Vector'],env.inputs['Vector'])
wh=WN.new('ShaderNodeHueSaturation');wh.location=(-395,65);wh.inputs['Saturation'].default_value=.31
wl(env.outputs['Color'],wh.inputs['Color'])
wm=WN.new('ShaderNodeMixRGB');wm.location=(-120,65);wm.blend_type='MULTIPLY';wm.inputs[0].default_value=1;wm.inputs[2].default_value=(.29,.60,1.,1.)
wl(wh.outputs[0],wm.inputs[1]);wl(wm.outputs[0],WN.get('Background').inputs['Color']);WN['Background'].inputs['Strength'].default_value=.82
WN['Background'].location=(165,62);WN['World Output'].location=(414,65)
tarnish=mat('Outside  /  galvanized','485560',.62,.3,noise=6)
roof=mat('Outside  /  blue tiles','374a5b',.45,.09)
con=mat('Outside  /  concrete','63717a',.68,noise=3.)
clouds=mat('Rain  /  faded silhouettes','556577',.67,emit=.28)
windowsout=[mat('Apartments  /  lamp '+str(i),c,.22,emit=e) for i,(c,e) in enumerate([('ffca80',1.65),('bbdaeb',.6),('fed7a3',.47),('7092af',.29),('394f65',.14)])]
for col,(x,w,step) in enumerate([(10,6,6.5),(19,7,7.3),(35,9,10)]):
    for j in range(-3,8):
        y=step*j+col*1.346;h=rr(-.88,.55)+col*1.2
        if col==2:h+=rr(.8,5.4)
        box('Distant house',(x,y,h-4),(w-.21,step-.48,8),[con,tarnish,clouds][col])
        box('Fascia',(x,y,h+.033),(w,step-.24,.117),roof,.014)
        for a in range(3):
            for b in range(2):
                ya=y+(a-1)*step*.26;z=h-.96-b*2.16
                box('Window over the street',(x-w/2+.075,ya,z),(.04,step*.165,1.08),pick(windowsout))
                box('Divider',(x-w/2+.042,ya,z),(.05,.04,1.103),tarnish)
        if col<2:
            box('Balcony',(x-w/2-.21,y,h-1.65),(.75,step*.77,.086),con)
            box('Rail cap',(x-w/2-.57,y,h-.89),(.058,step*.77,.067),tarnish)
            for h0 in range(12):
                box('Balustrade',(x-w/2-.565,y+step*.768*(h0/11-.5),h-1.268),(.035,.033,.78),tarnish)
        if j%2==0:
            rod('Aerial pole',(x-.83,y,h),(x-.83,y,h+1.77),.026,tarnish)
            for an in range(5):rod('Yagi',(x-.83,y-.56+.086*an,h+1.6-an*.125),(x-.83,y+.56-.086*an,h+1.6-an*.125),.018,tarnish)
        else:
            box('Rooftop duct',(x-.9,y,h+.37),(1.35,.68,.74),tarnish,.016)
            box('Rooftop duct lid',(x-.9,y,h+.75),(1.41,.75,.065),con)
# Concrete distribution pole and three banks of porcelain insulators.
px=5.27;py0=2.82
cyl('Utility pole',(px,py0,.012),.104,8.75,con,n=24)
for z in (1.036,2.215,2.74,3.54,4.045):
    cyl('Pole band',(px,py0,z),.115,.064,tarnish,n=24)
    box('Line bracket',(px,py0-.106,z),(.52,.055,.041),tarnish,.005)
for z,ll in [(1.063,.61),(2.248,.77),(3.56,.996),(4.029,1.1)]:
    box('Crossarm',(px,py0-.161,z),(ll*2,.086,.067),slate,.002)
    for sg in (-1,1):
        rod('Bracket',(px,py0-.07,z-.31),(px+sg*ll*.57,py0-.154,z),.015,tarnish)
        for k in (0,1):
            xi=px+sg*(ll-.07-k*.255)
            cyl('Porcelain pin',(xi,py0-.161,z+.076),.026,.119,cream,n=12)
            for ii in range(3):cyl('Porcelain shed',(xi,py0-.161,z+.05+ii*.035),.045,.014,cream,n=16)
            ht=z+.139
            for s in (-1,1):
                endx=xi+s*rr(-1.0,1.0);dz=rr(-.28,.49)
                sweep('Street wire',[(xi+(endx-xi)*u/15,py0-.161+s*u,ht-.47*sin(pi*u/15)+dz*u/15) for u in range(16)],.012 if k else .017,wire,7,0)
for sg in (-1,1):
    x=px+.325*sg
    cyl('Pole canister',(x,py0+.034,2.091),.18,.54,tarnish,n=28,w=.015)
    for z in [1.839,2.051,2.362]:cyl('Clamp',(x,py0+.034,z),.194,.03,slate,n=28)
    sweep('Primary loop',[(x,py0+.034,2.365),(x+.044,py0-.055,2.56),(x+.137,py0-.16,2.755),(px+.409*sg,py0-.158,2.896)],.016,wire)
for j in range(5):
    a=rr(-.28,.4)
    sweep('Optical span',[(px+a+.12*sin(t*.33),py0+t,1.31+.026*j-.83*sin(abs(t)*pi/14)+.043*sin(.91*t+j*.15)) for t in range(-14,15)],.008+(.012 if j==0 else 0),wire,7,3)
# Rain, as small lens-shaped droplets directly on the OUTSIDE of each pane.
for k in (0,1):
    vs=[];fs=[];x=2.103+.047*k
    for i in range(530):
        y=rr(Y0+.048,sy-.017)+k*(wy*.5-.012);z=rr(1.124,2.17);r=.0007+.0028*odds()**3
        w=r*rr(.84,1.1);h=r*rr(1.,1.82);start=len(vs)
        for j in range(4):
            a=j*pi*.5/4
            for t in range(7):
                q=t*tau/7;vs.append((x+.00005+r*.46*sin(a),y+w*cos(a)*cos(q),z+h*cos(a)*sin(q)))
                if j:
                    j0=start+(j-1)*7;fs.append((j0+t,j0+(t+1)%7,j0+(t+1)%7+7,j0+t+7))
        vs.append((x+r*.47,y,z))
        for t in range(7):fs.append((start+21+t,start+21+(t+1)%7,start+28))
    dr=put('Beads  /  rain on sash %d'%(k+1),mesh('Raindrops',vs,fs,water,smooth=True),(0,0,0));dr.visible_shadow=False
