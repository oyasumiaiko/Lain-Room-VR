"""Residential and commercial infill. Facades address the street rather than repeat a building prefab."""
from shire import *
from streets import wall,BLOCKS
R=random.Random(17261);pick=R.choice
LIT=['kitchen','amber glass','flat','television','rosy','sake','cool dim','pool']
GLASS=['dark glass','smoke','black glass','cool glass','glass','night','cool dim']
HOUSES=['plaster','rice','moss','tile','ochre','bluish','pearl','dust','slip','slate','block','timber','old']
TIMBER=['oak','brown steel','lead','dark','marine','iron']
TRIM=['iron','aluminium','zinc','brown steel','tin','enamel','bronze' if False else 'nickel']
def window(s,x,z,w,h,trim,mat=None,close=1,style=0):
    # The deep jamb masks the seam at the wall. Curtains are solid forms behind aluminum split lights.
    m=mat or pick(LIT if R.random()<.25 else GLASS);t=.037 if w>1 else .028
    s.box((x,-.031,z),(w,.07,h),'black')
    s.box((x,-.072,z),(w-.065,.026,h-.068),m)
    s.frame((x,-.075,z),w,h,t,.087,trim)
    for e in (-1,1):
        if w>1.15:
            s.box((x+e*.0175,-.109+e*.011,z),(.029,.046,h-.079),trim)
        if close and w>1.12:s.box((x+e*(w*.5-.085),-.118,z-.07),(.021,.028,.123),trim)
    if style in (2,3):
        s.box((x,-.104,z+h*.25),(w-.056,.045,.036),trim)
    if style in (1,2):
        count=max(2,int(w/.54))
        for i in range(count-1):s.box((x-w*.5+w*(i+1)/count,-.108,z),(.019,.04,h-.074),trim)
    if close:
        # Partly drawn linen, blind slats, softened inner shoji or a rain shutter.
        a=R.randrange(7);margin=.073
        if a in (0,1,4):
            inner=pick(['cloth','flax','silk','blind','dusT'.lower(),'old'] if m not in LIT else ['sake','amber glass','pool','flat'])
            for e in (-1,1):
                wid=w*(R.uniform(.10,.32) if a!=4 else .43)
                c=x+e*(w*.5-margin-wid*.5);cnt=max(3,round(wid/.058))
                for j in range(cnt):
                    x0=c-wid*.5+wid*j/cnt;x1=c-wid*.5+wid*(j+1)/cnt
                    y0=-.086 if j%2==0 else -.103;y1=-.103 if j%2==0 else -.086
                    s.poly([(x0,y0,z-h*.5+.071+R.uniform(-.004,.007)),(x1,y1,z-h*.5+.067),(x1,y1,z+h*.5-.05),(x0,y0,z+h*.5-.05)],inner)
        if a==2:
            for zz in spread(z-h*.5+.095,z+h*.5-.072,round(h/.094)):s.box((x,-.09,zz),(w-.078,.008,.023),'shade' if m in LIT else 'old')
        if a==3:
            for j in (-.33,-.16,.16,.33):s.box((x+j*w,-.091,z),(.015,.011,h-.07),'timber')
            for j in (-.27,0,.27):s.box((x,-.097,z+h*j),(w-.076,.015,.013),'timber')
        if a==5:
            L=w*.37
            for j in spread(x+w*.5-L,x+w*.5-.044,max(4,int(L/.063))):s.box((j,-.122,z),(.049,.019,h-.071),'iron' if trim!='iron' else 'old')
        s.box((x,-.116,z-h*.5-.022),(w+.11,.225,.046),'zinc')
        s.box((x,-.201,z-h*.5-.055),(w+.07,.031,.031),'lead')
        if R.random()<.58:
            s.tilt((x,-.164,z+h*.5+.086),(w+.23,.35,.047),pick(['roof','tin','oxide','iron']),ax=.099)
            for q in (-.4,.4):s.beam((x+w*q,-.017,z+h*.5+.001),(x+w*q,-.28,z+h*.5+.045),.026,.032,trim)
        if z<2.08 and style==3:
            for u in spread(x-w*.5+.08,x+w*.5-.08,round(w/.11)):s.box((u,-.184,z),(.019,.019,h+.111),'iron')
            for e in (-1,1):s.box((x,-.18,z+e*h*.39),(w+.075,.053,.036),'zinc')
