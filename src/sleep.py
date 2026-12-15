"""Soft volumes. Parametric seams stay attached to the folds and hanging edge of the blanket."""
section('30  •  Bed | washed linen & mattress')
BX=1.507;BY=-.811
with group('Low bed  /  frame',(BX,BY,0)):
    for x in (-.441,.441):
        for y in (-.915,.915):
            box('Foot',(x,y,.081),(.082,.082,.162),darkwood,.005,grain=(.63,1.65))
    for x in [-.494,.494]:box('Side board',(x,0,.158),(.042,2.106,.133),darkwood,.005,grain=(-.66,1.93))
    for y in [-1.021,1.021]:box('End board',(0,y,.158),(.959,.052,.133),darkwood,.005,grain=(-.74,1.5))
    for i in range(13):box('Slat',(0,-.952+i*.157,.198),(.942,.069,.021),lightwood,.002,grain=(.89,1.4))
    box('Headboard',(0,-1.042,.383),(1.036,.054,.514),wood,.009,grain=(-.67,1.384))
    for x in [-.467,.467]:
        box('Headboard  /  stile',(x,-1.053,.366),(.077,.068,.557),darkwood,.005,grain=(.76,1.42))
        for z in [.26,.565]:screw((x,-1.016,z),.006,'-Y')
    box('Mattress',(0,.005,.284),(.971,2.018,.157),linen,.047,seg=7,grain=(.41,.45))
    for z in [.246,.327]:
        pts=[]
        for k in range(4):
            for j in range(12):
                a=tau*(k+j/11)/4
                x=(.453 if k in (0,3) else -.453)+.0315*cos(a)
                y=(.976 if k in (0,1) else -.976)+.0315*sin(a)+.005
                pts.append((x,y,z))
        sweep('Piping  /  ticking',pts+[pts[0]],.0024,linenblue,7,0)
    # Corner-gathered fitted sheet. Structured seams survive first-person inspection.
    def fitted(u,v):
        x=u-.5;y=2.035*(v-.5);edge=min(u,1-u,v,1-v)
        z=.365+.0017*sin(22*y+17*x)+.0031*sin(x*29-y*31)*exp(-11*max(0,edge))
        z-=.034*exp(-max(0,edge)*125)
        return (x,y,z)
    grid('Fitted sheet',(0,0,0),72,109,fitted,linen,(2.4,4.7))
    # Pillow as two joined panels with center compression and irregular corner gathers.
    def pillow(name,p,w,h,t,rot,m,seed):
        with group(name,p,rot):
            def pt(u,v,s):
                x=2*u-1;y=2*v-1;edge=(max(0,1-x*x)*max(0,1-y*y))**.468
                a=sin((u*.73+v)*34+seed);b=sin((u*.47-v)*72+seed*.78)
                z=s*(edge*(t*.51-.017*exp(-4*(x*x+y*y)))+.001)
                z+=.009*sin(x*4.7+y*2.2)+.002*sin(v*13)+edge*(.006*a+.0034*b)*(.34+abs(x)+.55*abs(y))
                return (w*.5*x*(.97+.05*y*y)+.006*sin(y*6+seed),h*.5*y*(.90+.116*x*x)+.006*cos(6*x+.6),z)
            for sign in [-1,1]:
                grid('Stuffed cotton',(0,0,0),74,56,lambda u,v:pt(u,v,sign),m,(1.71,1.29),flip=sign==-1)
            path=[]
            for k in range(81):path.append(pt(k/80,0,0))
            for k in range(1,48):path.append(pt(1,k/47,0))
            for k in range(1,81):path.append(pt(1-k/80,1,0))
            for k in range(1,48):path.append(pt(0,1-k/47,0))
            sweep('Pillow  /  French seam',path,.0037,linenblue,7,0)
            for u in [.079,.089,.863]:
                sweep('Pillow  /  hem',[(x,y,z+.001) for x,y,z in [pt(u,t/65,1) for t in range(66)]],.0014,linenblue,6,0)
            box('Care label',(-w*.509,-h*.18,.002),(.036,.026,.0014),paper,.0005)
    pillow('Washed pillowcase',(-.053,-.762,.444),.71,.431,.173,(deg(5),deg(-3),deg(8)),linen,5)
    # Interior horizontal patch, small local tension wrinkles, and a rolled-over leading edge.
    def cover(u,v):
        a=1.218*u-.704;b=1.835*v-.662+.057*sin(u*4.7+.22)+.024*sin(.9+u*11)
        corner=max(0.,-.46-a);end=max(0.,b-.993);opposite=max(0.,a-.463)
        x=a+.0032*sin(b*15+a*25)
        if corner>0:x=-.461-.072*(1-exp(-corner/.069))-.009*sin(28*b+8*a)-.004*cos(53*b+3)
        if opposite>0:x=.463+.044*(1-exp(-opposite/.055))
        y=b if not end else .993+.062*(1-exp(-end/.057))+.008*sin(32*a+b)
        z=.401-.796*corner-.846*end-.451*opposite
        z+=.031*exp(-((v-.061-.011*sin(11*u))/.059)**2)
        z+=.019*exp(-((u-.192+.031*sin(11*v))/.074)**2)
        z+=.022*exp(-((b+.301-.217*a)/.092)**2)
        z+=.014*sin(11*a+4*b)*sin(5*b-.42)+.006*cos(23*a+5*sin(5*b+3.7))
        z+=.0072*sin(25*b+9*a+2*cos(14*a))*exp(-5*abs(a+.362))
        z+=.0038*cos(58*a+b*23+4*sin(7*b+3))+ .00165*sin(b*84+a*52+2*cos(22*b))
        edge=max(0,1.-min(u,1-u,v,1-v)*16)
        z+=.004*sin(34*b+8*a)*edge+.0085*sin(17*a+4*b)*edge
        # A flat area under the open laptop: the compressed top stays in contact with the feet.
        d=max(0,abs(a-.008)-.167,abs(b-.379)-.135)
        t=min(1,d/.107);t=t*t*(3.-2.*t)
        z=z*t+.395*(1-t)
        return (x,y,z)
    quilt=grid('Duvet  /  drape',(0,0,0),143,192,cover,green,(2.77,4.12))
    quilt.data.materials.append(greenfold)
    sol=quilt.modifiers.new('Batting & lining','SOLIDIFY');sol.thickness=.015;sol.material_offset=1;sol.material_offset_rim=1
    def seam(points,r,m,offset=0):
        sweep('Edge  /  overlock',[(x,y,z+offset) for x,y,z in points],r,m,7,0)
    for u in [0,.014,.986,1]:
        seam([cover(u,k/150) for k in range(151)],.0023 if u in (0,1) else .0011,piping,.0008)
    for v in [0,.014,.987,1]:seam([cover(k/118,v) for k in range(119)],.0027 if v in (0,1) else .0011,piping,.0014)
    def cuff(u,v):
        x,y,z=cover(u,.115*v)
        return (x+.004*sin(u*23),y-.024+.024*v,z+.011+.012*sin(pi*v)+.004*cos(17*u+v*4))
    fold=grid('Blanket  /  rolled turnback',(0,0,0),126,22,cuff,greenfold,(2.8,.46))
    s=fold.modifiers.new('Rolled edge','SOLIDIFY');s.thickness=.009
    for v in [0,.9,.98]:seam([cuff(k/128,v) for k in range(129)],.00152,piping,.001)
