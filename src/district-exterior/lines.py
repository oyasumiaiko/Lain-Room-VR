"""Concrete distribution poles, service leads, telephone overbuild, tension hardware, mercury and tungsten pools."""
from shire import *
R=random.Random(3970)
def bell(s,x,y,z,up=1,rich=True):
    s.rod((x,y,z-.024*up),(x,y,z+.264*up),.026,'iron',7)
    for j in range(3 if rich else 1):
        t=z+.072*up+j*.052*up
        s.rod((x,y,t),(x,y,t+.041*up),.085-j*.004,'porcelain',9,.051)
    s.rod((x,y,z+.211*up),(x,y,z+.244*up),.045,'porcelain',8)
def lantern(s,direction,z,warm,near,watts=1):
    # Local side pole arm, stamped flange, a gently elliptical bowl and twin tubes.
    d=direction
    s.pipe([(d*.09,0,z-.372),(d*.246,0,z-.292),(d*.568,0,z-.072),(d*.758,0,z-.012),(d*1.068,0,z)],.041,'zinc',8)
    s.rod((d*.096,0,z-.644),(d*.712,0,z-.044),.013,'iron',6)
    for r in (.614,.378):s.rod((0,0,z-r-.049),(0,0,z-r+.032),.157,'iron',10)
    x=d*1.118
    s.ell((x,0,z-.04),(.443,.185,.114),'iron green' if warm else 'tin',14,7)
    s.box((x,0,z-.098),(.746,.312,.078),'iron')
    s.ell((x,0,z-.134),(.365,.153,.071),'street lamp' if warm else 'mercury',14,7)
    if near:
        for e in (-1,1):s.rod((x-.28,e*.052,z-.174),(x+.28,e*.052,z-.174),.026,'street lamp' if warm else 'tube',9)
        s.ring((x,0,z+.063),(0,0,1),.046,.013,'iron',11,5)
    c='ffd397' if warm else 'bbdbff'
    s.light('Sodium vapor' if warm else 'Mercury pool',(x,0,z-.224),(x+d*.23,.38,-.048),c,watts*(182 if warm else 156) if near else watts*103,.82,.44)
    if near:s.light('Lamp against painted clouds',(x,0,z-.247),None,c,watts*14,.28,None,'POINT')