def door(s,x,w=.98,close=1,finish='timber',kind=0):
    h=2.13
    s.box((x,-.033,h*.5+.047),(w+.084,.108,h+.081),'shade')
    s.box((x,-.092,h*.5+.06),(w-.049,.035,h-.032),finish)
    s.frame((x,-.11,h*.5+.059),w+.013,h+.022,.059,.093,pick(['brown steel','lead','iron']))
    if kind in (0,2):
        s.box((x,-.119,1.54),(w-.206,.031,.92),pick(['black glass','cool glass','pool','amber glass']))
        if close:
            for q in spread(x-w*.35,x+w*.35,5):s.box((q,-.144,1.53),(.027,.031,.967),finish)
            s.frame((x,-.135,1.53),w-.157,.96,.043,.038,finish)
            s.frame((x,-.128,.56),w-.205,.663,.037,.029,finish)
    else:
        for k in (-.23,.23):s.frame((x+w*k,-.117,1.07),w*.39,1.73,.031,.019,'zinc' if kind==3 else 'brown steel')
        s.rod((x,-.117,1.54),(x,-.132,1.54),.021,'brass',9)
    s.box((x,-.215,.045),(w+.24,.46,.082),'block')
    s.box((x,-.223,.091),(w+.16,.24,.014),'iron')
    s.box((x+w*.348,-.137,.958),(.084,.042,.237),'nickel')
    s.rod((x+w*.348,-.153,.92),(x+w*.348,-.211,.92),.023,'iron')
    s.rod((x+w*.348,-.218,.92),(x+w*.213,-.218,.92),.018,'chrome',10)
    if not close:return
    s.rod((x+w*.348,-.156,1.039),(x+w*.348,-.168,1.039),.019,'brass',12)
    s.box((x+w*.348,-.169,1.039),(.012,.002,.003),'ink')
    for q in (.37,1.77):s.rod((x-w*.455,-.134,q-.059),(x-w*.455,-.134,q+.059),.018,'iron')
    s.box((x+w*.73,-.056,1.358),(.134,.127,.242),'old');s.box((x+w*.73,-.121,1.358),(.102,.016,.191),'nickel')
    for q in spread(1.353,1.381,5):s.box((x+w*.73,-.131,q),(.069,.003,.003),'black')
    s.rod((x+w*.73,-.129,1.309),(x+w*.73,-.144,1.309),.017,'ivory',9)
    s.box((x,-.373,2.394),(w+.56,.778,.128),'roof')
    s.box((x,-.398,2.321),(w+.49,.704,.041),'rice')
    s.box((x,-.391,2.276),(.36,.18,.072),pick(['face','kitchen','amber glass','glass']))
def condenser(s,x,z,close=1):
    # Weathered compressor on individual pads, refrigerant return, intake, guards, service cover
    s.box((x,-.229,z),(.761,.349,.516),pick(['ivory','milk','aluminium','ash']))
    s.box((x,-.237,z+.253),(.792,.368,.038),'enamel')
    s.box((x+.243,-.409,z),(.197,.02,.459),'aluminium')
    if close:
        for e in (-1,1):
            s.box((x+e*.26,-.234,z-.271),(.082,.38,.046),'iron')
            s.box((x+e*.26,-.041,z-.13),(.065,.046,.31),'iron')
            s.beam((x+e*.26,-.034,z-.481),(x+e*.26,-.342,z-.302),.031,.03,'iron')
        s.box((x+.241,-.421,z+.151),(.122,.009,.038),'blue')
        for i in range(4):s.box((x+.225,-.425,z-.17+i*.019),(.119,.009,.007),'lead')
    s.rod((x-.099,-.396,z),(x-.099,-.42,z),.21,'black glass',18)
    if close:
        for j in range(4):
            a=j*pi*.5+.2
            s.tilt((x-.099+sin(a)*.113,-.423,z+cos(a)*.113),(.105,.014,.152),'iron',ay=a+.27)
        for r in (.077,.115,.155,.198,.212):s.ring((x-.099,-.438,z),(0,-1,0),r,.005,'aluminium',18,4)
        for a in (0,pi/3,pi*2/3):
            s.rod((x-.099-sin(a)*.206,-.445,z-cos(a)*.206),(x-.099+sin(a)*.206,-.445,z+cos(a)*.206),.007,'ivory',5)
        s.rod((x-.099,-.416,z),(x-.099,-.446,z),.048,'tin',11)
        s.pipe([(x+.379,-.159,z-.11),(x+.459,-.157,z-.11),(x+.49,-.143,z-.07),(x+.48,-.092,z+.33),(x+.47,-.054,z+.39),(x+.45,.007,z+.42)],.025,'blind')
    else:
        for i in spread(-.16,.16,5):s.box((x-.092,-.43,z+i),(.35,.016,.018),'aluminium')
def meter(s,x,z,close=1):
    s.box((x,-.082,z),(.304,.174,.418),'iron')
    s.box((x,-.184,z+.036),(.238,.076,.28),'blind')
    s.box((x,-.227,z+.085),(.181,.025,.092),'black')
    s.sign((x,-.241,z+.085),.163,.067,'meter')
    s.rod((x,-.219,z-.042),(x,-.243,z-.042),.041,'clear',10)
    for e in (-1,1):
        s.pipe([(x+.098*e,-.102,z-.171),(x+.098*e,-.102,z-.464),(x+.131*e,-.092,z-.534),(x+.138*e,-.049,.11),(x+.138*e,-.01,.078)],.015,'nickel')
        if close:
            for k in (.22,z-.26):s.rod((x+.115*e,-.099,k-.031),(x+.115*e,-.099,k+.031),.026,'zinc')
            s.box((x+e*.133,-.125,z-.309),(.066,.025,.029),'carmine')
def drop(s,x,h,close=1,trim='iron'):
    s.box((x,-.105,h+.042),(.106,.241,.097),trim)
    s.pipe([(x,-.221,h+.06),(x,-.195,h-.09),(x,-.083,h-.18),(x,-.072,h-.25),(x,-.072,.239),(x,-.113,.137),(x,-.201,.086)],.043,trim,8)
    for u in spread(.36,h-.383,round(h/1.65)+1):
        s.rod((x,-.072,u-.022),(x,-.072,u+.022),.054,'zinc',8)
        if close:s.box((x,-.039,u),(.147,.042,.044),'iron')
    if close:s.rod((x,-.207,.079),(x,-.214,.075),.033,'black',8)
