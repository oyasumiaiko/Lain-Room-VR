"""Turn the long street back into the ward. Real embankment and background roofs, not a photographic cube."""
from shire import *
from streets import wall
import facades as f
R=random.Random(148);pick=R.choice
def guard(s,a,b,post='lead',bar='ivory',height=.701):
    a,b=Vector(a),Vector(b);v=b-a;u=v.normalized();side=Vector((-u.y,u.x,0))
    for t in spread(0,1,round(v.length/1.64)+1):
        p=a+v*t
        s.rod(p,p+Vector((0,0,height+.067)),.049,post,8)
        s.rod(p+Vector((0,0,height+.044)),p+Vector((0,0,height+.097)),.061,bar,8)
        s.rod(p,p+Vector((0,0,.058)),.072,'stone',9)
        s.box(p+Vector((0,0,height+.114)),(.035,.035,.035),'reflector')
    for z in (.192,height):
        s.rod(a+Vector((0,0,z)),b+Vector((0,0,z)),.032,bar,8)
def outerhouse(s,x,y,d,w,h,a,far=1):
    s=Batch(13,'Outer ward • '+str(round(x))+' / '+str(round(y)),(x,y,-.081),a)
    mat=pick(['far panel','far shadow','far house','far plaster','bluish','stone','old','dust'])
    s.box((0,d*.5,h*.5),(w,d,h),mat)
    s.box((0,d*.5,h+.108),(w+.43,d+.4,.248),'far ridge')
    level=round(h/2.93);bays=max(2,round(w/2.52))
    trims=R.random()
    for j in range(level):
        z=(j+.55)*h/level
        for k in range(bays):
            dx=(k+.5)*w/bays-w*.5
            col=pick(['far pane','far glow','cool dim','night','sake'] if R.random()<.15 else ['dark glass','smoke','glass','far shadow'])
            s.box((dx,-.052,z),(w/bays*.594,.118,1.114),col)
            if far<2:s.box((dx,-.128,z),(.053,.065,1.116),'far ridge')
        if .35<trims<.64 and far<2:
            s.box((0,-.233,z-.718),(w+.073,.61,.151),'far shadow')
            s.box((0,-.518,z-.317),(w+.082,.108,.741),mat)
        elif trims<.68:s.box((0,-.098,z-.986),(w+.092,.235,.106),'far shadow')
        for e in (-1,1):
            for t in (.27,.72):s.box((e*(w*.5+.022),d*t,z),(.061,1.55,1.143),pick(['glass','far shadow','smoke','far pane']))
    if R.random()<.649:
        s.box((.19*w,d*.62,h+.967),(w*.29,d*.38,1.731),'far shadow')
        s.box((.19*w,d*.62,h+1.866),(w*.31,d*.4,.146),'far ridge')
    if R.random()<.37:
        q=R.uniform(1.33,3.81);s.rod((0,1.34,h+.159),(0,1.34,h+q),.031,'far ridge',5)
        s.rod((-.68,1.34,h+q-.27),(.68,1.34,h+q-.27),.014,'far ridge',5)
        if h>17:s.rod((0,1.34,h+q),(0,1.34,h+q+.17),.093,'red led',6)
    s.done()
