"""Street life: show-window hardware, book stalls, beverage machines, domestic bins, delivery bicycle and corner bulletin cases."""
from shire import *
from streets import wall
R=random.Random(89);pick=R.choice
def label_can(s,x,y,z,n,height,width):
    r=width*.5
    s.rod((x,y,z+.007),(x,y,z+height-.018),r,'aluminium',12)
    s.rod((x,y,z+height-.018),(x,y,z+height-.009),r,'chrome',12,r*.84)
    s.rod((x,y,z+height-.009),(x,y,z+height),r*.88,'zinc',12)
    for j in range(6):
        q0=-pi/2+pi*j/6;q1=q0+pi/6
        a=x+sin(q0)*(r+.0006);b=y-cos(q0)*(r+.0006)
        c=x+sin(q1)*(r+.0006);d=y-cos(q1)*(r+.0006)
        s.poly([(a,b,z+.009),(c,d,z+.009),(c,d,z+height-.021),(a,b,z+height-.021)],'can ink','can'+str(n),[(j/6,0),((j+1)/6,0),((j+1)/6,1),(j/6,1)])
def vend(o,a,index,red=True):
    col='carmine' if red else 'ivory';trim='poppy' if red else 'enamel'
    s=Batch(15,('Shizuka • red ' if red else 'Chilled tea • cream ')+str(index),o,a)
    s.box((0,.341,.947),(1.089,.636,1.708),col)
    s.box((0,.331,1.814),(1.119,.674,.061),trim)
    for e in (-1,1):
        s.box((.408*e,.316,.072),(.093,.563,.11),'lead')
        s.box((.408*e,.316,.018),(.145,.635,.029),'stone')
        s.box((e*.529,.005,.957),(.068,.092,1.681),trim)
    s.box((0,.002,.489),(1.012,.064,.739),col);s.box((0,.003,1.734),(1.009,.07,.155),trim)
    s.box((0,.013,1.247),(1.007,.049,.832),'vender')
    s.frame((0,-.059,1.247),1.025,.883,.029,.102,'nickel')
    s.frame((0,-.107,1.247),.979,.847,.012,.028,'lead')
    s.sign((0,-.035,1.746),.442,.093,'fiz' if red else 'ice','lit ink')
    for i in range(3):
        z=.898+i*.267
        s.box((0,-.074,z),(.951,.136,.096),'porcelain')
        s.box((0,-.139,z-.011),(.953,.024,.056),'ink')
        for j in range(9):
            x=(j-4)*.103
            k=(j*3+2*i+index*5)%10
            label_can(s,x,-.065,z+.049,k,.185 if k in (0,2,3,4,6) else .158,.068)
            s.box((x,-.148,z+.029),(.093,.018,.027),'ivory')
            s.sign((x,-.158,z+.028),.074,.024,'price'+str((j+i+index)%3),'can ink')
            s.rod((x,-.147,z-.012),(x,-.166,z-.012),.019,'chrome',9)
            s.rod((x,-.166,z-.012),(x,-.172,z-.012),.014,'blue led' if i else 'orange led',9)
            if j in (2,4,6) and not i:s.sign((x,-.175,z-.019),.031,.015,'price5','lit ink')
        s.poly([(-.466,-.111,z+.049),(.466,-.111,z+.049),(.466,-.111,z+.241),(-.466,-.111,z+.241)],'glazing')
        s.rod((-.443,-.096,z+.243),(.443,-.096,z+.243),.009,'tube',8)
    s.box((.314,-.071,.619),(.327,.068,.357),'lead')
    s.box((.314,-.112,.619),(.299,.024,.327),'zinc')
    s.box((.245,-.131,.704),(.123,.032,.06),'black')
    s.sign((.246,-.15,.703),.095,.031,'price2','lit ink')
    s.rod((.397,-.123,.69),(.397,-.148,.69),.057,'iron',14)
    s.rod((.397,-.148,.69),(.397,-.158,.69),.047,'chrome',14)
    s.box((.397,-.16,.69),(.008,.005,.049),'black')
    s.sign((.398,-.127,.762),.118,.036,'coin','sign ink')
    s.box((.265,-.131,.572),(.186,.045,.128),'black')
    s.box((.265,-.162,.576),(.148,.024,.017),'green led')
    s.sign((.26,-.155,.529),.113,.034,'bill','sign ink')
    s.rod((.412,-.124,.524),(.412,-.16,.524),.038,'lead',11)
    s.tilt((.41,-.17,.517),(.078,.023,.024),'yellow',ay=.49)
    s.box((.345,-.113,.332),(.258,.11,.149),'nickel')
    s.box((.345,-.171,.332),(.202,.022,.091),'black')
    s.sign((.349,-.184,.331),.103,.037,'price6','sign ink')
    s.box((-.172,-.077,.36),(.589,.109,.203),'black')
    s.box((-.172,-.136,.37),(.535,.051,.141),'smoke')
    s.box((-.172,-.157,.444),(.601,.067,.032),'iron')
    s.sign((-.172,-.167,.372),.319,.073,'return','can ink')
    s.box((-.186,-.054,.645),(.477,.059,.173),'enamel')
    s.sign((-.186,-.085,.645),.465,.164,'ice' if red else 'fiz','sign ink')
    for j in range(3):s.box((0,-.042,.159+.026*j),(.846,.026,.011),'shade')
    for q in (-.469,.469):
        for z in (.178,.687,1.721):
            s.rod((q,-.04,z),(q,-.049,z),.008,'nickel',7)
    s.light('Iced tea display',(0,-.195,1.227),(0,-1.16,.226),'b4dcec' if red else 'c9e8cf',15 if red else 13,.89,.554)
    s.light('Change tray',(0,-.235,.887),(0,-.059,.437),'ecd7c5',2.14,.6,.17)
    s.done(.0022)