def veranda(s,x,z,w,kind,trim='iron',close=1):
    # z deck level
    deep=R.uniform(.67,.90);s.box((x,-deep*.5,z),(w,deep+.05,.147),'stone');s.box((x,-deep*.5,z-.074),(w+.043,deep+.13,.041),trim)
    for e in (-1,1):
        s.box((x+e*(w*.5-.03),-deep*.5,z+.527),(.068,deep,.985),'block' if kind else trim)
        if close:s.beam((x+e*(w*.5-.29),-.03,z-.352),(x+e*(w*.5-.29),-deep*.82,z-.109),.063,.061,trim)
    mat=pick(['smoke','dark glass','iron','stone','marine','clay'])
    if kind:
        for a,b in zip(spread(-w*.5,w*.5,max(3,round(w/.92))),spread(-w*.5,w*.5,max(3,round(w/.92)))[1:]):
            s.box((x+(a+b)*.5,-deep,z+.514),(b-a-.029,.053,.771),mat)
        for v in (.122,.916):s.box((x,-deep,z+v),(w+.035,.075,.053),trim)
    else:
        for a in spread(x-w*.5+.076,x+w*.5-.076,max(3,round(w/(.144 if close else .31)))):
            s.box((a,-deep,z+.584),(.023,.031,.935),trim)
    for a in spread(x-w*.5+.025,x+w*.5-.025,max(3,round(w/1.16))):
        s.box((a,-deep,z+.566),(.041,.051,1.027),trim)
    s.box((x,-deep,z+1.094),(w+.069,.078,.055),trim)
    if close and R.random()<.75:
        for k in (-.35,.35):
            s.beam((x+w*k,-.017,z+2.224),(x+w*k,-.626,z+1.998),.037,.045,'zinc')
            s.ring((x+w*k,-.602,z+2.012),(1,0,0),.042,.011,'aluminium',10,5)
        s.rod((x-w*.45,-.602,z+2.014),(x+w*.45,-.602,z+2.014),.013,'aluminium')
        if R.random()<.34:
            for k in (-.258,-.113,.073):
                bx=x+w*k;col=pick(['cloth','blind','plum','silk','print'])
                for j in range(7):
                    dx=j*.054;by=-.61+sin(j*2)*.011
                    s.poly([(bx+dx,by,z+1.25),(bx+dx+.054,-.61+sin((j+1)*2)*.011,z+1.25),(bx+dx+.054,-.604,z+2.021),(bx+dx,-.604,z+2.021)],col)
                for e in (0,.303):s.box((bx+.041+e,-.612,z+2.01),(.023,.04,.066),'print')
def aerial(s,x,y,z,close,R=R):
    h=R.uniform(1.12,1.96);s.rod((x,y,z-.12),(x,y,z+h+.06),.019,'iron',6)
    for j in range(3):
        a=tau*j/3+.25
        s.rod((x,y,z+h*.36),(x+.39*cos(a),y+.39*sin(a),z-.108),.009,'iron',5)
    s.rod((x-.63,y,z+h),(x+.63,y,z+h),.014,'iron',6)
    for j,q in enumerate(spread(-.51,.57,9 if close else 5)):
        L=.47-j*.029;s.rod((x+q,y-L,z+h+.014),(x+q,y+L,z+h+.014),.009,'zinc',5)
    if close:
        s.sweep((x,y,z+h-.08),(x+.59,y+.29,z-.04),.009,'wire',.38,9)