def trainbridge():
    s=Batch(2,'North viaduct • concrete staging and plate girders')
    # At the north the street continues under a short elevated railway and turns along its foundation.
    s.slab(-36,50,49.4,64.3,-.06,.026,'asphalt')
    for a,b in [(-36,5.72),(11.08,50)]:s.slab(a,b,49.4,64.3,0,.083,'aggregate')
    for a,b in [(-36,2.79),(14.07,50)]:
        s.box(((a+b)*.5,52.36,2.388),(b-a,5.23,4.776),'old')
        for k in spread(a+.12,b-.12,round((b-a)/3.31)+1):
            s.box((k,49.746,2.362),(.16,.27,4.71),'stone')
            s.box((k,54.96,2.362),(.16,.257,4.71),'block')
    for x in (3.21,13.64):
        s.box((x,52.34,2.463),(.94,5.68,4.916),'stone')
        for y in (49.47,55.207):
            s.box((x,y,1.228),(.79,.075,2.381),'yellow')
            for z in spread(.331,2.072,5):s.tilt((x,y+(-.052 if y<52.2 else .052),z),(.819,.024,.182),'black',ay=-.366)
    s.box((7,52.32,4.997),(96,5.913,.436),'block')
    for y in (49.489,55.163):
        s.box((8.39,y,4.605),(11.7,.47,1.263),'iron green')
        for k in (4.032,5.24):s.box((8.39,y,k),(11.868,.701,.108),'sea')
        for x in spread(2.71,14.11,22):
            s.box((x,y,4.581),(.09,.661,1.081),'teal')
            for z in (4.219,4.987):s.rod((x,y-.323,z),(x,y-.35,z),.034,'nickel',6)
    for y in spread(49.81,54.89,9):s.box((8.39,y,4.527),(10.019,.207,.587),'sea')
    for k in (-1,1):
        y=52.3+1.37*k
        s.box((7,y,5.29),(96.6,2.36,.2),'slate')
        for q in (-1,1):s.box((7,y+.533*q,5.49),(97,.089,.167),'iron')
    for x in spread(-40,55,57):
        for y in (49.419,55.231):
            s.box((x,y,5.876),(.048,.048,1.361),'iron')
    for y in (49.419,55.231):
        for z in (5.644,6.549):s.box((7,y,z),(96,.063,.06),'zinc')
    for x in range(-39,57,14):
        for y in (49.82,54.92):s.box((x,y,8.711),(.17,.175,6.74),'iron')
        s.box((x,52.37,12.022),(.182,5.552,.198),'iron')
        for y in (50.94,53.66):
            s.rod((x,y,11.937),(x,y,10.878),.019,'wire',5)
            if x<43:s.sweep((x,y,10.87),(x+14,y,10.87),.014,'wire',.064,9)
    s.box((8.42,49.101,4.615),(2.32,.096,.871),'lead');s.sign((8.42,49.05,4.615),2.23,.826,'rail2','sign ink')
    s.box((5.281,49.088,4.615),(2.081,.097,.777),'iron');s.sign((5.281,49.035,4.615),2.01,.744,'rail','sign ink')
    for x in (4.15,12.59):
        s.box((x,52.27,4.177),(.223,2.094,.101),'tube')
        s.light('Under the tracks',(x,52.27,4.077),(x,52.27,0),'b8dfdc',94,.26,2.06)
    guard(s,(1.246,49.231,0),(-6.612,49.231,0))
    guard(s,(15.462,49.231,0),(25,49.231,0))
    guard(s,(4.021,58.671,-.06),(13.221,58.671,-.06),'iron','ivory')
    wall(s,(-36,61.778,0),(50,61.778,0),2.568,False)
    s.done()
    s=Batch(2,'Southern retaining wall / foundation return')
    s.slab(-36,50,-59,-52,-.06,.026,'asphalt')
    wall(s,(-36,-56.11,-.06),(50,-56.11,-.06),2.103,False,'old')
    for k in range(-33,48,3):s.box((k,-55.9,.937),(.399,.59,2.31),'old')
    guard(s,(2.704,-53.741,-.059),(13.921,-53.741,-.059),'zinc','white line')
    for k in (2.227,13.736):
        s.box((k,-55.581,1.827),(.61,.146,.923),'iron green')
        s.sign((k,-55.496,1.827),.581,.863,'poster6','print ink',pi)
    s.done()
def depth():
    trainbridge()
    # The outer streets turn at intersections with texture, gates and side elevations.
    serial=0
    for x,a,edge in [(-33.731,pi*.5,-29.86),(47.704,-pi*.5,44.63)]:
        for idx,(lo,hi) in enumerate([(-51,-40.7),(-39.94,-29.6),(-28.61,-20.42),(-19.61,-11.57),(-10.612,-1.124),(-.02,10.973),(11.71,19.99),(20.781,29.241),(30.45,39.71),(40.35,48.281)]):
            serial+=1
            p=(x+R.uniform(-.26,.24),(lo+hi)*.5,0)
            f.house(12,'Outer row • %02d'%serial,p,a,hi-lo,8.36,pick([2,2,3,3,4]),None,None,int(idx in (3,5)),0)
        s=Batch(2,'Side route • outer corner rail '+str(serial))
        for y in (-16.25,7.80):
            edge0=x+1.01*(1 if x<0 else -1)
            guard(s,(edge0,y-3,.001),(edge0,y+3,.001),'iron','ivory')
            if x>0:s.slab(edge0-.44,50,y-2.7,y+2.7,0,.084,'walkD')
            else:s.slab(-36,edge0+.44,y-2.7,y+2.7,0,.084,'walkD')
        for y,Y in [(-48,-38.083),(-31.83,-21.9),(-9.81,1.89),(13.931,26.441),(33.423,47.392)]:
            if R.random()<.67:wall(s,(edge,y,0),(edge,Y,0),R.uniform(.812,1.553),False)
        s.done()
    s=None
    # Real bands of receding apartment buildings behind four near rows, denser towards the rail station.
    for k in range(2):
        for e in (-1,1):
            for j in range(13):
                yy=-68.71+j*11.664
                x=8+(55.14+17.77*k+R.uniform(-1.45,1.52))*e
                h=pick([7.99,8.66,11.47,11.69,14.53,17.398,20.123])+k*R.uniform(-1,11)
                outerhouse(s,x,yy,R.uniform(7.16,11.17),R.uniform(8.26,11.04),h,-e*pi*.5,k+1)
            for j in range(9+2*k):
                xx=8+(j-4-k)*11.71
                yy=(64.25+16.27*k+R.uniform(-1.18,1.17))*e
                h=pick([8.67,11.65,14.67,17.46,19.99])+k*R.uniform(1,11)
                outerhouse(s,xx,yy,R.uniform(7.3,11.7),R.uniform(8.61,11.45),h,0 if e>0 else pi,k+1)
    s=Batch(13,'Blue distance • perimeter city')
    for i in range(72):
        a=i*tau/72;c=cos(a);sn=sin(a);z=R.uniform(9,26);r=R.uniform(110,115)
        s.tilt((8+r*c,r*sn,z*.5-1),(13.9,9.6,z+2),'far house' if i%3 else 'far shadow',az=a+pi*.5)
    s.done();progress('Built viaduct, return streets, three skyline bands')
