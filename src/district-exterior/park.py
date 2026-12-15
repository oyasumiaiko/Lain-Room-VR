"""Shizukawa municipal children's lot: open pathways, water spigot, bench, swings, climbing grid and slide."""
from shire import *
from streets import wall
def fence(s,p,q,h=1.17):
    p,q=Vector(p),Vector(q)
    d=q-p;L=d.length;up=Vector((0,0,1))
    for t in spread(0,1,round(L/1.52)+1):
        v=p+d*t;s.rod(v,v+up*h,.029,'iron green',8)
        s.rod(v+up*h,v+up*(h+.044),.038,'teal',8)
    for z in (.097,h):s.rod(p+up*z,q+up*z,.024,'iron green',7)
    n=round(L/.161)
    for u in range(-6,n):
        a=max(0,-u);b=min(6,n-u)
        if b<=a:continue
        for sign in (-1,1):
            def t(k):return p+d*((u+k)/n)+up*(.099+(h-.099)*(k/6 if sign>0 else (6-k)/6))
            s.rod(t(a),t(b),.004,'iron green',4)
def bench(o,a,k):
    s=Batch(18,'Faded bench '+str(k),o,a)
    for x in (-.651,.651):
        s.pipe([(x,-.173,.011),(x,-.163,.362),(x,-.122,.402),(x,.181,.402),(x,.279,.453),(x,.38,.918)],.031,'iron green',8)
        s.rod((x,.208,.013),(x,.196,.403),.036,'teal',8)
        for y in (-.173,.208):s.box((x,y,.029),(.098,.137,.058),'zinc')
    for y in spread(-.173,.222,5):
        s.box((0,y,.443),(1.858,.089,.04),'pine')
        for x in (-.65,.65):s.rod((x,y,.463),(x,y,.471),.009,'nickel',6)
    for y,z in [(.296,.666),(.336,.828)]:s.tilt((0,y,z),(1.856,.036,.139),'timber',ax=-.20)
    s.done(.005)
def main():
    s=Batch(18,'Park foundations and lattice')
    s.slab(21.548,29.006,11.871,28.361,.020,.074,'sand')
    s.slab(24.08,25.488,11.9,16.93,.025,.009,'aggregate')
    s.slab(25.492,29.008,15.588,16.931,.025,.009,'aggregate')
    s.slab(24.078,25.488,16.933,26.873,.024,.009,'aggregate')
    for a,b in [((21.638,11.93),(21.638,28.274)),((21.638,28.274),(28.916,28.274)),((21.638,11.93),(23.977,11.93)),((25.661,11.93),(28.916,11.93)),((28.916,11.93),(28.916,15.447)),((28.916,17.078),(28.916,28.274))]:fence(s,(*a,.02),(*b,.02))
    for x in (25.819,26.836):s.box((x,11.949,1.01),(.063,.078,1.972),'iron green')
    s.box((26.321,11.948,1.729),(1.466,.139,.564),'marine');s.sign((26.321,11.874,1.729),1.418,.519,'park','sign ink')
    for x,y in [(22.538,16.843),(28.197,23.685)]:
        s.rod((x,y,.02),(x,y,3.337),.055,'iron green',10,.039)
        s.rod((x,y,3.326),(x,y,3.391),.173,'iron',10)
        s.ell((x,y,3.558),(.171,.171,.224),'cream led',12,6)
        s.rod((x,y,3.677),(x,y,3.822),.247,'oxide',12,.036)
        s.light('Playlot lamp',(x,y,3.383),None,'ffdaa6',91,.274,None,'POINT')
    s.done()
    bench((23.01,18.341,.02),pi*.5,1)
    bench((26.606,13.359,.02),pi,2)
    bench((26.744,26.781,.02),0,3)
    s=Batch(18,'Swings / iron tube with paired safety chains',(27.171,19.138,.02))
    for x in (-1.18,1.18):
        for y in (-.848,.848):
            s.rod((x,y,0),(x,0,2.059),.047,'teal',9)
            s.rod((x,y,.001),(x,y,.107),.084,'stone',10)
        s.rod((x,-.447,1.012),(x,.447,1.012),.031,'teal')
    s.rod((-1.238,0,2.062),(1.238,0,2.062),.057,'yellow',9)
    for x in (-.546,.546):
        s.box((x,0,.446),(.487,.221,.048),'burnt');s.box((x,0,.409),(.451,.191,.031),'lead')
        for e in (-1,1):
            u=x+.205*e
            s.ring((u,0,2.056),(1,0,0),.078,.018,'iron',12,5)
            for j in range(25):
                z=.531+j*.0593
                s.ring((u,0,z),(1,0,0) if j%2 else (0,1,0),.035,.005,'zinc',8,4)
            s.rod((u,0,.437),(u,0,.545),.011,'iron',6)
    s.done(.003)
    s=Batch(18,'Slide / broad welded chute',(27.021,23.53,.02),pi*.5)
    s.box((.85,0,1.436),(.718,.673,.077),'burnt')
    for q in (-1,1):
        for x in (.578,1.167):s.rod((x,q*.293,0),(x,q*.293,1.462),.036,'blue')
        s.pipe([(1.842,q*.307,0),(1.2,q*.307,1.459),(1.163,q*.309,1.893),(1.077,q*.309,1.961),(.491,q*.309,1.961),(.399,q*.309,1.723),(.399,q*.309,1.394)],.024,'carmine')
        s.pipe([(.518,q*.317,1.556),(.216,q*.317,1.407),(-1.648,q*.317,.344),(-1.933,q*.317,.277),(-2.257,q*.317,.277)],.054,'yellow',9)
    for j in spread(0,1,8):
        x=1.802-j*.531;s.box((x,0,.168+j*1.16),(.119,.606,.044),'teal')
    for a,b in zip([(.53,1.466),(.28,1.35),(-1.672,.238),(-1.918,.184)],[ (.28,1.35),(-1.672,.238),(-1.918,.184),(-2.243,.184)]):
        s.beam((a[0],0,a[1]),(b[0],0,b[1]),.052,.591,'nickel')
    for e in (-1,1):s.rod((-2.12,e*.22,0),(-2.12,e*.22,.177),.024,'blue')
    s.done()
    s=Batch(18,'Jungle gym / painted rail',(23.254,23.472,.02))
    for x in (-.56,0,.56):
        for y in (-.56,0,.56):s.rod((x,y,0),(x,y,1.719),.023,'teal',7)
        for z in (.551,1.119,1.702):
            s.rod((x,-.56,z),(x,.56,z),.022,'yellow',7)
            s.rod((-.56,x,z),(.56,x,z),.022,'poppy',7)
    s.done()
    s=Batch(18,'Cold tap / slatted drain',(23.235,15.282,.024))
    s.box((0,0,.423),(.241,.274,.789),'block')
    s.box((0,0,.819),(.443,.396,.112),'porcelain')
    s.ell((0,-.015,.874),(.186,.139,.013),'rain',14,4)
    s.pipe([(0,.136,.852),(0,.136,.954),(0,.063,.984),(0,-.033,.975),(0,-.044,.931)],.017,'chrome',8)
    s.rod((-.074,.129,.912),(.074,.129,.912),.01,'nickel',7)
    for j in range(8):s.box((-.142+.041*j,-.294,.017),(.019,.179,.034),'iron')
    s.done()
    progress('Playlot with southern and eastern pedestrian gates')