def top(s,w,d,H,kind,t,close,front=1):
    # Four distinct roof families. All roofs close on the sides, tile laps and zinc scuppers.
    over=.248
    x=w*.5+over;y=d*.5+over
    mat=pick(['roof','tin','slate','oxide','felt','clay','iron green'])
    if kind==0:
        s.box((0,d*.5,H+.044),(w+.22,d+.24,.157),t)
        s.box((0,d*.5,H+.142),(w-.15,d-.15,.06),'felt')
        for e in (-1,1):
            s.box((0,d*.5+e*(d*.5-.01),H+.241),(w,.136,.314),t)
            s.box((e*(w*.5-.064),d*.5,H+.241),(.127,d-.16,.314),t)
            s.box((0,d*.5+e*(d*.5-.01),H+.409),(w+.069,.176,.057),'iron')
            s.box((e*(w*.5-.064),d*.5,H+.409),(.179,d-.178,.057),'iron')
        if R.random()<.49:
            s.box((w*.193,d*.61,H+.76),(1.54,2.08,1.193),'stone')
            s.box((w*.193,d*.61,H+1.38),(1.64,2.17,.1),'iron')
            for j in range(4):s.box((w*.193,d*.61-1.06,H+.53+j*.135),(1.1,.05,.059),'slate')
        if R.random()<.45:
            cx=-w*.242;cy=d*.4
            for u in (-.53,.53):
                for v in (-.53,.53):s.box((cx+u,cy+v,H+.584),(.082,.082,.881),'iron')
            s.box((cx,cy,H+.996),(1.42,1.42,.135),'iron')
            s.rod((cx,cy,H+1.041),(cx,cy,H+2.317),.681,'blind',14)
            for z in (1.08,1.74,2.29):s.ring((cx,cy,H+z),(0,0,1),.687,.027,'iron',15,5)
            s.rod((cx,cy,H+2.317),(cx,cy,H+2.53),.69,'iron',14,.294)
            s.pipe([(cx+.627,cy,H+2.39),(cx+.849,cy,H+2.38),(cx+.911,cy,H+2.22),(cx+.911,cy,H+.149)],.032,'iron',6)
    elif kind in (1,2):
        # gables facing road or transverse
        rise=R.uniform(.83,1.52);along=kind==1
        u=x if along else y;v=y if along else x
        pitch=atan2(rise,u);L=hypot(u,rise)
        def point(a,b,h):return (a,d*.5+b,H+h) if along else (b,d*.5+a,H+h)
        for e in (-1,1):
            pts=[point(-u+over,e*(v-over),-.031),point(u-over,e*(v-over),-.031),point(0,e*(v-over),rise)]
            if e==1 and along or e==-1 and not along:pts=pts[::-1]
            s.poly(pts,t)
            s.tilt(point(u*.5*e,0,.5*rise+.037),(L+.025,2*v,.126) if along else (2*v,L+.025,.126),mat,ay=e*pitch if along else 0,ax=0 if along else -e*pitch)
            for side in (-1,1):s.beam(point(u*e,side*v,.018),point(0,side*v,rise+.025),.179,.071,'lead')
            s.rod(point(u*e,-v,-.012),point(u*e,v,-.012),.061,'iron',8)
            if close:
                for q in spread(.06,u-.03,round(u/.31)):
                    s.beam(point(q*e,-v,rise*(1-q/u)+.109),point(q*e,v,rise*(1-q/u)+.109),.029,.021,'lead')
                for q in spread(-v+.08,v-.08,round(2*v/.26)):
                    s.rod(point(0,q,rise+.11),point(u*e,q,.11),.016,mat,5)
        s.rod(point(0,-v-.057,rise+.107),point(0,v+.057,rise+.107),.083,mat,10)
        H+=rise+.104
    else:
        rise=R.uniform(.81,1.39);rx=x*.46
        A=[(-x,-over,H),(x,-over,H),(x,d+over,H),(-x,d+over,H)];b=[(-rx,d*.5,H+rise),(rx,d*.5,H+rise)]
        for face in [[A[0],A[1],b[1],b[0]],[A[1],A[2],b[1]],[A[2],A[3],b[0],b[1]],[A[3],A[0],b[0]]]:s.poly(face,mat)
        for i in range(4):
            s.rod(A[i],A[(i+1)%4],.068,'iron',7)
            s.rod(A[i],b[0 if i in (0,3) else 1],.077,mat,8)
        s.rod(b[0],b[1],.094,mat,8)
        if close:
            for u in spread(.10,.91,10):
                v=x*(1-u)+rx*u
                for side in (-1,1):s.rod((-v,d*.5+side*y*(1-u),H+rise*u),(v,d*.5+side*y*(1-u),H+rise*u),.019,'lead',5)
        H+=rise
    if R.random()<.71:aerial(s,-w*.09,d*.5,H+.05 if kind else H+.21,close)
def wallfinish(s,w,d,H,c,t,kind,close):
    s.box((0,d*.5,H*.5-.019),(w,d,H+.038),c)
    s.box((0,d*.5,.117),(w+.058,d+.063,.237),'stone')
    s.box((0,d*.5,.266),(w+.083,d+.09,.072),'old')
    for j in range(1,round(H/2.85)):
        z=j*2.89
        s.box((0,d*.5,z-.04),(w+.126,d+.122,.155),t)
        if close:s.box((0,d*.5,z+.042),(w+.092,d+.078,.032),'lead')
    if kind==0:
        for j in (-1,1):
            for k in (0,d):
                s.box((j*(w*.5-.078),k+.048*(1 if not k else -1),H*.5),(.154,.176,H),t)
    elif kind==1 and close:
        for z in spread(.43,H-.09,round(H/.19)):s.box((0,-.007,z),(w,.026,.014),t)
        for j in (-1,1):s.box((j*(w*.5-.053),-.023,H*.5),(.105,.057,H),t)
    elif kind==2:
        for x in spread(-w*.5+.097,w*.5-.097,max(3,round(w/1.31)+1)):s.box((x,-.019,H*.5),(.097,.057,H),t)
        for j in range(1,round(H/2.85)+1):
            z=j*2.89-.285;s.box((0,-.035,z),(w,.084,.087),t)
    elif close:
        for j in spread(-w*.5+.19,w*.5-.19,round(w/.558)):
            s.box((j,-.005,H*.5),(.019,.022,H),t)
def upper(s,w,d,F,trim,close,style,start=1,retail=False):
    n=2 if w<6.79 else (3 if w<10.5 else 4)
    for f in range(start,F):
        z=f*2.89
        bal=f>0 and not (retail and f==1) and (style in (1,3) or R.random()<.35)
        for j in range(n):
            dx=w/n;x=-w*.5+(j+.5)*dx;h=1.91 if bal else R.choice([1.04,1.23,1.48])
            ww=dx*pick([.57,.61,.71,.76]);h=min(h,1.22) if not f else h
            window(s,x,z+2.19-h*.5,ww,h,trim,close=close,style=style)
        if bal:veranda(s,0,z+.104,w-.73,R.random()<.43,trim,close)
        elif f>0 and close and not (retail and f==1) and R.random()<.56:
            condenser(s,w*.5-w/(2*n),z+.463,1)
