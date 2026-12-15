"""Walkable fabric. No panel under the neighbouring apartment module. Drainage falls, sloped crossings and water film."""
from shire import *
RR=random.Random(9415)
SIDEWALKS=[(-52,-18.95),(-13.55,5.10),(10.50,49.4)]
BLOCKS=[(-50.7,-37.85),(-34.22,-20.35),(-12.32,3.93),(11.78,28.8),(32.4,48.25)]
CROSS=(-16.25,7.80)
CUTS=[-36,-20.42,-12.08,3.60,12.0,30.6]
def ramp(s,x0,x1,y0,y1,t00,t10,t11,t01,m,b=-.084):
    s.oct([(x0,y0,b),(x1,y0,b),(x1,y1,b),(x0,y1,b),(x0,y0,t00),(x1,y0,t10),(x1,y1,t11),(x0,y1,t01)],m)
def manhole(s,x,y,z,r=.316,near=True):
    z+=.002
    s.rod((x,y,z-.016),(x,y,z),r+.033,'iron',40)
    s.rod((x,y,z),(x,y,z+.002),r+.012,'black',36)
    s.rod((x,y,z+.002),(x,y,z+.003),r,'oxide',36)
    for t in (.34,.90):s.ring((x,y,z+.004),(0,0,1),r*t,.004,'iron',29,5)
    if not near:return
    for k in range(15):
        a=tau*k/15
        for j in range(3):
            ang=a+t*.1+j*.09;rad=r*(.44+.153*j)
            s.tilt((x+cos(ang)*rad,y+sin(ang)*rad,z+.005),(.032,.013,.004),'iron',az=ang+.65)
    for e in (-1,1):s.tilt((x+e*r*.89,y,z+.005),(.024,.063,.004),'black')
    for k in range(6):
        u=tau*k/6;s.rod((x+r*.12*cos(u),y+r*.12*sin(u),z+.003),(x+r*.12*cos(u),y+r*.12*sin(u),z+.007),.019,'iron',7)
def grate(s,x,y,z,large=False):
    w,d=(.48,.42) if large else (.24,.52)
    s.box((x,y,z-.001),(w,d,.009),'iron')
    s.box((x,y,z+.003),(w-.015,d-.022,.003),'black')
    for t in spread(y-d*.5+.024,y+d*.5-.024,13):s.box((x,t,z+.006),(w-.016,.013,.006),'iron')
    for dx in (-1,1):s.box((x+dx*w*.19,y,z+.007),(.007,d-.014,.007),'zinc')
def wall(s,p0,p1,h=1.28,near=True,cap='block',mat='block'):
    d=Vector(p1)-Vector(p0);length=d.length
    if length<.2:return
    norm=Vector((-d.y,d.x,0.)).normalized();d.normalize()
    p=Vector(p0);q=Vector(p1)
    def row(a,b,z,w,depth,m):
        s.beam(p+d*a+Vector((0,0,z)),p+d*b+Vector((0,0,z)),w,depth,m)
    row(0,length,h*.5,h-.03,.128,'old')
    if near:
        n=max(2,round(h/.19));dh=(h-.04)/n
        for i in range(n):
            step=length/max(1,round(length/.40));t=0
            while t<length-.001:
                j=min(length,t+(step/2 if i%2 and t==0 else step))
                if j>t+.02:row(t+.003,j-.003,.012+(i+.5)*dh,dh-.006,.15,RR.choice([mat]*5+['stone']))
                t=j
    row(-.012,length+.012,h-.006,.051,.189,cap)
    row(-.005,length+.005,.07,.125,.17,'stone')
    for t in spread(.085,length-.085,max(2,round(length/2.5)+1)):
        row(t-.073,t+.073,h*.5,h-.049,.178,'stone')
def cut_edge(y):
    d=min(abs(y-v) for v in CUTS)
    return -.06*max(0,min(1,(1.37-d)/.36))
def mark(s,a,b,w,z,m='white line',wear=True):
    x1,y1=a;x2,y2=b;v=Vector((x2-x1,y2-y1,0));n=Vector((-v.y,v.x,0)).normalized();d=v.length
    if not wear:
        s.beam((x1,y1,z-.0005),(x2,y2,z-.0005),.002,w,m);return
    t=0;p=Vector((x1,y1,z))
    while t<d-.03:
        t2=min(d,t+RR.uniform(.77,3.3))
        def pt(x,e):return tuple(p+v*x/d+n*(e*w*.5*RR.uniform(.90,1.0)))
        s.poly([pt(t,-1),pt(t2,-1),pt(t2,1),pt(t,1)],m)
        t=t2+RR.choice([.003,.005,.023,.016])
