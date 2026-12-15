"""Screen phosphors, typeset equipment markings, keyboard and paper props."""
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageOps,ImageChops
import numpy as np, random, math
from pathlib import Path
from math import sin,cos,pi,exp
out=Path(__file__).resolve().parents[1]/'assets'/'print'
out.mkdir(exist_ok=True,parents=True)
r=random.Random(88111); rng=np.random.default_rng(311)
fonts=['consola.ttf','consolab.ttf','arial.ttf','arialbd.ttf','msgothic.ttc','timesi.ttf','comic.ttf']
def font(size,style=0):
    p=Path('C:/Windows/Fonts')/fonts[style]
    if not p.is_file():p=Path('C:/Windows/Fonts/consola.ttf')
    return ImageFont.truetype(str(p),size)
def save(im,key):
    im.convert('RGB').save(out/(key+'.png'),compress_level=4)
def tx(d,xy,s,sz=16,c='#142033',f=0,a='lt'):
    d.text(xy,s,fill=c,font=font(sz,f),anchor=a)
def line(d,l,c,w=1):d.line(l,fill=c,width=w,joint='curve')
def circle(d,x,y,rad,c,w=2):d.ellipse((x-rad,y-rad,x+rad,y+rad),outline=c,width=w)
def rect(d,box,c=None,b=None,w=1):d.rectangle(box,fill=c,outline=b,width=w)
def cbox(d,xy,sz,c):x,y=xy;rect(d,(x,y,x+sz,y+sz),c)
def eye(d,x,y,R,c,s=1):
    for k in [1,.75,.325]:circle(d,x,y,R*k,c,max(1,int(3*s)))
    for i in range(3):
        a=pi*2*i/3-pi/2
        p=[(x+R*(.32+.52*cos(2*pi*u/99))*cos(a)-.17*R*sin(2*pi*u/99)*sin(a),y+R*(.32+.52*cos(2*pi*u/99))*sin(a)+.17*R*sin(2*pi*u/99)*cos(a)) for u in range(100)]
        line(d,p,c,int(5*s))
    d.ellipse((x-.1*R,y-.1*R,x+.1*R,y+.1*R),fill=c)