def sides(s,w,d,F,trim,close,street,both=True):
    for e in (-1,1):
        near=close and (street==e or street==2)
        p=s.child(s.col,s.name+' · '+('lane' if e>0 else 'return'),(e*w*.5,d*.5,0),e*pi/2)
        step=2 if d<7.6 else 3
        for f in range(F):
            for j in range(step):
                x=-d*.5+d/step*(j+.5)
                ww=d/step*(.50 if near else .44)
                if f==0 and j==0 and near:
                    window(p,x,1.712,ww,.641,trim,close=1,style=3);condenser(p,x,.682,1)
                elif near or R.random()<.79:window(p,x,f*2.89+1.68,ww,1.04,trim,close=near,style=3 if f==0 and near else 0)
        if near:
            drop(p,d*.5-.205,F*2.89,1,trim)
            if abs(d)>4:meter(p,-d*.5+.42,1.26,1)
            for k in (.06,.115,.154):p.box((0,-.149,2.44+k),(d-.17,.052,.024),'lead')
        p.done()
    if both:
        p=s.child(s.col,s.name+' · service court',(0,d,0),pi)
        for f in range(F):
            for x in (-w*.235,w*.235):
                if f or R.random()<.55:window(p,x,f*2.89+1.577,1.33,1.18,trim,close=0)
                else:door(p,x,.91,0,'old',1)
        if close:drop(p,-w*.5+.22,F*2.89,0)
        p.done()
def house(col,name,o,a,w,d,f=2,kind=None,c=None,close=0,street=0,style=None,front=True,forced=None):
    s=Batch(col,name,o,a);H=f*2.89
    kind=kind if kind!=None else (0 if f>=3 and R.random()<.72 else R.randrange(4))
    c=c or pick(HOUSES);t=pick(TIMBER if kind else ['stone','old','pearL'.lower(),'iron']);trim=pick(TRIM if kind!=1 else TIMBER)
    style=style if style!=None else R.randrange(4)
    wallfinish(s,w,d,H,c,t,style,close);top(s,w,d,H,kind,t,close)
    upper(s,w,d,f,trim,close,style)
    side=forced or pick([-1,1]);x=side*(w*.5-1.33)
    if front:
        door(s,x,1.02,close,pick(['timber','oak','slate','iron','pine','iron green']),R.randrange(4))
        span=w-2.61;center=-side*1.22
        if style==3 and w>5.84 and R.random()<.59:
            ww=span-.68
            s.box((center,-.07,1.25),(ww,.142,2.35),'iron')
            s.frame((center,-.133,1.21),ww+.073,2.421,.087,.089,'old')
            for j in spread(.14,2.301,29 if close else 12):s.box((center,-.147,j),(ww-.082,.021,.014),'lead')
            s.box((center,-.169,2.447),(ww+.234,.284,.184),trim)
        else:
            n=max(1,round(span/2.55))
            for i in range(n):
                u=center-span*.5+(i+.5)*span/n
                window(s,u,1.466,span*.71/n,1.314,trim,close=close,style=3 if street else style)
                if i==0 and close:condenser(s,u,.467,close)
        if close:
            near=side*(w*.5-.384);meter(s,near,1.61,close)
            s.box((x+side*.553,-.119,1.795),(.164,.105,.362),'marine');s.sign((x+side*.553,-.173,1.795),.138,.334,'addr'+str(R.randrange(5)))
    else:upper(s,w,d,1,trim,close,style,0)
    drop(s,-side*(w*.5-.192),H,close,trim)
    sides(s,w,d,f,trim,close,street,True)
    return s.done()

def awning(s,w,z,theme,side=.83,straight=False,deep=.877):
    # Roll ends, steel frame, scalloped valance. The slope actually encloses the triangular cheek.
    alt=pick(['claret','marine','teal','sea','navy','peacock','umber','blue','maple'])
    alt=('marine','blue','claret','rust','peacock','blue','tin','olive','burnt','denim')[theme]
    h=.402;n=max(4,round(w/.28))
    def P(x,a):return (x,-.046-deep*sin(a),z-h*(1-cos(a)))
    ts=spread(0,pi*.5,3 if straight else 8)
    if straight:
        def P(x,a):return (x,-.046-deep*a*2/pi,z-h*a*2/pi)
    for i in (-1,1):
        x=w*.5*i
        s.poly([P(x,t) for t in ts]+[(x,-.046,z-h)],alt)
        s.pipe([P(x,t) for t in ts],.024,'iron',6)
        s.beam((x,-.08,z-h-.159),(x,-deep,z-h),.031,.028,'zinc')
    for i in range(n):
        x=-w*.5+i*w/n;X=x+w/n
        mat='flax' if i%2 and theme in (1,4,5,7,9) else alt
        for a,b in zip(ts,ts[1:]):s.poly([P(x,a),P(x,b),P(X,b),P(X,a)],mat)
        y=-.046-deep;zz=z-h
        pts=[(x,y,zz),(x,y,zz-.137)]+[(x+(X-x)*k,y,zz-.137-.049*sin(pi*k)) for k in (.16,.35,.5,.65,.84,1)]
        s.poly(pts+[(X,y,zz)],mat)
        s.pipe(pts[1:],.006,'flax',4)
    s.rod((-w*.5-.035,-deep+.017,z-h),(w*.5+.035,-deep+.017,z-h),.023,'zinc')
    for e in (-1,1):
        s.box((e*w*.22,-.49,z-h-.018),(w*.32,.07,.039),'iron')
        s.rod((e*w*.22-w*.151,-.49,z-h-.047),(e*w*.22+w*.151,-.49,z-h-.047),.014,'tube' if side else 'porcelain')
