from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
import calendar,random
out=Path(__file__).resolve().parents[1]/'assets/print'
def font(size,face='consola.ttf'):
    return ImageFont.truetype('C:/Windows/Fonts/'+face,size)
r=random.Random(7089);img=Image.new('RGB',(672,945),'#dad4bf');d=ImageDraw.Draw(img)
def typ(x,y,s,sz,clr,face='consola.ttf',align='lt'):
    d.text((x,y),s,font=font(sz,face),fill=clr,anchor=align)
ink='#262f36';rust='#8a3a2d'
typ(30,49,'7',174,rust,'arialbd.ttf')
typ(169,87,'1998',41,ink,'arialbd.ttf')
typ(169,141,'JULY    /    七月',36,ink,'msgothic.ttc')
typ(634,59,'平成十年',28,ink,'msgothic.ttc','rt')
d.line((36,239,636,239),ink,4)
for i,s in enumerate('日月火水木金土'):typ(78+i*86,286,s,27,ink if i not in [0,6] else rust,'msgothic.ttc','mm')
for j,w in enumerate(calendar.Calendar(firstweekday=6).monthdayscalendar(1998,7)):
    for i,n in enumerate(w):
        if n:typ(78+i*86,371+j*95,str(n),41,rust if i==0 else ink,'arial.ttf','mm')
    d.line((35,323+j*95,636,323+j*95),'#938a7d',1)
d.ellipse((220,431,277,499),outline='#834139',width=4)
d.line((34,815,636,815),ink,2)
typ(34,855,'立 花 総 合 研 究 所',21,ink,'msgothic.ttc')
typ(636,855,'TACHIBANA  /  98',22,ink,'consola.ttf','rt')
img.save(out/'calendar.png')
img=Image.new('RGB',(512,298),'#d3ba7a');d=ImageDraw.Draw(img)
for i,text in enumerate(['A   07 : 83','B   04 : 19','     21 : 09','    -  layer 09']):
    typ(39,27+i*62,text,36,'#394051','comic.ttf' if Path('C:/Windows/Fonts/comic.ttf').is_file() else 'consola.ttf')
d.line([(49,127),(225,113),(329,109)],rust,4)
img.save(out/'note.png')
