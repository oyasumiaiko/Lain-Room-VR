"""Independently editable pushbikes and late-'90s box vehicles with trim, glass rake, lamps and running gear."""
from shire import *
R=random.Random(836)
def bike(o,ang,color,key):
    s=Batch(16,'Mamachari / '+key,o,ang)
    def bar(a,b,r=.016,m=color,k=7):s.rod(a,b,r,m,k)
    for e in (-1,1):
        x=e*.523;z=.326
        s.ring((x,0,z),(0,1,0),.302,.024,'tire',32,8)
        s.ring((x,0,z),(0,1,0),.281,.012,'nickel',28,6)
        bar((x,-.082,z),(x,.082,z),.032,'chrome',10)
        for i,(co,si) in enumerate(circle(24)):
            bar((x,.038*(-1)**i,z),(x+.28*co,0,z+.28*si),.0022,'zinc',4)
        for q in (-1,1):
            s.ring((x,q*.016,z),(0,1,0),.345,.012,'aluminium',18,5,-1.36,1.38)
            bar((x,q*.067,z),(x+e*.31,q*.007,z+.126),.003,'zinc',4)
        s.rod((x-.259,-.007,z+.151),(x-.217,-.007,z+.122),.011,'reflector',6)
    bb=(-.124,0,.313);seat=(-.252,0,.814);head=(.383,0,.756)
    for q in (-1,1):
        y=q*.055
        bar((-.523,y,.326),(-.224,y*.21,.73),.012)
        bar((-.523,y,.326),(-.124,y,.313),.013)
        s.pipe([(.523,y,.326),(.478,y,.387),(.414,y,.549),(.401,0,.633)],.012,color,7)
        bar((-.523,y,.326),(-.609,y,.732),.007,'zinc')
    bar(bb,seat,.018);bar((-.239,0,.756),(-.279,0,.902),.014,'chrome')
    s.ell((-.269,0,.913),(.129,.095,.041),'brown steel',12,6)
    bar((.409,0,.608),head,.025)
    s.pipe([(-.127,0,.316),(.032,0,.334),(.264,0,.523),(.402,0,.662)],.021,color)
    s.pipe([(-.195,0,.545),(.022,0,.541),(.199,0,.591),(.396,0,.729)],.014,color)
    # Drivetrain, chain guard, pedals.
    bar((-.124,-.089,.313),(-.124,.089,.313),.026,'iron')
    bar((-.124,-.069,.313),(-.124,-.033,.313),.108,'aluminium',17)
    s.ring((-.124,-.076,.313),(0,-1,0),.11,.006,'nickel',20,5)
    for q in (-1,1):
        bar((-.523,-.054,.326+q*.049),(-.124,-.054,.313+q*.101),.006,'lead')
        bar((-.124,q*.086,.313),(-.124+.079*q,q*.086,.313+.117*q),.011,'zinc')
        s.box((-.124+.079*q,q*.137,.313+.117*q),(.071,.102,.021),'tire')
        s.box((-.124+.079*q,q*.187,.313+.117*q),(.041,.007,.013),'reflector')
    bar((-.525,-.078,.344),(-.105,-.078,.389),.039,'aluminium')
    bar((-.515,.047,.311),(-.656,.178,.009),.01,'iron')
    # Carrying rack, bicycle lock, front rim dynamo and rear reflector.
    for y in (-.093,.093):bar((-.733,y,.735),(-.292,y,.735),.01,'chrome')
    for x in spread(-.732,-.311,5):bar((x,-.093,.735),(x,.093,.735),.006,'nickel',6)
    s.box((-.738,0,.719),(.046,.096,.059),'poppy');s.box((-.763,0,.724),(.009,.062,.034),'red led')
    s.rod((.548,0,.632),(.662,0,.632),.047,'chrome',11,.055)
    s.rod((.662,0,.632),(.669,0,.632),.043,'clear',11)
    bar((.388,0,.719),(.35,0,1.027),.016,'chrome')
    bar((.35,0,1.027),(.397,0,1.061),.014,'zinc')
    s.pipe([(.213,-.283,1.079),(.329,-.207,1.054),(.398,-.102,1.059),(.397,.102,1.059),(.329,.207,1.054),(.213,.283,1.079)],.014,'chrome')
    for e in (-1,1):
        bar((.213,.283*e,1.079),(.307,.222*e,1.061),.021,'brown steel')
        bar((.318,.224*e,1.038),(.253,.273*e,1.007),.007,'nickel')
        s.pipe([(.306,.223*e,1.041),(.469,.186*e,.976),(.483,.165*e,.821),(.376,.071*e,.753),(.393,.031*e,.566)],.0043,'black',5)
    s.rod((.327,-.214,1.042),(.327,-.214,1.103),.022,'nickel')
    s.ell((.327,-.214,1.099),(.034,.035,.021),'chrome',8,5)
    # Tapered wire basket: welded lattice, not a closed box.
    for q in (-1,1):
        bar((.511,.064*q,.349),(.664,.077*q,.722),.008,'zinc')
        bar((.392,0,.711),(.501,.081*q,.759),.009,'zinc')
        for t in spread(-1,1,8):
            bar((.631+.116*t,q*.152,.724),(.631+.161*t,q*.191,.979),.0031,'iron')
            bar((.631+.116*q,t*.152,.724),(.631+.161*q,t*.191,.979),.0031,'iron')
        for j in range(7):
            t=j/6;z=.724+.255*t;w=.116+.045*t;d=.152+.039*t
            bar((.631-w,q*d,z),(.631+w,q*d,z),.006 if j in (0,6) else .0027,'iron')
            bar((.631+w*q,-d,z),(.631+w*q,d,z),.006 if j in (0,6) else .0027,'iron')
    ob=s.done(reuse=key);ob.rotation_euler[0]=-.065
