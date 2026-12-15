"""Branch, subbranch, twig and leaf; authored tree shapes shared at varied rotation, never billboard cards."""
from shire import *
R=random.Random(5663);P=R.choice
pal=[['leaf','leaf','ivy','jade','grass','bud','olive'],['grass','ivy','topiary','leaf','bottle','jade','lichen'],['leaf','maple','olive','rustleaf','goldleaf','maple','petal'],['bud','leaf','grass','jade','lichen','olive','leaf']]
def leaf(s,p,d,l,w,m,tilt=0,fold=True):
    axis=Vector(d).normalized();u,v,_=basis(axis)
    side=(u*cos(tilt)+v*sin(tilt))*w*.5
    p=Vector(p);v=axis*l
    root=p;tip=p+v;left=p+v*.48-side;right=p+v*.48+side
    if fold:
        mid=p+v*.59;mid.z+=.23*w
        s.poly([root,left,tip,mid],m);s.poly([root,mid,tip,right],m)
    else:s.poly([root,left,tip,right],m)
def crown(s,p,r,c,amount=144,wide=1):
    # A separate irregular core dies away beneath hundreds of small articulated leaf planes.
    s.ell(p,(r*.606*wide,r*.597,r*.532),P(c[:-2]),8,5,R)
    p=Vector(p)
    for j in range(amount):
        a=R.random()*tau;z=R.uniform(-1,1);xy=sqrt(max(.001,1-z*z));v=Vector((xy*cos(a),xy*sin(a),z))
        v.x*=wide;v.z*=.817
        l=r*R.uniform(.215,.387)
        base=p+v*r*R.uniform(.558,.967)
        d=v+Vector((R.uniform(-.37,.37),R.uniform(-.37,.37),R.uniform(-.659,.097)))
        leaf(s,base,d,l,l*R.uniform(.371,.741),P(c if v.z>.012 else c[:-1]),R.random()*pi,j%4==0)
def tree(o,key,h,breadth,palindex=0,style=0):
    s=Batch(17,'Crown profile • '+key,o);c=pal[palindex]
    height=h*.736
    x=R.uniform(-.11,.11);y=R.uniform(-.09,.09)
    pts=[(0,0,-.024),(.014,-.019,h*.11),(x*.7,y*.5,h*.26),(x+.079,y-.028,h*.424),(x-.041,y+.039,h*.518),(x+.116,y+.072,height)]
    s.pipe(pts,h*.031 if h>2 else .039,'bark',8,rend=.029)
    for k in range(6):
        a=tau*k/6+R.uniform(-.25,.25);s.rod((0,0,h*.095),(cos(a)*.286,sin(a)*.286,.021),.064,'oak',6,.027)
    for j in range(10 if h>3 else 7):
        a=j*2.397+R.uniform(-.43,.36)
        ii=2+(j%3)
        origin=Vector(pts[ii]);unit=Vector((cos(a),sin(a),0))
        length=breadth*R.uniform(.48,.84)*(1-.097*(j%3))
        mid=origin+unit*length*.56;mid.z+=h*R.uniform(.065,.132)
        tip=origin+unit*length;tip.z=h*(.602+.096*(j%3)+R.uniform(-.05,.058))
        s.pipe([origin,mid,tip],.015*h,'bark',7,rend=.017)
        for q in (-1,1):
            u=Vector((-sin(a)*q,cos(a)*q,0))
            t=tip+u*breadth*R.uniform(.11,.27)+unit*breadth*.069
            t.z+=R.uniform(.028,.193)*h
            s.pipe([mid,tip+u*.042,t],.008*h,'oak',5,rend=.007)
            crown(s,t,breadth*R.uniform(.291,.49),c,147 if h>3.9 else 107)
    for j in range(3):
        a=tau*j/3+.31
        tip=Vector((cos(a)*breadth*.232,sin(a)*breadth*.24,h*R.uniform(.836,.929)))
        s.rod(pts[-1],tip,.024,'bark',5,.008);crown(s,tip,breadth*.496,c,174)
    return s.done(reuse=key)