def blade(s,x,z,key,lit=True):
    y=-.412
    for q in (-.38,.38):s.box((x,-.231,z+q),(.085,.414,.061),'iron')
    s.box((x,y,z),(.223,.541,1.339),'iron')
    s.box((x,y,z),(.231,.503,1.29),'face' if lit else 'ivory')
    for e in (-1,1):
        s.sign((x+e*.117,y,z),.478,1.25,'blade'+str(key),'lit ink' if lit else 'print ink',e*pi*.5)
    s.sign((x,y-.273,z),.194,1.262,'blade'+str(key),'sign ink')
def lantern(s,x,y,z):
    # Hand ribs and paper envelope
    s.rod((x,y,z+.215),(x,y,z+.641),.008,'iron')
    s.ell((x,y,z),(.145,.145,.271),'paper lamp',20,12)
    for q in spread(-.211,.211,12):
        r=.146*sqrt(1-(q/.271)**2);s.ring((x,y,z+q),(0,0,1),r,.0035,'claret',18,4)
    for e in (-1,1):s.rod((x,y,z+e*.208),(x,y,z+e*.255),.093,'lead',13)
    s.sign((x,y-.149,z),.093,.244,'blade2','sign ink')
    s.light('Paper lantern',(x,y-.063,z-.247),None,'ff9664',7,.198,None,'POINT')
def shelves(s,x,width,lit,theme,close):
    # Real book spines, packing, radios and hanging leaflets in front of the deeper dark shop.
    c=pick(['timber','pine','old','iron'])
    s.box((x,-.174,1.158),(width,.118,1.772),'oak')
    for q in (-1,1):s.box((x+q*(width*.5-.025),-.264,1.157),(.044,.232,1.81),c)
    for i in range(5):
        z=.322+i*.351;s.box((x,-.264,z),(width,.224,.03),c)
        if not close:continue
        k=x-width*.5+.045;end=x+width*.5-.049
        while k<end-.064:
            if theme==0:
                w=R.uniform(.026,.075);h=R.uniform(.187,.305)
                dep=R.uniform(.111,.155)
                s.box((k+w*.5,-.253-dep*.5,z+h*.5+.02),(w-.003,dep,h),pick(['peach','brick','ink','blue','pad','slate','marine','pine','ochre','leaflet','ivory','burnt','plum','print','faded','silk']))
                for j in (.049,h-.019):s.box((k+w*.5,-.254-dep,z+j+.011),(w*.72,.005,.009),pick(['flax','chalk','shade','tin']))
            elif theme==1:
                w=R.uniform(.28,.429);h=R.uniform(.159,.257);dep=.172
                if k+w>end:break
                t=k+w*.5
                s.box((t,-.283,z+h*.5+.016),(w-.011,dep,h),pick(['aluminium','ivory','iron','lead']))
                s.box((t-.041,-.377,z+h*.5+.015),(w-.139,.022,h-.039),'dark glass')
                for j in (.067,.112):s.rod((t+w*.5-.052,-.371,z+j),(t+w*.5-.052,-.398,z+j),.016,'black')
                s.box((t+w*.5-.054,-.371,z+h-.015),(.049,.013,.019),'red led')
            else:
                w=R.uniform(.08,.125);h=R.uniform(.186,.261)
                s.rod((k+w*.5,-.312,z+.016),(k+w*.5,-.312,z+h-.043),w*.354,pick(['marine','glass','ivory','umber','iron green','blood' if False else 'burnt']),7)
                s.rod((k+w*.5,-.312,z+h-.044),(k+w*.5,-.312,z+h),w*.162,'brass',6)
                s.sign((k+w*.5,-.315-w*.355,z+h*.51),w*.51,h*.41,'can'+str(R.randint(0,9)),'sign ink')
            k+=w+.006