# Early mobile terminal, open and facing the aisle. No futuristic backlit chiclets.
section('31  •  Bed | portable terminal')
with group('Portable  /  book computer',(BX+.008,BY+.38,.395),-1.951):
    for x in (-.121,.121):
        for y in (-.082,.082):cyl('Foot',(x,y,.0027),.009,.0054,rubber,n=12)
    box('Base  /  molded magnesium',(0,0,.024),(.306,.214,.039),grey,.007,seg=5)
    box('Parting line',(0,0,.037),(.3065,.215,.0029),slate,.0012)
    box('Top case',(0,0,.045),(.304,.213,.012),ash,.005)
    box('Key tray',(0,.022,.051),(.272,.12,.0034),gasket,.0015)
    for j in range(6):
        count=[14,15,15,14,13,10][j]
        for i in range(count):
            pitch=.263/count
            x=(i+.5)*pitch-.1315;y=.07-.019*j
            box('Mobile  /  key',(x,y,.056),(pitch-.00165,.0169,.0075),black,.0016,seg=2)
            if j<=4:plate('Legend',(x,y,.05992),(.013,.012),keyprint,'Z',(i/22+.001,1-(j+1)/6+.002,(i+1)/22-.002,1-j/6-.003))
    sphere('Pointing stick',(.003,.008,.062),(.0041,.0041,.0035),red,n=12,st=7)
    for i in [-1,1]:box('Clicker',(i*.025,-.064,.053),(.047,.024,.0055),grey,.002)
    for k in range(3):lightdot((.112+.011*k,-.084,.052),.00165,ledg if k==2 else led0,'Z')
    label((-.102,-.073,.0513),.045,0,'Z')
    for i in [-1,1]:cyl('Hinge',(i*.095,.092,.062),.012,.066,slate,'X',20,.001)
    with group('LCD  /  hinge axis',(0,.092,.058),(deg(-16),0,0)):
        box('LCD  /  enclosure',(0,.004,.113),(.303,.025,.224),grey,.009,seg=6)
        box('LCD  /  surround',(0,-.009,.11),(.288,.011,.205),enamel,.005)
        plate('LCD  /  mail',(0,-.015,.114),(.254,.181),screens[4])
        label((0,-.0155,.015),.036,0)
        label((.001,.0169,.135),.086,9,'-Y')
        for x in [-.131,.131]:
            for z in [.023,.2]:screw((x,-.015,z),.0026)
        box('Catch',(0,-.001,.226),(.037,.009,.005),slate,.002)
        area('LCD spill',(0,-.025,.132),(0,-.127,.012),.21,.31,'78b4fd',.143)
    box('PCMCIA slot',(.152,0,.027),(.0027,.078,.009),void,.001)
    box('PCMCIA  /  network card',(.16,.001,.027),(.022,.057,.0059),brushed,.001)
    label((.161,0,.0301),.019,26,'Z')