def bush(o,key,sz,c):
    s=Batch(17,'Clipped growth • '+key,o)
    for j in range(7):
        a=j*2.39;d=sz*R.uniform(.133,.466);p=(d*cos(a),d*sin(a),sz*R.uniform(.33,.739))
        s.rod((0,0,0),p,.021,'bark',5,.009)
        crown(s,p,sz*R.uniform(.239,.509),pal[c],118)
    s.done(reuse=key)
def planter(o,key,style,c,flowers=True):
    s=Batch(17,'Planter • '+key,o)
    if style==0:
        s.rod((0,0,.006),(0,0,.227),.104,'brick',16,.153)
        s.rod((0,0,.218),(0,0,.258),.168,'brickLight',16)
        s.rod((0,0,.256),(0,0,.26),.149,'soil',16)
        count=1;top=.258;rad=.201
    else:
        s.box((0,0,.109),(.554,.228,.217),'ivory' if style==1 else 'timber')
        s.box((0,0,.218),(.585,.254,.043),'enamel' if style==1 else 'pine')
        s.box((0,0,.243),(.539,.212,.015),'soil')
        count=3;top=.248;rad=.143
    for i in range(count):
        x=(i-(count-1)*.5)*.173
        for j in range(35 if count==1 else 19):
            a=j*2.399+i;h=R.uniform(.037,.38 if not style else .209)
            u=Vector((cos(a),sin(a),0));base=Vector((x,0,top))+u*R.uniform(0,.058)
            p=base+u*rad*R.uniform(.16,.593)+Vector((0,0,h))
            s.rod(base,p,.0027,'ivy',4,.0016)
            leaf(s,p,u+Vector((0,0,R.uniform(-.324,1.05))),R.uniform(.083,.179),R.uniform(.034,.101),P(pal[c]),R.random()*pi,True)
            if flowers and j%4==0:
                col=P(['peach','petal','silk','rustleaf'])
                for k in range(5):
                    v=Vector((cos(k*tau/5),sin(k*tau/5),.35))
                    leaf(s,p,v,.036,.026,col,a,False)
                s.ell(p,(.013,.013,.011),'goldleaf',5,3)
    s.done(reuse=key)
def scatter():
    s=Batch(17,'After rain / leaves pulled to the gutter')
    for i in range(563):
        if i<311:
            y=R.uniform(-31.7,29.98);x=P([5.81,10.96])+R.uniform(-.064,.064)
            if min(abs(y-t) for t in (-16.25,7.8))<4.8:continue
            z=-.058
        elif i<432:
            x=P([3.853,12.982])+R.uniform(-.212,.211);y=R.uniform(-11.8,3.81);z=.003
        else:x=R.uniform(22.4,28.682);y=R.uniform(12.9,27.3);z=.037
        a=R.uniform(0,tau);L=R.uniform(.023,.087)
        leaf(s,(x,y,z),(cos(a),sin(a),.039),L,L*.51,P(['olive','lichen','rustleaf','bark','goldleaf','slip','maple']),pi*.5+R.uniform(-.058,.058),True)
    s.done()