def desktop(n):
    W,H=1024,768;y,x=np.mgrid[0:H,0:W]
    if n==0:
        a=np.interp(y,[0,500,768],[.28,.62,.33]); b=np.stack([a*.48,a*.88,a*1.17+.2],axis=2)*255
        im=Image.fromarray(np.clip(b,0,255).astype('uint8'));d=ImageDraw.Draw(im)
        rect(d,(0,0,W,30),'#d7efef')
        eye(d,23,15,11,'#182957',.6)
        tx(d,(45,5),'System    File    Edit    View    Special    Network           23:48',20,'#1a2443',1)
        for i,k in enumerate(['System','Notes','Layer_09','Trash']):
            cy=[85,192,297,678][i];cx=957
            rect(d,(cx-24,cy-14,cx+24,cy+19),'#c2dadd','#173656',3)
            rect(d,(cx-17,cy+4,cx+7,cy+10),'#234373')
            tx(d,(cx,cy+29),k,14,'#e5ffff',1,'mt')
        for i in range(5):
            X=63+i*14;Y=72+i*25
            rect(d,(X+8,Y+14,X+634,Y+444),'#172c50')
            rect(d,(X,Y,X+626,Y+434),'#b7ced3','#163046',3)
            for a in range(5):line(d,[(X+6,Y+7+a*4),(X+612,Y+7+a*4)],'#25394a')
            rect(d,(X+18,Y+5,X+33,Y+20),'#d6e5e1','#092147',2)
            rect(d,(X+215,Y+3,X+409,Y+24),'#b7ced3')
            tx(d,(X+311,Y+5),['NAVI / boot','Terminal','File Server','Mail','Copland OS'][i],17,'#183956',1,'mt')
            rect(d,(X+4,Y+26,X+621,Y+428),'#112a47')
        for i in range(26):tx(d,(145,213+i*14),'%04X  08  61  %02X  %02X  %02X'%(i*32,r.randint(0,255),r.randint(0,255),r.randint(0,255)),11,'#76b8ca')
        rect(d,(225,159,864,620),'#13223b')
        rect(d,(213,146,853,609),'#c4e6f0','#263b5c',3)
        for a in range(5):line(d,[(218,153+a*4),(846,153+a*4)],'#456284')
        rect(d,(390,151,660,172),'#c4e6f0');tx(d,(530,152),'Copland OS Enterprise',18,'#09284e',1,'mt')
        rect(d,(228,181,839,589),'#dff8fe','#224568',3)
        for rr in range(9):circle(d,534,338,95+rr*2,'#91b8cc',1)
        for a in range(14):
            q=a*pi/14
            pts=[(534+78*cos(t*.06283)*cos(q)-37*sin(t*.06283)*sin(q),338+78*cos(t*.06283)*sin(q)+37*sin(t*.06283)*cos(q)) for t in range(101)]
            line(d,pts,'#366796',2)
        d.ellipse((495,299,573,377),fill='#cde3ef',outline='#235473',width=4)
        d.ellipse((516,320,552,356),fill='#994236')
        d.ellipse((520,321,529,330),fill='#f4f6ec')
        tx(d,(534,459),'N A V I',38,'#0d3260',3,'mt')
        tx(d,(534,517),'Connecting to the Wired ...',16,'#224268',1,'mt')
        rect(d,(373,548,695,559),'#7aaac7','#153562',2)
        for xx in range(378,624,5):rect(d,(xx,550,xx+2,557),'#154370')
        tx(d,(537,584),'TACHIBANA GENERAL LABORATORIES    /    Ver. 7.07',10,'#376597',1,'mm')
        for off,col in [(1,'#111b3d'),(0,'white')]:d.polygon([(732+off,474+off),(733+off,499+off),(739+off,492+off),(746+off,507+off),(751+off,505+off),(744+off,491+off),(756+off,491+off)],fill=col)
    elif n==1:
        im=Image.new('RGB',(W,H),'#060e19');d=ImageDraw.Draw(im)
        for i in range(39):
            cy=17+i*19
            if i<11:s=['   ::  TACHIBANA SYSTEMS / ROM Bootstrap  2.02.3','       NAVI  /  Copland OS Enterprise','', 'Checking system memory ...   98304 KB OK', 'PCI bus 2   dev 11   adapter 83C590', 'SCSI0  2:0  direct-access 512 B', 'SCSI0  4:0  optical transport', 'link layer 8 --- carrier detect','Mounted  /usr/local     read-only','Restoring session at tty02 ...',''][i]
            elif i<34:s='[%02d:%02d:%02d]  %s  %03d ... %04X : %s'%(23,48,i,r.choice(['eth0 ','node2','iic2 ','scsi1','loop0']),r.randint(0,142),r.randint(0,65535),r.choice(['buffer restored','kernel ready','reading sector','linked','block sent']))
            else:s=['','  login: lain','  Last login: Tue 15  23:45:32   tty00','  lain@navi%  open /network/layer_09','  _'][i-34]
            tx(d,(27,cy),s,18,'#b6edff' if i in [0,1,36,38] else '#67b2d5',1)
    elif n==2:
        im=Image.new('RGB',(W,H),'#071721');d=ImageDraw.Draw(im)
        rect(d,(21,22,1005,743),None,'#236c77',3)
        tx(d,(45,43),'SYNCHRONIZER      2CH    /    20 ms          LOCK',26,'#b3f5e3',1)
        for k in range(21):line(d,[(51+k*46,100),(51+k*46,656)],'#368386' if k%5==0 else '#1d4650',2)
        for k in range(13):line(d,[(51,100+k*46),(971,100+k*46)],'#368386' if k%3==0 else '#1d4650',2)
        for c in range(2):
            p=[(51+i,250+245*c+(.78+c*.18)*sin(i*.033)*86+24*sin(i*.112+c)+sin(i*.52)*r.random()*11+(107 if i%224 in [74,75] else 0)) for i in range(920)]
            for a in range(3):line(d,[(i,j+r.uniform(-5,5)) for i,j in p],'#368486',1)
            line(d,p,['#96ffe2','#77dbef'][c],4)
        tx(d,(49,686),'A   5.00 V     B   2.00 V      TRG   + 1.250 V     7.83 Hz',22,'#95f8e9',1)
    elif n==3:
        im=Image.new('RGB',(W,H),'#04142b');d=ImageDraw.Draw(im)
        for i in range(156):
            rad=30+240*i/155
            p=[(517+rad*cos(j*pi/180)*(1+.11*sin(i*.183+j*.21)),379+rad*sin(j*pi/180)*(1+.06*cos(i*.14+j*.21))) for j in range(361)]
            line(d,p,('#8ec8ff' if i%11==0 else '#376598'),1)
        for i in range(31):
            x=r.randrange(20,970);y=r.randrange(25,728);rect(d,(x-4,y-4,x+4,y+4),'#bde8fa');tx(d,(x+9,y-5),'%02X'%i,13,'#96f0ff',1)
        tx(d,(32,39),'W I R E D     /     D N S  -  0 0 3',20,'#b4e4ff',1)
        tx(d,(42,700),'NETWORK TOPOLOGY    ::    NODE 000149',18,'#b4e4ff',1)
        tx(d,(984,701),'23:48:12',22,'#b4e4ff',1,'rt')
    else:
        im=Image.new('RGB',(W,H),'#09223e');d=ImageDraw.Draw(im)
        for yy in range(76,671,30):
            tx(d,(76,yy),''.join(r.choice('01011100') for i in range(59)),23,'#65a4bc')
        rect(d,(140,235,884,512),'#abd8e4','#041428',4)
        rect(d,(152,246,872,285),'#31557a')
        tx(d,(171,254),'MAIL  /  通信記録',23,'#d7ecf3',4)
        tx(d,(216,354),'You have new mail.',35,'#14283a',3)
        rect(d,(634,425,826,481),'#abbfc9','#304352',4);tx(d,(730,451),'OK',24,'#193348',1,'mm')
    im=im.filter(ImageFilter.GaussianBlur(.58))
    a=np.array(im).astype('float32');ii,jj=np.mgrid[0:H,0:W]
    v=1-.28*((jj-W/2)/(W/2))**2-.21*((ii-H/2)/(H/2))**2
    a=a*(v*(.936+.063*np.cos(ii*pi*.83)))[:,:,None]+rng.normal(0,1.9,(H,W,1))
    b=Image.fromarray(np.clip(a,0,255).astype('uint8'))
    b=ImageChops.add(b,b.filter(ImageFilter.GaussianBlur(4)).point(lambda x:x*.13))
    save(b,'screen'+str(n))
