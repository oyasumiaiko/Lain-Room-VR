"""Municipal fittings, city boundary and foreground hardscape."""
from shire import *
from horizon import guard
from streets import wall
R=random.Random(211);pick=R.choice
def halt(o,a):
    s=Batch(19,'Yield to crossing / 止まれ',o,a)
    s.rod((0,0,.018),(0,0,2.807),.036,'porcelain',11)
    s.rod((0,0,.001),(0,0,.145),.058,'stone',9)
    for z in (2.372,2.701):s.box((0,-.039,z),(.266,.071,.039),'zinc')
    pts=[(-.363,-.079,2.816),(0,-.079,2.19),(.363,-.079,2.816)]
    back=[(x,-.069,z) for x,y,z in pts];s.poly(back[::-1],'iron');s.poly(pts,'ivory')
    for i in range(3):s.poly([pts[i],pts[(i+1)%3],back[(i+1)%3],back[i]],'iron')
    s.poly([(-.326,-.081,2.796),(0,-.081,2.236),(.326,-.081,2.796)],'poppy')
    s.sign((0,-.083,2.644),.341,.126,'stop','sign ink')
    s.box((0,-.043,1.958),(.491,.039,.181),'ivory')
    s.sign((0,-.065,1.958),.467,.166,'cross')
    s.done()
def mirror(o,a):
    s=Batch(14,'Blind corner / convex road glass',o,a)
    s.rod((0,0,.018),(0,0,3.043),.058,'orange',12)
    s.rod((0,0,.0),(0,0,.202),.094,'stone',12)
    s.box((0,-.057,1.432),(.156,.049,.681),'ivory')
    for z in (1.269,1.557):s.sign((0,-.085,z),.131,.237,'poster7')
    s.rod((0,0,2.735),(.359,0,2.735),.032,'iron',8)
    s.rod((.317,.073,2.744),(.317,-.089,2.744),.318,'orange',28,.36)
    s.ell((.317,-.079,2.744),(.339,.078,.339),'mirror',28,14)
    s.ring((.317,-.097,2.744),(0,1,0),.343,.021,'poppy',33,7)
    s.ring((.317,-.129,2.744),(0,1,0),.37,.036,'orange',21,6,-1.33,1.33)
    s.done()
def bus(o,a):
    s=Batch(14,'Last bus / stop 03',o,a)
    s.rod((0,0,0),(0,0,.131),.225,'stone',16,.184)
    s.rod((0,0,.128),(0,0,2.269),.041,'iron green',10)
    s.box((0,0,1.308),(.397,.135,.681),'iron green')
    s.rod((0,-.063,2.19),(0,.063,2.19),.326,'iron green',25)
    for e in (-1,1):
        s.rod((0,e*.064,2.19),(0,e*.073,2.19),.293,'ivory',25)
        s.sign((0,e*.074,2.19),.487,.196,'bus','sign ink',pi if e>0 else 0)
        s.sign((0,e*.069,1.308),.362,.646,'timetable','print ink',pi if e>0 else 0)
    s.done()
def cone(s,x,y,z):
    s.box((x,y,z+.032),(.381,.381,.066),'black')
    s.rod((x,y,z+.062),(x,y,z+.65),.153,'orange',12,.043)
    for q in (.22,.394):s.rod((x,y,z+q),(x,y,z+q+.076),.154-(q-.061)*.187,'porcelain',12,.154-(q+.016)*.187)
    s.rod((x,y,z+.651),(x,y,z+.661),.035,'ink',9)
def bollard(s,x,y,h):
    s.rod((x,y,.001),(x,y,h),.057,'iron green',12);s.ell((x,y,h),(.058,.058,.031),'iron green',10,4)
    s.rod((x,y,h-.119),(x,y,h-.075),.059,'yellow',12);s.rod((x,y,.001),(x,y,.085),.081,'iron',11)