def kei(o,a,c,k,van=False):
    s=Batch(16,'Kei • '+k,o,a)
    w=.746;L=1.69;top=1.818 if van else 1.421
    s.box((0,0,.348),(1.224,3.08,.208),'black')
    # Longitudinal pressed panels between actual wheel wells.
    s.box((0,0,.722),(1.477,3.351,.346),c)
    for u,v in [(-L,-1.371),(-.791,.781),(1.371,L)]:s.box((0,(u+v)*.5,.464),(1.484,v-u,.331),c)
    for sy in (-1,1):
        y=sy*1.079
        for sx in (-1,1):
            x=sx*.651
            s.rod((x-.093,y,.278),(x+.093,y,.278),.276,'tire',24)
            X=.748*sx
            s.rod((X,y,.278),(X+.014*sx,y,.278),.181,'zinc',21)
            s.rod((X+.015*sx,y,.278),(X+.022*sx,y,.278),.111,'nickel',17)
            s.rod((X+.023*sx,y,.278),(X+.036*sx,y,.278),.052,'chrome',13)
            for co,si in circle(8):
                yy=y+.139*si;z=.278+.139*co
                s.rod((X+.015*sx,yy,z),(X+.021*sx,yy,z),.017,'lead',6)
            s.ring((sx*.741,y,.278),(1,0,0),.305,.023,c,16,5,-pi*.5,pi*.5)
        s.box((0,sy*1.665,.433),(1.481,.135,.155),'lead')
        s.box((0,sy*1.736,.459),(1.411,.021,.022),'chrome')
        s.box((0,sy*1.707,.595),(.361,.056,.185),'ivory')
        s.sign((0,sy*1.74,.596),.342,.169,'plate' if van else 'plate2','print ink',0 if sy<0 else pi)
        for sx in (-1,1):
            s.box((sx*.555,sy*1.693,.741),(.294,.065,.155),'chrome' if sy<0 else 'burnt')
            s.box((sx*.534,sy*1.733,.741),(.205,.017,.127),'clear' if sy<0 else 'claret')
            s.box((sx*.683,sy*1.733,.744),(.074,.019,.119),'reflector')
    s.box((0,-1.69,.752),(.782,.064,.169),'lead')
    for z in (.699,.748,.795):s.box((0,-1.73,z),(.684,.031,.017),'nickel')
    s.ell((0,-1.756,.741),(.051,.017,.036),'zinc')
    # Sloping glass bounded by correctly angled A-pillars; roof rails and sliding-door tracks.
    front=-1.573 if van else -1.078
    windtop=-1.267 if van else -.576
    rear=1.61 if van else 1.502
    reartop=1.53 if van else 1.211
    lo=.883;hi=top-.073
    low=[(-.72,front,lo),(.72,front,lo),(.72,rear,lo),(-.72,rear,lo)];high=[(-.648,windtop,hi),(.648,windtop,hi),(.648,reartop,hi),(-.648,reartop,hi)]
    s.oct(low+high,'black glass')
    for i in range(4):
        s.beam(low[i],high[i],.087,.081,c)
        s.beam(high[i],high[(i+1)%4],.072,.068,c)
        s.beam(low[i],low[(i+1)%4],.053,.056,'lead')
    s.box((0,(windtop+reartop)*.5,top-.046),(1.369,reartop-windtop+.126,.104),c)
    for e in (-1,1):
        s.box((e*.632,(windtop+reartop)*.5,top+.014),(.032,reartop-windtop,.023),'iron')
        for q in ([.0,.784] if van else [.181,.954]):
            s.beam((e*.732,q,lo),(e*.659,q,hi),.064,.061,c)
            s.box((e*.745,q,.616),(.014,.008,.517),'iron')
            s.box((e*.756,q-.104,.798),(.042,.145,.036),'chrome')
        s.box((e*.749,0,.413),(.027,1.564,.061),'lead')
        s.box((e*.749,.042,.724),(.016,3.108,.032),'iron')
        s.rod((e*.711,front+.19,.912),(e*.839,front+.188,.999),.021,'lead',7)
        s.ell((e*.855,front+.176,1.029),(.09,.073,.062),'iron',12,6)
        s.ell((e*.855,front+.224,1.031),(.074,.029,.048),'mirror',10,5)
        s.rod((e*.465,front-.036,lo+.045),(e*.126,front+.03,lo+.178),.009,'tire',6)
        s.rod((e*.304,front+.027,lo+.176),(-e*.021,front+.031,lo+.193),.012,'lead',5)
    if not van:s.box((0,-1.358,.896),(1.413,.538,.063),c)
    s.rod((.532,reartop-.19,top),(.521,reartop+.086,top+.323),.005,'wire',5)
    s.done(.009,reuse=k)