for i in range(5):desktop(i)
# Crisp small print and equipment labels. One packed atlas rather than dozens of files.
names=[('NAVI','TACHIBANA  ·  GENERAL LABORATORIES'),('COOLING MODULE','C  /  028    WATER   TEMPERATURE'),('SYNCHRO','SYSTEM MONITOR  •  150 MHz'),('WIRED','046  /  ETHERNET  BRIDGE'),('V  90','AUDIO  ·  REFERENCE  /  TYPE II'),('H  D  D','SCSI   ID  =  03   /    EXT.'),('AC IN','100 V   50 / 60 Hz     2.2 A'),('CAUTION','高温注意   /   POWER OFF BEFORE SERVICE'),('TRINITRON','COLOR GRAPHIC DISPLAY'),('CORE  II','MULTI  /  PROCESSOR SYSTEM'),('M  8','OPTICAL     /     8 X   SPEED'),('00  21  97','TGL  /  MADE IN JAPAN'),('NAVI   ·   01','SYSTEM  DISK     /      起動ディスク'),('LOG   12.05','BACKUP   •   LAYER 09'),('電源','主電源  /  INPUT'),('LA   IN','REAL TIME PROCESSOR'),('DIGITAL','PCM  /  DAT  RECORDER'),('VECTOR','DS-14   /   MAGNETIC STORAGE'),('A / D','TACHIBANA  •  INTERFACE'),('PX-03','EXPERIMENTAL   /   DO NOT REMOVE'),('MEMORY','SIMM   /   32 MB'),('07  •  14','COOLANT   /  INLET'),('01','SERIAL  /  CALL'),('MODE','TUNING  /  INPUT'),('FREQ','10  ·  40  ·  100'),('TGL   71','GENERAL LABORATORIES'),('2400 bps','MODEM  /  DIGITAL'),('HDD  04','SYSTEM  /   SLOT 4'),('4072-25K','JUMPER   1  /  2'),('LAP  ·  09','MEDIA    /   TAPE  03'),('TAPE','SIDE  A     90 min'),('長期保存','RECORDS   1998. 07')]
im=Image.new('RGB',(2048,1024),'#182028');d=ImageDraw.Draw(im)
for i,(t,b) in enumerate(names):
    x=(i%4)*512;y=(i//4)*128
    dark=i%4 in [1,2];bg=('#292e33' if dark else '#dad6bf');fg=('#e3e0d4' if dark else '#182332')
    if i==7:bg='#dbb35b';fg='#321d12'
    rect(d,(x,y,x+511,y+127),bg)
    line(d,[(x+18,y+81),(x+491,y+81)],fg,2)
    tx(d,(x+18,y+15),t,47 if len(t)<14 else 40,fg,4 if any(ord(c)>128 for c in t) else 3)
    tx(d,(x+19,y+93),b,16,fg,4 if any(ord(c)>128 for c in b) else 1)
    if len(t)<10:
        for j in range(36):
            c=368+j*3
            if r.random()<.68:line(d,[(x+c,y+18),(x+c,y+60)],fg,r.randint(1,2))
save(im,'labels')
# A Japanese JIS keyboard's top legends. Page-space indices map to raised keycaps.
keys=[
'Esc F1 F2 F3 F4 F5 F6 F7 F8 F9 F10 F11 F12 PrtSc ScrLK Pause'.split(),
['~','1 !','2 @','3 #','4 $','5 %','6 ^','7 &','8 *','9 (','0 )','- _','= +','BS','Ins','Home','PgUp','Num','/','*','-'],
['Tab','Q','W','E','R','T','Y','U','I','O','P','[',']','¥','Del','End','PgDn','7','8','9','+'],
['Caps','A','S','D','F','G','H','J','K','L',';',"'",'Enter','4','5','6'],
['Shift','Z','X','C','V','B','N','M',',','.','/','Shift','↑','1','2','3','Ent'],
['Ctrl','Alt','無変換','','変換','かな','Alt','Ctrl','←','↓','→','0','.']]
kana='ぬふあうえおやゆよわほへたていすかんなにらせちとしはきくまのりれけむつさそひこみもねるめ'
im=Image.new('RGB',(2112,576),'#c7c3b4');d=ImageDraw.Draw(im)
for i,row in enumerate(keys):
    for j,k in enumerate(row):
        x,y=j*96,i*96
        bg='#aaa99f' if len(k)>1 and ' ' not in k else '#d0cdbd'
        if i==0 and j==0:bg='#a64e42'
        rect(d,(x,y,x+95,y+95),bg)
        if k:
            tx(d,(x+10,y+11),k,34 if len(k)==1 else 22,'#292c2d',4 if ord(k[0])>127 else 1)
            if i>=1 and i<5 and j>0 and (j<11 or i==1) and len(k)<4:tx(d,(x+79,y+80),kana[(i*10+j+2)%len(kana)],20,'#303841',4,'rb')
save(im,'keys')
import json
(out/'keymap.json').write_text(json.dumps(keys,ensure_ascii=False),encoding='utf8')
for k in range(6):
    im=Image.new('RGB',(640,880),'#d9d3c3');d=ImageDraw.Draw(im)
    if k<2:
        tx(d,(42,36),'TACHIBANA COMPUTERS     /     Technical reference      0'+str(k+6),15,'#353941',1)
        line(d,[(43,68),(592,68)],'#424544',2)
        tx(d,(40,98),['System bus pinout','Installing a drive'][k],35,'#262934',3)
        tx(d,(45,152),['メモリ拡張とアドレス設定','ディスクドライブの取り付け'][k],18,'#3d3940',4)
        for i in range(23):
            y=446+i*15
            for j in range(2):
                x=42+j*288
                for t in range(r.randint(4,8)):
                    l=r.randint(15,53)
                    if x+l>296+j*288:break
                    line(d,[(x,y),(x+l,y)],'#625f59',r.randint(2,4)); x+=l+8
        for i in range(7):
            x=86+i*68;rect(d,(x,220,x+42,314),None,'#2a3442',3)
            for j in range(7):line(d,[(x+2+j*6,315),(x+2+j*6,325+j*4),(526-i*7,325+j*4),(526-i*7,390)],'#374653',1)
            tx(d,(x+21,253),'U'+str(i),14,'#363e48',1,'mm')
        for j in range(3):
            line(d,[(51,375+j*10),(553,375+j*10)],'#606c76',2)
        if k==1:
            d.ellipse((350,191,494,359),outline='#8b3020',width=4)
            line(d,[(345,270),(198,233),(96,253)],'#8b3020',3)
        tx(d,(43,832),'NAVI    |    2 '+str(k+7)+'    —    Maintenance',14,'#4d4b47',1)
    elif k==2:
        rect(d,(0,0,640,880),'#1a3a49');rect(d,(0,0,640,184),'#9e3929');tx(d,(36,55),'NAVI',85,'#ddd4ba',3)
        tx(d,(38,220),'SERVICE   MANUAL',38,'#d3ceb8',0);tx(d,(38,281),'取扱説明書    1998',27,'#d3ceb8',4)
        eye(d,334,556,167,'#a9c8c4',1.9);tx(d,(68,812),'TACHIBANA GENERAL LABORATORIES',21,'#d3cfb8',1)
    elif k==3:
        rect(d,(0,0,640,880),'#b9b8a8');rect(d,(0,0,235,880),'#82342c')
        tx(d,(277,60),'NETWORK',42,'#252832',3);tx(d,(277,109),'PROTOCOLS',42,'#252832',3)
        for j in range(17):circle(d,444,533,19+j*10,'#424f52',2)
        tx(d,(277,813),'Volume 1    /   TCP / IP',19,'#252b2d',0)
    else:
        for j in range(30):
            y=62+25*j;line(d,[(29,y),(615,y)],'#8ca8b5',1)
            if j<25:
                x=68
                for word in range(r.randrange(4,12)):
                    t=r.randrange(16,57)
                    if x+t>593:break
                    line(d,[(x+q,y-3-r.randrange(4,15)*abs(sin(q*.63+word))**2) for q in range(0,t,2)],'#34434b',2)
                    x+=t+10
        line(d,[(59,24),(59,850)],'#b17b7c',2)
        for j in range(4):circle(d,195+75*j,256+j*81,41,'#913432',2)
    save(im,'paper'+str(k))
# Worn mask with scratches and finger streaks for glossy items.
def mask():
    n=1024
    a=Image.fromarray(np.clip(rng.normal(147,30,(n,n)),0,255).astype('uint8'))
    b=Image.fromarray(rng.integers(55,209,(30,30),dtype=np.uint8)).resize((n,n),Image.Resampling.BICUBIC)
    a=Image.blend(a,b,.6);d=ImageDraw.Draw(a)
    for t in range(950):
        x=r.random()*n;y=r.random()*n
        angle=r.random()*2*pi;L=r.uniform(1,66)*r.random()
        line(d,[(x,y),(x+L*cos(angle),y+L*sin(angle))],r.randint(56,212))
    for t in range(6):
        x=r.randint(5,n-30);y=r.randint(10,n-30);off=r.randint(0,140)
        for j in range(31):
            d.arc((x-j*1.6,y-j*1.7,x+47+j*1.6,y+52+j*1.5),off+r.randrange(15),off+r.randrange(146,240),fill=r.randrange(133,197),width=1)
    a.filter(ImageFilter.GaussianBlur(.65)).save(out/'grime.png')
mask()
print('Art plates:',len(list(out.glob('*.png'))))