def store(col,name,o,a,w,d,theme,f=2,street=0,lit=True,close=1,extra=None):
    s=Batch(col,name,o,a)
    H=2.89*f;trim=pick(['brown steel','iron','tin','zinc','lead','oak'])
    c=pick(['plaster','block','dust','tile','old','bluish','rice','pearl','moss'])
    wallfinish(s,w,d,H,c,pick(['oak','stone','iron','marine']),theme%3,close)
    top(s,w,d,H,0 if f>=3 or theme in (1,4,5,6) else (2 if theme==2 else 3 if theme==0 else pick([1,2,3])),trim,close)
    upper(s,w,d,f,trim,close,theme%4,retail=True)
    sides(s,w,d,f,trim,close,street,True)
    drop(s,w*.5-.143,H,close,trim)
    # Header and posts, a shallow arcade separate from the upstairs house.
    frame='oak' if theme in (0,2,3,4) else 'iron'
    s.box((0,-.231,2.472),(w-.117,.51,.27),frame)
    for e in (-1,1):s.box(((w*.5-.247)*e,-.238,1.27),(.168,.492,2.515),frame)
    doorx=1 if theme in (2,3,6) else -1;dw=1.222 if w>4.2 else 1.037
    dx=doorx*(w*.5-.401-dw*.5)
    body=w-dw-.822;cx=-doorx*(dw*.5+.003)
    n=max(1,round(body/1.179));step=body/n
    s.box((0,-.254,.055),(w-.267,.591,.109),'stone')
    s.box((dx,-.261,1.189),(dw,.38,2.163),'brown steel')
    s.box((dx,-.464,1.28),(dw-.088,.038,1.841),pick(['amber glass','glass','pool','black glass','sake']) if lit else 'dark glass')
    s.frame((dx,-.476,1.229),dw,2.158,.056,.058,frame)
    for y in (.37,1.813,2.097):s.box((dx,-.512,y),(dw-.051,.057,.054),frame)
    s.box((dx,-.515,1.21),(.052,.023,2.066),trim)
    for e in (-1,1):s.box((dx+e*.084,-.543,.971),(.026,.053,.281),'nickel')
    s.sign((dx+.25,-.51,1.387),.303,.118,'tube' if lit else 'closed','sign ink')
    if not lit and theme!=1:
        s.box((cx,-.311,1.207),(body,.282,2.183),'iron')
        for j in spread(.225,2.21,35 if close else 18):s.box((cx,-.457,j),(body,.023,.012),'old')
        s.box((cx,-.463,.271),(.126,.035,.063),'black')
        s.sign((cx+.06,-.484,1.489),.346,.527,'poster7')
    else:
        for j in range(n):
            x=cx-body*.5+(j+.5)*step
            s.box((x,-.044,1.206),(step-.02,.081,2.167),pick(['kitchen','amber glass','sake','pool','flat']) if lit else 'dark glass')
            if theme==6:
                # Laundry drums, cast bezels and timers.
                for row in range(2):
                    z=.668+row*.957;s.box((x,-.268,z),(step-.037,.398,.939),'ivory')
                    s.box((x,-.481,z+.354),(step-.102,.034,.127),'iron green')
                    s.rod((x,-.461,z-.058),(x,-.511,z-.058),.302,'silver' if False else 'zinc',22)
                    s.rod((x,-.511,z-.058),(x,-.537,z-.058),.223,'smoke',22)
                    s.ring((x,-.535,z-.058),(0,1,0),.248,.017,'chrome',21,5)
                    for q in range(4):s.box((x-.18+.056*q,-.506,z+.357),(.033,.022,.038),'green led' if not q else 'aluminium')
            elif theme in (0,1,3,7,4):shelves(s,x,step-.057,lit,theme,close)
            else:
                s.box((x,-.307,.516),(step-.037,.42,.765),'timber')
                s.box((x,-.337,.938),(step-.015,.446,.061),'oak')
                for j0 in spread(x-step*.24,x+step*.24,3):
                    s.rod((j0,-.339,.968),(j0,-.339,1.042),.074,'porcelain',9,.115)
                    s.rod((j0,-.339,1.041),(j0,-.339,1.048),.098,'sake',9)
                for q in spread(-step*.37,step*.37,8):s.box((x+q,-.409,1.721),(.026,.043,.971),'oak')
            if theme!=6:
                glx=step*.499
                s.poly([(x-glx,-.535,.385),(x+glx,-.535,.385),(x+glx,-.535,2.254),(x-glx,-.535,2.254)],'glazing')
            s.frame((x,-.495,1.217),step,2.132,.048,.06,trim)
            s.box((x,-.503,1.877),(step,.056,.061),frame)
            s.box((x,-.487,.281),(step-.031,.11,.267),frame)
            if close and theme in (0,1,4,5) and j%2==0:
                px=x-.123;py=-.544;pz=1.454 if j==0 else .837
                s.box((px,py,pz),(.298,.015,.416),'leaflet')
                s.sign((px,py-.011,pz),.284,.407,'poster'+str((j+theme)%8),'sign ink')
    if theme==2 and lit:
        for i in range(4):
            x=dx-dw*.5+(i+.5)*dw/4
            s.box((x,-.641,1.857),(dw/4-.017,.023,.521),'claret')
            if i in (1,2):s.sign((x,-.658,1.89),.125,.265,'blade2','sign ink')
        s.rod((dx-dw*.55,-.639,2.137),(dx+dw*.55,-.639,2.137),.015,'timber')
        lantern(s,dx-dw*.65,-.837,1.748)
    if theme in (5,9):s.box((dx,-.619,2.198),(dw,.276,.174),'face')
    hs=min(.766,w*.181);zz=2.992
    s.box((0,-.305,zz),(w-.429,.532,hs+.074),'lead')
    s.box((0,-.58,zz),(w-.501,.059,hs+.009),'ivory')
    s.sign((0,-.611,zz),w-.534,hs-.012,'shop'+str(theme),'lit ink' if lit and theme not in (0,2,3,4) else ('sign ink' if lit else 'print ink'))
    if close:
        for q in (-.36,.36):
            s.beam((w*q,-.12,zz+hs*.5+.067),(w*q,-.887,zz+hs*.5+.097),.035,.037,'iron')
            s.box((w*q,-.855,zz+hs*.5+.092),(.283,.201,.087),'iron')
            s.tilt((w*q,-.859,zz+hs*.5+.028),(.244,.178,.043),'face' if lit else 'aluminium',ax=.34)
    if theme!=6:awning(s,w-.192,2.63,theme,lit,theme in (2,3,8),R.uniform(.70,.93))
    if lit:
        c1='ffd697' if theme in (0,2,3,4) else 'bce8eb'
        s.light('Display / '+name,(cx,-.649,1.915),(cx,-2.553,.524),c1,38 if close else 19,max(w*.45,1.2),.41)
        if close:s.light('Lintel / '+name,(cx,-.807,2.129),(cx,-.33,.745),c1,16,max(w*.51,1.2),.18)
        if theme in (0,2,3,4) and close:s.light('Signbox / '+name,(.023,-.942,3.382),(0,-.564,2.895),'ffdcab',14,w*.66,.13)
    blade(s,-w*.5+.157,3.621,theme,lit)
    if extra:extra(s)
    return s.done()