def pole(o,a,index,near,street=1,full=True,transformer=False,haslamp=False,zoff=0):
    x,y,z=o
    s=Batch(3,'Pole %02d / three-phase & coax'%index,o,a)
    h=(9.88 if full else 8.51)+zoff
    s.rod((0,0,-.064),(0,0,h+.142),.166,'old' if index%3 else 'stone',16 if near else 10,.1)
    s.rod((0,0,-.009),(0,0,.107),.194,'stone',13,.181)
    s.rod((0,0,h+.132),(0,0,h+.218),.107,'zinc',10,.083)
    def r(k):return .166-.066*k/h
    for k in ([.18,.47,1.69,2.38,3.29,4.05,4.63,5.07,5.50,5.923,6.48,7.18,8.04,h-.45] if near else [1.69,5,6.9,h-.45]):
        s.rod((0,0,k-.027),(0,0,k+.025),r(k)+.013,'iron',10)
    if near:
        for e in (-1,1):
            for j in range(12):
                t=2.29+j*.529+(e+1)*.128
                s.rod((0,e*r(t)*.86,t),(0,e*(r(t)+.16),t),.013,'zinc',6)
                s.rod((0,e*(r(t)+.16),t-.011),(0,e*(r(t)+.16),t+.028),.014,'iron',6)
        for j in range(6):
            t=.326+j*.177
            s.rod((0,0,t),(0,0,t+.17),r(t)+.009,'yellow' if j%2==0 else 'black',14,r(t)-.001+.009)
        s.box((0,-.167,1.72),(.174,.043,.416),'iron green')
        s.sign((0,-.191,1.72),.157,.392,'addr'+str(index%5),'sign ink')
        s.box((0,.165,2.071),(.151,.039,.18),'enamel')
        s.sign((0,.186,2.07),.138,.133,'meter','print ink',pi)
        # Back conduit and an entry score. Poles have finite connection points, not dangling wire.
        s.rod((-.141,.092,.061),(-.131,.075,4.945),.028,'iron')
        s.box((-.131,.08,1.318),(.118,.127,.238),'old')
        s.box((-.182,.08,1.318),(.038,.118,.192),'zinc')
    def arm(t,span,ym=0):
        s.box((0,ym,t),(span,.088,.103),'iron')
        s.box((0,ym,t+.035),(span+.035,.132,.041),'zinc')
        for e in (-1,1):
            s.rod((e*.085,ym,t-.476),(e*span*.36,ym,t-.043),.018,'zinc',5)
            s.box((e*(span*.5-.039),ym,t+.068),(.053,.121,.038),'iron')
    net=[]
    arm(h-.319,2.22 if full else 1.67)
    for j,q in enumerate((-.938,0,.938) if full else (-.669,.669)):
        if not q:q=.17
        bell(s,q,0,h-.258,1,near)
        net.append((s.world((q,0,h+.002)),.017,.32+.028*j))
    if full:
        arm(7.137+zoff,1.876,.094)
        for q in (-.741,-.293,.632):
            bell(s,q,.094,7.074+zoff,-1,near)
            net.append((s.world((q,.094,6.808+zoff)),.015,.409+q*.082))
    else:
        arm(6.293+zoff,1.143)
        for q in (-.398,.414):net.append((s.world((q,0,6.227+zoff)),.014,.38))
    # Telephone trunk, service braid, pre-broadband junction and storage rack.
    for k,(q,t,rad,sag) in enumerate([(-.374,5.826,.031,.31),(-.356,5.683,.018,.468),(.237,5.287,.027,.281),(.289,5.177,.018,.23),(-.238,4.78,.021,.374)]):
        if not full and k in (1,3):continue
        z=t+zoff
        s.box((q*.5,0,z),(abs(q)+.064,.079,.049),'lead')
        s.box((q,0,z),(.087,.274,.097),'black')
        net.append((s.world((q,0,z)),rad,sag))
    if near:
        q=-.236
        s.rod((q,-.394,5.437+zoff),(q,.27,5.437+zoff),.088,'black',10)
        for y in (-.314,-.286,.139,.174):s.rod((q,y,5.437+zoff),(q,y+.019,5.437+zoff),.094,'zinc',9)
        for j in range(3):s.ring((-.277-j*.027,-.17,5.124+zoff),(1,0,0),.304+j*.028,.014,'wire',20,5)
        s.pipe([(-.236,-.388,5.43+zoff),(-.251,-.448,5.412+zoff),(-.262,-.469,5.29+zoff),(-.296,-.489,5.124+zoff)],.026,'wire',6)
        s.pipe([(.219,-.223,5.253+zoff),(.212,-.313,5.125+zoff),(.189,-.338,4.84+zoff),(.088,-.281,4.696+zoff),(-.154,-.154,4.699+zoff),(-.226,-.014,4.793+zoff)],.019,'wire',6)
    if transformer and full:
        arm(7.455+zoff,1.84)
        for q in (-.547,.506):
            h0=7.478+zoff
            s.rod((q,0,h0),(q,0,h0+.86),.299,'old' if q<0 else 'iron',14)
            for j in (.046,.742,.879):s.rod((q,0,h0+j-.028),(q,0,h0+j+.027),.322,'zinc',14)
            s.rod((q,0,h0+.904),(q,0,h0+.964),.335,'iron',14,.264)
            if near:
                for co,si in circle(14):
                    s.rod((q+.287*co,.287*si,h0+.133),(q+.287*co,.287*si,h0+.662),.026,'zinc',5)
            for e in (-1,1):
                bell(s,q+.115*e,0,h0+.96,1,near)
                s.pipe([(q+.115*e,0,h0+1.197),(q+.115*e,.152*e,h0+1.39),(q+.305*e,.27*e,h0+1.52),(q+.451*e,.18*e,h0+1.59),(q+.452*e,0,h0+2.153)],.014,'wire',5)
        for q in (-.74,.63):
            s.pipe([(q,.094,6.804+zoff),(q,.135,6.684+zoff),(q-.169,.221,6.561+zoff),(q*.41,.189,6.66+zoff),(q*.39,.143,7.48+zoff)],.024,'wire')
    if haslamp:lantern(s,street,4.418+zoff,index%3==1,near)
    s.done();return net