def main():
    tree((22.778,13.197,.019),'zelkova',6.286,1.668,1)
    tree((27.906,25.845,.023),'ginkgo',5.893,1.603,3)
    tree((23.178,25.782,.021),'maple',4.513,1.391,2)
    tree((-2.601,-10.741,.005),'plum',4.146,1.069,0)
    tree((2.56,3.43,.006),'narrow',3.81,.846,1)
    bush((2.947,-2.622,.339),'azalea',.621,0)
    bush((2.986,-2.074,.339),'boxwood',.696,1)
    bush((2.94,-1.337,.339),'tipped',.697,3)
    planter((13.828,-8.546,.006),'ceramic',0,3)
    planter((13.857,-9.068,.004),'long box',1,0)
    planter((13.846,-.022,.004),'wood trough',2,1,False)
    planter((13.806,.422,.006),'iris',0,0,False)
    for name,x,y,scale in [
        ('plum',-2.134,3.232,.735),('narrow',.636,3.217,.812),('ginkgo',-4.294,-10.644,.766),
        ('narrow',27.053,12.817,.705),('plum',22.834,21.734,1.04),('narrow',24.368,27.831,.936),('narrow',28.108,22.524,.711),
        ('maple',35.748,2.481,.872),('zelkova',42.55,2.641,.632),('plum',43.012,-11.394,.732),
        ('narrow',13.564,17.536,.752),('plum',3.312,17.766,.729),('narrow',3.227,21.982,.64),('narrow',13.963,27.762,.687),
        ('narrow',13.527,-25.982,.704),('plum',3.034,-27.028,.742),('narrow',13.593,-31.681,.661),
        ('narrow',27.826,3.388,.792),('plum',25.064,3.382,.739),('narrow',-11.737,3.374,.689),
        ('narrow',-18.063,3.216,.648),('narrow',-13.61,-10.913,.643),('plum',-14.289,-27.621,.837)
    ]:place(name,(x,y,.021 if 22<x<29 and 11.8<y<28.8 else .004),R.random()*tau,scale)
    for k in range(5):
        for j in range(14):
            if k in (0,1):x=-28.721 if k==0 else 44.405;y=-47.71+j*7.1
            elif k==2:x=-30+j*6.62;y=-57.461+R.uniform(-.8,.4)
            elif k==3:x=-31+j*6.07;y=60.471
            else:x=P([-31.48,46.472]);y=R.uniform(-41,44)
            if min(abs(y-v) for v in (-16.25,7.80,30.60,-36))<3.39:continue
            place(P(['zelkova','maple','ginkgo','plum']),(x,y,0),R.random()*tau,R.uniform(.72,1.211))
    for k in range(6):place(P(['boxwood','azalea','tipped']),(2.964,-.753+k*.539,.341),R.random()*tau,R.uniform(.78,1.142))
    for i in range(9):
        for j in range(4):
            x,y,ax,ay=[(22.12,15.07,.0,.631),(22.148,18.001,0,.644),(22.182,23.616,0,.705),(25.631,27.922,.666,0),(-4.191,3.139,.671,0),(-4.928,-11.539,.653,0),(-.25,-11.51,.63,0),(35.632,3.073,.696,0),(34.663,-11.641,.609,0)][i]
            place(P(['boxwood','azalea','tipped']),(x+ax*j,y+ay*j,.014),R.random()*tau,R.uniform(.81,1.21))
    for x,y,k,theta,sz,z in [
        (3.339,-6.006,'ceramic',.483,.84,.005),(3.184,-8.613,'iris',.75,1.159,.006),
        (3.372,-8.969,'ceramic',-.643,.94,.004),(3.211,-3.552,'long box',pi*.5,1.024,.006),
        (3.31,2.641,'ceramic',-.3,1.089,.006),(13.743,2.048,'long box',pi*.5,1.074,.006),
        (13.891,2.763,'ceramic',.66,.885,.004),(13.167,-3.509,'iris',.221,.83,.003),
        (13.856,-11.803,'wood trough',pi*.5,1,.006),(13.748,12.368,'wood trough',pi*.5,.974,.005),
        (13.848,16.998,'ceramic',-.46,.924,.006),(3.444,12.765,'wood trough',pi*.5,.97,.005),
        (3.43,13.353,'iris',-.38,1.1,.005),(14.132,3.252,'long box',0,1.13,.005),
        (16.266,3.677,'ceramic',0,.919,.005),(16.738,3.684,'long box',0,.962,.006),
        (18.118,11.565,'wood trough',0,.93,.005),(17.669,11.57,'ceramic',0,.823,.004)
    ]:place(k,(x,y,z),theta,sz)
    for x,xdir in [(-18.414,1),(-14.006,-1),(3.171,1),(13.617,-1),(28.925,1),(33.961,-1)]:
        for j in range(13):
            y=R.uniform(-48.5,46.2)
            if any(abs(y-k)<3.33 for k in (-16.25,7.8,30.6,-36)) or -13.3<y<18.9:continue
            place(P(['ceramic','long box','iris','wood trough']),(x,y,.004),xdir*pi*.5+R.uniform(-.104,.139),R.uniform(.71,1.14))
    scatter();progress('Layered foliage / garden edges and gutter leaf fall')