def main():
    for p,a in [((3.237,3.722,0),pi*.5+.078),((13.323,11.576,0),-pi*.5),((3.285,-19.873,0),pi*.5),((13.455,-12.461,0),-pi*.5),((-14.158,3.54,0),0),((29.135,11.334,0),pi),((33.581,-19.743,0),0)]:halt(p,a)
    for p,a in [((13.784,3.389,0),-2.23),((3.488,11.542,0),1.247),((3.31,-12.369,0),.754),((-18.137,11.132,0),.688),((29.179,3.38,0),-2.36),((33.64,-12.619,0),-.76),((-13.921,-19.952,0),2.12)]:mirror(p,a)
    bus((5.411,20.467,0),pi*.5)
    bus((11.419,-27.671,0),-pi*.5)
    s=Batch(4,'Apartment • boundary stones and front garden')
    # Low enough to see the cycle and garden from the street. Full 1.8m clear beside the sill.
    wall(s,(3.472,-9.012,0),(3.472,-8.177,0),.827,True,'old')
    wall(s,(2.565,-6.102,0),(2.565,-3.456,0),.621,True,'old')
    wall(s,(3.546,-3.161,0),(3.546,2.374,0),.622,True,'old')
    wall(s,(2.63,-3.161,0),(3.448,-3.161,0),.611,True,'old')
    wall(s,(2.63,2.385,0),(3.449,2.385,0),.614,True,'old')
    s.slab(2.527,3.461,-3.09,2.319,.345,.345,'loam')
    for x,y in [(3.472,-8.242),(2.576,-6.057)]:
        s.box((x,y,.591),(.187,.24,1.182),'block')
        s.box((x,y,1.178),(.235,.275,.074),'old')
        s.box((x,y,1.251),(.15,.173,.111),'face')
        s.box((x,y,1.321),(.18,.192,.032),'iron')
        s.light('Gate marker',(x+.097,y,1.239),None,'ffd59f',3.12,.103,None,'POINT')
    s.box((3.573,-8.248,.919),(.029,.216,.125),'iron')
    s.sign((3.592,-8.248,.919),.208,.086,'st','sign ink',pi*.5)
    s.done()
    s=Batch(4,'Rear garden / tiled boundary')
    wall(s,(-5.67,-12.114,0),(2.431,-12.114,0),1.112,True,'old')
    wall(s,(-5.58,-11.96,0),(-5.58,-8.382,0),1.247,True,'old')
    wall(s,(-5.57,-7.052,0),(-5.57,3.469,0),1.228,True,'old')
    wall(s,(-5.431,3.514,0),(1.979,3.514,0),.931,True,'old')
    s.done()
    s=Batch(14,'Kerb-rails / curved steel and gum boots')
    for x,lims in [(5.457,[(-47.11,-39.371),(-33.25,-30.86),(-27.89,-23.603),(-8.777,-6.337),(-4.846,-2.381),(16.239,18.223),(22.564,25.493),(36.524,39.66)]),(11.355,[(-46.501,-42.923),(-38.461,-37.761),(-31.22,-29.46),(-22.811,-21.979),(-11.319,-9.573),(-6.117,-3.824),(14.147,16.537),(24.489,27.042),(37.883,41.843)])]:
        for k,(u,v) in enumerate(lims):
            y=R.uniform(.567,.712)
            s.pipe([(x,u,.001),(x,u,y-.137),(x,u+.043,y-.046),(x,u+.135,y),(x,v-.135,y),(x,v-.043,y-.046),(x,v,y-.137),(x,v,.001)],.032,'iron green' if k%3 else 'zinc',8)
            if v-u>1.57:
                s.rod((x,u,y-.26),(x,v,y-.26),.023,'iron green',8)
                if v-u>3.0:s.rod((x,(u+v)*.5,.001),(x,(u+v)*.5,y),.031,'iron green',7)
            for q in (u,v):s.rod((x,q,.001),(x,q,.061),.058,'iron',8)
    for x in (5.454,11.358):
        for y in (-21.942,-19.102,-13.352,-10.883,2.089,4.892,10.81,13.539,27.634,33.526):
            if x<6 and y in (-10.883,2.089):continue
            if x>10 and y==2.089:continue
            bollard(s,x,y,.66)
    for x,y in [(34.987,-10.22),(34.998,-9.671),(34.942,-9.124),(13.456,24.638),(13.626,25.261),(-18.485,3.15),(-18.918,3.39),(2.672,-24.776),(2.851,-25.288)]:cone(s,x,y,0)
    s.done()
    # Open arcade back-lot walls allow the sidewalks and all street junctions to remain accessible.
    for i,(x,sgn) in enumerate([(-18.259,1),(-14.243,-1),(28.941,1),(33.53,-1),(3.337,1),(13.603,-1)]):
        s=Batch(14,'Garden boundary / lane '+str(i+1))
        for j,(y,Y) in enumerate([(-49.82,-44.39),(-41.813,-38.155),(-33.613,-30.677),(-28.989,-27.625),(-9.382,-6.081),(-1.417,2.447),(23.217,25.783),(26.922,28.282),(33.812,37.509),(40.561,44.741)]):
            if (i in (4,5) and j in (4,5,6)) or (i in (2,3) and j in (4,5,6,7)):continue
            if R.random()<.68:wall(s,(x,y,0),(x,Y,0),R.uniform(.54,1.322),True,pick(['old','iron','tin']))
        s.done()
    progress('Wayfinding, back walls, gate foundations, mirrors and street rails')