def canbin(o,a):
    s=Batch(15,'Returnable bottles / PET and can',o,a)
    s.box((0,.193,.426),(.458,.407,.778),'celadon')
    s.box((0,.193,.143),(.437,.386,.172),'iron green')
    s.box((0,.19,.823),(.476,.423,.052),'enamel')
    for q in (-.107,.107):
        s.rod((q,.189,.852),(q,.189,.889),.079,'iron green',14,.063)
        s.rod((q,.189,.888),(q,.189,.892),.053,'black',14)
    s.sign((0,-.013,.55),.354,.142,'pet','sign ink')
    for j in (.236,.264,.292):s.box((0,-.014,j),(.319,.02,.013),'iron green')
    s.done(.008)
def board(o,a,n=0):
    s=Batch(19,'Sale card • open easel '+str(n),o,a)
    for e in (-1,1):
        for v in (-1,1):s.beam((e*.244,v*.236,.009),(e*.244,0,1.037),.04,.041,'timber')
    s.rod((-.287,0,1.005),(.287,0,1.005),.016,'zinc',8)
    s.tilt((0,-.104,.594),(.477,.035,.791),'oak',ax=-.22)
    key=['poster0','poster4','poster1','poster3'][n%4]
    s.poly([(-.219,-.217,.23),(.219,-.217,.23),(.219,-.055,.958),(-.219,-.055,.958)],'sign ink',key)
    s.box((0,-.072,.459),(.488,.312,.026),'pine')
    s.done(.003)
def book_table():
    s=Batch(14,'Bookshop • clearance carts',(13.77,-5.918,0),-pi*.5)
    for e in (-1,1):
        for q in (-1,1):s.box((e*.49,q*.198,.361),(.044,.044,.711),'timber')
    for z in (.206,.707):
        s.box((0,0,z),(1.14,.489,.056),'oak')
        for e in (-1,1):
            s.box((0,e*.237,z+.076),(1.134,.038,.123),'pine')
            s.box((.545*e,0,z+.076),(.041,.447,.121),'timber')
        n=13
        for k in range(n):
            for l in (-.092,.092):
                x=-.484+.081*k;h=R.uniform(.175,.251)
                s.tilt((x,l,z+.026+.5*h),(.076,.158,h),pick(['print','peach','carmine','slate','iron green','ochre','leaflet','plum']),ay=R.uniform(-.056,.045))
                s.box((x,l,z+.026+h),(.053,.146,.011),'leaflet')
        s.box((0,-.259,z+.077),(.377,.027,.119),'leaflet')
        s.sign((0,-.275,z+.077),.368,.114,'books','sign ink')
    s.done(.002)