def town():
    # The inner block is composed, not randomly parcelled. Shopfront thresholds stagger like a local shotengai.
    store(5,'No.12 • Shizukawa books',(14.742,-5.77,0),-pi*.5,5.35,6.32,0,2,0,True,1)
    store(5,'No.11 • late set meals',(14.63,-10.46,0),-pi*.5,3.18,6.29,2,2,1,True,1)
    house(5,'No.13 • the Imai house',(14.794,.327,0),-pi*.5,5.48,6.3,2,1,'plaster',1,-1,2,forced=-1)
    store(6,'No.14 • coin laundry',(14.70,14.7,0),-pi*.5,5.19,6.32,6,3,1,True,1)
    store(6,'No.15 • radio repair',(14.47,20.11,0),-pi*.5,4.91,6.57,1,2,0,False,1)
    house(6,'No.16 • tiled roofs',(14.68,25.722,0),-pi*.5,5.46,6.05,2,2,'rice',1,-1)
    store(6,'West • coffee house',(2.4,14.85,0),pi*.5,5.31,7.12,4,2,-1,True,1)
    house(7,'West • linen house',(2.61,20.69,0),pi*.5,5.4,7.74,2,3,'timber',1,0,2)
    house(7,'West • Kitamachi flats',(2.2,26.16,0),pi*.5,4.64,7.31,3,0,'bluish',1,1,1)
    store(6,'No.09 • bicycle repairs',(14.695,-23.5,0),-pi*.5,5.716,6.1,8,2,-1,False,1)
    house(7,'No.08 • Sugita house',(14.48,-30.58,0),-pi*.5,6.686,6.22,2,3,'tile',1,1,0)
    store(6,'West • produce',(2.38,-23.49,0),pi*.5,5.716,7.32,7,2,1,False,1)
    house(7,'West • third block',(2.42,-30.58,0),pi*.5,6.686,7.24,3,0,'block',1,-1,1)
    # Four irregular north-south streets, with service courts behind shop houses.
    serial=0
    for j,(y,Y) in enumerate(BLOCKS):
        for k,(x,a,wid,col) in enumerate([(-19.23,pi*.5,8.3,10),(-13.05,-pi*.5,7.05,10),(28.097,pi*.5,6.06,11),(34.57,-pi*.5,8.66,11),(2.586,pi*.5,7.4,8),(14.57,-pi*.5,6.22,9)]):
            if k in (4,5) and j in (1,2,3):continue
            if k==2 and j==3:continue # playlot
            if k==3 and j==2:continue # payment court
            split=(y+Y)*.5+R.uniform(-.74,.74)
            for p,(lo,hi) in enumerate([(y,split),(split,Y)]):
                serial+=1;near=1 if (j in (1,2,3) or k in (4,5)) else 0
                margin=R.uniform(.42,.83);width=hi-lo-margin
                x0=x+R.uniform(-.17,.19);side=(1 if p else -1)*(1 if a>0 else -1)
                if (k,j,p) in [(2,2,1),(1,2,1),(3,3,0),(0,2,0)]:
                    if k==2:
                        store(col,'Backstreet • rice merchant',(x0,(hi+lo)*.5,0),a,width,wid,3,2,side,False,1)
                    elif k==1:store(col,'Backstreet • dry cleaner',(x0,(hi+lo)*.5,0),a,width,wid,5,2,side,False,1)
                    elif k==3:store(col,'Backstreet • barber',(x0,(hi+lo)*.5,0),a,width,wid,9,2,side,True,1)
                    else:house(col,'Backstreet • timber inn',(x0,(hi+lo)*.5,0),a,width,wid,2,2,'timber',1,side,2)
                else:
                    f=pick([2,2,2,2,3,3,4] if k in (0,3) else [2,2,2,2,3])
                    house(col,'Block %02d • plot %02d'%(j+1,serial),(x0,(hi+lo)*.5,0),a,width,wid*R.uniform(.88,1),f,None,None,near,side)
    progress('Individually parcelled ward '+str(COUNT))