def network():
    index=0;trunks={}
    for name,line,a,side,full in [
        ('front',[(5.449,y,0) for y in (-47.4,-29.68,-10.59,.034,14.197,34.72,46.8)],0,1,True),
        ('books',[(11.354,y,0) for y in (-44.8,-24.67,-8.794,1.906,18.1,36.42,46.89)],0,-1,True),
        ('east',[(33.41,y,0) for y in (-45.58,-26.7,-8.904,3.172,16.726,34.54,46.08)],0,-1,False),
        ('west',[(-14.31,y,0) for y in (-44.82,-26.791,-9.1,2.749,19.44,34.68,45.68)],0,-1,False),
        ('north',[(x,10.919,0) for x in (-31.6,-11.82,2.63,17.43,34.4,46.08)],pi*.5,-1,False),
        ('south',[(x,-19.398,0) for x in (-32.0,-20.41,-3.08,12.821,25.471,43.13)],pi*.5,1,False)]:
        current=[]
        for n,p in enumerate(line):
            index+=1
            near=abs(p[0]-8)<30 and abs(p[1])<32
            xf=(n in (3,5) if name=='front' else n in (2,4))
            haslamp=(n in ((1,2,4,6) if name=='front' else (0,3,5))) if full else n%2==0
            zoff=(.412 if name in ('north','south') else 0)+R.uniform(-.059,.059)
            data=pole(p,a,index,near,side,full,xf,haslamp,zoff)
            if current:
                s=Batch(3,name+' / catenary '+str(n))
                prev=current[-1]
                for j,((end,rad,sag),(start,_,tmp)) in enumerate(zip(data,prev)):
                    if name in ('north','south') and j<=3:
                        # The crossing circuits pass over the curb-side secondaries.
                        sag*=.59
                    sag*=max(.5,Vector(Vector(end)-Vector(start)).length/16)
                    s.sweep(start,end,rad,'wire',sag,17 if near else 9,R.uniform(-.047,.079),6 if near else 4)
                    if near and j==len(data)-3:
                        for t in spread(.11,.89,12):
                            v=Vector(start).lerp(Vector(end),t);v.z-=4*sag*t*(1-t)
                            s.rod(tuple(v-Vector((0,.027,0))),tuple(v+Vector((0,.027,0))),rad+.009,'lead',5)
                s.done()
            current.append(data)
        trunks[name]=current
    s=Batch(3,'Subscriber leads • splices, drip loops and wall anchors')
    for name,n,end in [('books',2,(14.726,-7.895,5.23)),('books',2,(14.58,-11.58,4.767)),('books',3,(14.74,.626,5.013)),('books',3,(14.721,-1.977,4.627)),('books',4,(14.656,16.648,5.437)),('front',4,(2.46,14.732,4.93)),('books',1,(14.68,-25.34,5.05)),('front',1,(2.455,-28.196,5.088)),('north',3,(19.588,12.095,5.181)),('west',3,(-13.15,1.383,4.913))]:
        for k in range(2):
            base=trunks[name][n][-1-k*2][0];tip=(end[0],end[1],end[2]+k*.134)
            s.sweep(base,tip,.018 if k else .012,'wire',.22+.09*k,12,.048,5)
            s.box(tip,(.32,.222,.076),'iron')
    for a,na,b,nb in [('front',3,'books',3),('front',2,'books',2),('front',4,'books',4),('east',4,'north',4),('west',2,'south',1),('books',4,'north',3)]:
        for j in (-1,-3,-5):s.sweep(trunks[a][na][j][0],trunks[b][nb][j][0],.015,'wire',.186+.039*abs(j),14,.056)
    s.done();progress('Wired ward / '+str(index)+' utility poles')