def walking():
    s=Batch(1,'Continental sub-base / footprint rebate')
    for a,b,c,d in [(-115,-5,-120,120),(2.216,129,-120,120),(-5,2.216,-120,-9.20),(-5,2.216,2.574,120)]:
        s.slab(a,b,c,d,-.088,.19,'soil')
    s.done()
    p=Batch(1,'Driveways and back lanes')
    # Flat paving between the four through-streets. Side streets bypass the national road.
    for lo,hi in SIDEWALKS:
        for x,X in ((-36,-17.90),(-17.90,-14.5),(-14.5,3.72),(13.16,29.45),(29.45,33.1),(33.1,50)):
            lane=round(X-x,3)<4
            if lo<-9.2 and hi>2.574 and x==-14.5:
                for a,b,y,Y in [(x,-5,lo,hi),(2.216,X,lo,hi),(-5,2.216,lo,-9.2),(-5,2.216,2.574,hi)]:
                    p.slab(a,b,y,Y,0,.081,'aggregate')
            else:
                z=0
                crosscuts=[lo,hi]
                for k in [-36,30.6]:
                    if lo<k<hi:crosscuts.extend([k-1.7,k+1.7])
                crosscuts.sort()
                for a,b in zip(crosscuts,crosscuts[1:]):
                    p.slab(x,X,a,b,0,.081,'drive' if lane or b-a<3.8 else 'aggregate')
            if lane:
                for k in (x+.11,X-.11):
                    p.slab(k-.11,k+.11,lo,hi,.001,.011,'gully')
                    for y in spread(lo+.9,hi-.9,max(3,round((hi-lo)/5))):grate(p,k,y,.001)
                for y in spread(lo+1.9,hi-1.9,max(2,round((hi-lo)/13))):manhole(p,(x+X)*.5+.44,y,.001,.26,False)
    p.done()
    s=Batch(1,'Main street / puddled travel surface')
    walkm=['walk','walkB','walkC','walkD','walkE']
    for j,(lo,hi) in enumerate(SIDEWALKS):
        s.slab(5.98,10.82,lo,hi,-.06,.024,'asphalt')
        for side in (0,1):
            nose=5.72 if side==0 else 11.08
            a,b=(3.72,5.15) if side==0 else (11.65,13.16)
            w=Batch(1,('Sunset side' if side==0 else 'Shop side')+' / hand-set paving · %s'%j)
            w.slab(a,b,lo,hi,-.009,.074,'seam')
            # Real units and fine gaps rather than a grid printed on asphalt.
            n=round((hi-lo)/.82);h=(hi-lo)/n;dx=(b-a)/3
            for k in range(3):
                y=lo;start=k%2
                while y<hi-.004:
                    Y=min(y+h*(.5 if start else 1),hi);start=False
                    w.slab(a+k*dx+.002,a+(k+1)*dx-.002,y+.002,Y-.002,0,.012,RR.choice(walkm));y=Y
            w.done(.0016)
            w=Batch(1,('Western' if side==0 else 'Eastern')+' ramps · %s'%j)
            ox=1 if side==0 else -1
            rim=[lo,hi]+[k+q for k in CUTS for q in (-1.37,-1.01,1.01,1.37) if lo+.05<k+q<hi-.05]
            rim.sort()
            for g,h in zip(rim,rim[1:]):
                steps=spread(g,h,max(2,int(round((h-g)/.89))+1))
                for y,Y in zip(steps,steps[1:]):
                    a0=cut_edge(y);a1=cut_edge(Y)
                    # Adjacent pieces meet on a common sloping edge.
                    for l,u,m in [(0,.295,'walkC'),(.295,.405,'walkD'),(.405,.57,'kerb')]:
                        xs=nose-ox*(.57-l);xe=nose-ox*(.57-u)
                        L0=a0*l/.57;L1=a1*l/.57;U0=a0*u/.57;U1=a1*u/.57
                        if xs<xe:ramp(w,xs,xe,y,Y,L0,U0,U1,L1,m)
                        else:ramp(w,xe,xs,y,Y,U0,L0,L1,U1,m)
                    x,X=sorted((nose,nose+.26*ox))
                    w.slab(x,X,y,Y,-.06,.025,RR.choice(['gully','stone','gully']))
                    if RR.random()<.14:grate(w,nose+.13*ox,(y+Y)*.5,-.06)
            w.done()
            line=nose+ox*.48
            y=lo+.4
            for cut in sorted(k for k in CUTS if lo<k<hi):
                if cut-1.3>y:mark(s,(line,y),(line,cut-1.3),.113,-.0575)
                y=cut+1.3
            if hi-.35>y:mark(s,(line,y),(line,hi-.35),.113,-.0575)
    for cy in CROSS:
        y0=cy-2.70;y1=cy+2.70
        s.slab(-36,50,y0,y1,-.06,.024,'asphalt')
        for x,X in [(-36,5.72),(11.08,50)]:
            for sign in (-1,1):
                y=cy+2.7*sign
                # Drain at the toe. Ramps sit on top of the tarmac; sidewalk remains level at y=4.4.
                breaks=[x,X]
                for key in [-16.2,4.65,12.10,31.25]:
                    breaks+=[key+v for v in [-1.53,-1.06,1.06,1.53] if x+.1<key+v<X-.1]
                breaks.sort()
                def end(t):return -.06*min(1,max(0,(1.53-min(abs(t-v) for v in [-16.2,4.65,12.10,31.25]))/.47))
                for t,T in zip(breaks,breaks[1:]):
                    a,b=end(t),end(T)
                    if sign<0:ramp(s,t,T,y,y+.42,0,0,b,a,'kerb',-.068)
                    else:ramp(s,t,T,y-.42,y,a,b,0,0,'kerb',-.068)
                for q in spread(x+.42,X-.42,max(2,round((X-x)/5))):grate(s,q,y-sign*.65,-.06)
                mark(s,(x+.5,y-sign*.91),(X-.5,y-sign*.91),.085,-.058)
        for i in range(7):
            xx=6.10+i*.76
            for dy in (-4.20,4.2):
                mark(s,(xx,cy+dy-.92),(xx,cy+dy+.92),.36,-.0568,'white line',False)
        for e,xx in [(-1,4.65),(1,12.10)]:
            for y in spread(cy-1.90,cy+1.9,6):mark(s,(xx-.83,y),(xx+.83,y),.36,-.0565,'white line',False)
        for yy,x in [(cy-6.0,6.30),(cy+6,8.53)]:
            mark(s,(x,yy),(x+1.95,yy),.235,-.0564,'white line',False)
        for xx,y in [(2.96,cy+.10),(13.81,cy-1.77)]:mark(s,(xx,y),(xx,y+1.67),.195,-.0564,'white line',False)
    for x,y in [(8.9,.35),(7.66,-9.9),(9.15,9.41),(8.0,18.61),(7.95,33.31),(9.22,45.3),(7.75,-28.7),(8.98,-42.9),(19.4,7.92),(-4.3,6.82),(-10.1,-15.55),(27.8,-17.04),(20.35,-15.94),(35.59,7.53)]:
        manhole(s,x,y,-.06,.294,abs(y)<22)
    s.done()
    s=Batch(1,'After the shower · asphalt scars, pools and reflected light')
    for i in range(37):
        x=RR.choice([6.04,10.76,10.79])+RR.uniform(-.10,.10);y=RR.uniform(-50,48)
        if min(abs(y-v) for v in CROSS)<5.3:continue
        a=RR.uniform(.024,.088);b=RR.uniform(.12,.719)
        pts=[]
        for j in range(28):
            p=tau*j/28;scale=RR.uniform(.66,1.09);pts.append((x+a*cos(p)*scale+.023*sin(p*7),y+b*sin(p)*scale,-.0586+.00012*(i%5)))
        s.poly(pts,'rain')
    for x,y,dx,dy in [(9.34,-6.02,.46,3.1),(10.02,-2.18,1.15,1.37),(7.05,1.21,.55,1.2),(6.57,-8.22,.4,1.35),(16.38,8.35,3.52,.32),(8.8,15.21,.9,2.31),(6.4,-26.24,.28,2.9)]:
        s.slab(x-dx*.5,x+dx*.5,y-dy*.5,y+dy*.5,-.05801,.006,'resurfaced')
        for e in (-1,1):mark(s,(x+dx*.5*e,y-dy*.5),(x+dx*.5*e,y+dy*.5),.023,-.057,'road tar')
    for i in range(124):
        x=RR.uniform(6,10.8);y=RR.uniform(-46,47)
        if min(abs(y-v) for v in CROSS)<5.4:continue
        a=RR.random()*tau;wx=cos(a)*.092;wy=sin(a)*.092
        pts=[(x,y,-.0593)]
        for _ in range(RR.randint(4,18)):
            x+=wx+RR.uniform(-.043,.043);y+=wy+RR.uniform(-.043,.043)
            if x>10.8 or x<6:break
            pts.append((x,y,-.0593))
        if len(pts)>1:s.pipe(pts,RR.uniform(.002,.005),'road tar',4)
    s.done()
    s=Batch(4,'Gate threshold · stone flags and shallow gutter')
    # Exactly meet the existing sill; larger pavers remain above the sanded sub-base.
    for k in range(5):
        x=2.216+k*(3.72-2.216)/5
        for j in range(4):
            y=-7.98+j*.415
            s.slab(x+.001,x+.299,y+.001,y+.412,.001,.025,RR.choice(['walkB','walkC','walk','kerb']))
    for k in (-9.15,-6.08,-4.8,-3.29,-1.91,-.61,.67,2.07):
        if k<-8.02 or k>-6.30:grate(s,3.557,k,.001)
    s.done(.0015)
    progress('Connected paved network / 4 + 2 through-routes')