def umbrella(o,angle):
    s=Batch(14,'Rain stop • umbrella stand',o,angle)
    for u in (-1,1):
        for v in (-1,1):s.rod((u*.156,v*.094,0),(u*.156,v*.094,.51),.012,'iron')
    s.box((0,0,.063),(.341,.222,.11),'tin')
    for u in (-1,1):s.box((0,u*.094,.494),(.322,.021,.032),'zinc')
    for v in (-1,0,1):s.box((v*.156,0,.494),(.021,.191,.032),'zinc')
    for j in range(3):
        x=j*.088-.087;y=R.uniform(-.048,.048);h=R.uniform(.79,.946)
        s.rod((x,y,.062),(x+.044,y,h),.006,'chrome',8)
        s.rod((x,y,.152),(x+.039,y,h-.131),.009,pick(['indigo','claret','blind','print']),9,.038)
        s.rod((x+.021,y,h-.324),(x+.027,y,h-.3),.032,'black')
        s.pipe([(x+.044,y,h-.101),(x+.044,y,h),(x+.044,y-.011,h+.021),(x+.044,y-.046,h+.023),(x+.044,y-.061,h+.011),(x+.044,y-.061,h-.023)],.011,'oak',6)
    s.done()
def mailbox(o,a):
    s=Batch(14,'Enamel post • clearing twice daily',o,a)
    s.rod((0,0,.031),(0,0,.851),.092,'iron',13)
    s.box((0,0,.05),(.371,.322,.096),'stone')
    s.box((0,0,1.094),(.593,.444,.874),'carmine')
    s.box((0,0,1.553),(.639,.486,.068),'poppy')
    s.box((0,-.223,1.147),(.521,.044,.683),'poppy')
    for x in (-.133,.133):
        s.box((x,-.252,1.32),(.216,.014,.069),'ink')
        s.tilt((x,-.267,1.357),(.227,.067,.019),'carmine',ax=.27)
        s.box((x,-.244,1.247),(.177,.009,.022),'leaflet')
    s.sign((0,-.251,1.104),.342,.135,'post','can ink')
    s.box((0,-.252,.925),(.194,.024,.132),'ivory')
    s.sign((0,-.266,.924),.168,.121,'timetable')
    s.done(.008)
def notice(o,a,key,n):
    s=Batch(19,'Residents notice case '+str(n),o,a)
    for k in (-.622,.622):s.box((k,0,.971),(.072,.098,1.932),'iron green')
    s.box((0,0,1.33),(1.376,.131,1.122),'marine')
    s.box((0,-.068,1.33),(1.264,.017,1.034),'slip')
    s.tilt((0,-.043,1.972),(1.512,.334,.088),'tin',ax=.141)
    s.sign((-.368,-.083,1.33),.513,.889,'map')
    for k in range(4):
        x=.099+.314*(k%2);z=1.099+.464*(k//2)
        s.sign((x,-.085,z),.278,.416,'poster'+str((k+n)%8))
        s.rod((x,-.087,z+.167),(x,-.104,z+.167),.009,'nickel',6)
    s.sign((0,-.116,1.875),.596,.106,key,'sign ink');s.done(.005)
def main():
    vend((13.387,-2.668,0),-pi*.5,1,True)
    vend((13.476,-1.484,0),-pi*.5,2,False)
    canbin((13.531,-.571,0),-pi*.5)
    vend((27.911,13.943,0),pi*.5,3,False)
    canbin((27.641,14.875,0),pi*.5)
    vend((-18.116,-11.29,0),pi*.5,4,True)
    book_table()
    board((13.608,-4.841,0),-pi*.5+.29,0)
    board((13.711,-9.701,0),-pi*.5-.25,1)
    board((3.187,14.183,0),pi*.5-.15,3)
    umbrella((14.007,-3.548,0),-pi*.5)
    umbrella((13.967,-11.311,0),-pi*.5)
    umbrella((3.097,14.834,0),pi*.5)
    mailbox((13.512,2.662,0),-pi*.5)
    notice((2.967,3.163,0),pi*.5,'st',1)
    notice((30.112,11.147,0),0,'st',2)
    notice((-12.152,-19.761,0),pi,'quiet',3)
    progress('Original street graphics, cabinets, book carts and counters')