def parking():
    s=Batch(11,'Monthly parking • painted bays and wheel stops')
    s.slab(33.11,44.13,-12.26,3.758,.006,.054,'drive')
    from streets import wall
    wall(s,(43.81,-12.211,.005),(43.81,3.677,.005),1.372,True,'old')
    wall(s,(34.891,3.661,.005),(43.682,3.661,.005),1.369,True)
    wall(s,(34.642,-12.161,.005),(43.68,-12.161,.005),1.365,True)
    for y in spread(-11.51,3.035,7):s.slab(37.526,43.229,y-.041,y+.041,.011,.012,'white line')
    for y in spread(-10.298,1.824,6):
        for t in (-.526,.526):s.box((42.089,y+t,.088),(.225,.661,.158),'kerb')
    for x,y in [(34.951,3.124),(35.134,-11.782)]:
        s.box((x,y,.996),(.076,.071,1.97),'iron')
        s.box((x,y,1.766),(.147,.997,.391),'blue')
        s.sign((x-.078,y,1.766),.951,.356,'paid','sign ink',-pi*.5)
    s.done()
def main():
    bike((3.161,-4.874,.008),pi*.5+.061,'teal','marine frame')
    bike((13.487,-7.741,.008),-pi*.5-.128,'iron','black frame')
    bike((13.809,13.468,.006),pi*.5+.159,'carmine','post frame')
    for p,a,k in [
        ((13.674,15.996,.007),pi*.5+.12,'marine frame'),((3.153,16.079,.007),-pi*.5-.09,'black frame'),
        ((13.553,-21.978,.008),pi*.5+.387,'post frame'),((13.594,-23.898,.007),pi*.5-.286,'marine frame'),
        ((-18.421,-1.619,.009),pi*.5+.24,'black frame'),((28.92,-9.426,.009),pi*.5+.11,'post frame'),
        ((28.838,21.365,.009),pi*.5-.08,'black frame'),((34.083,25.639,.007),pi*.5+.046,'marine frame'),
        ((3.07,-11.23,.006),pi*.5-.09,'black frame')]:place(k,p,a)
    parking()
    kei((10.053,21.671,-.059),-.021,'faded','blue hatch')
    kei((6.791,-31.417,-.059),pi+.018,'white car','delivery van',True)
    kei((40.638,-5.479,.008),-pi*.5-.031,'burnt','burgundy hatch')
    kei((40.664,-.59,.008),-pi*.5+.012,'ivory','linen van',True)
    place('blue hatch',(40.617,-10.2,.007),-pi*.5+.061)
    place('burgundy hatch',(10.144,-43.112,-.059),.019)
    place('linen van',(-30.114,-4.54,.004),pi+.095)
    place('blue hatch',(45.138,21.42,.004),pi-.02)
    place('delivery van',(44.927,-27.87,.004),.016)
    progress('Delivery bicycles • kei vehicles • marked car park')
