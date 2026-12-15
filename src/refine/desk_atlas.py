"""Rebuild keycap ink atlas and small OEM dial transfer from local system fonts.
Run: uv run --offline --no-project --with pillow python src/refine/desk_atlas.py
The resulting textures are embedded by desk.py. No font files are shipped."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import json, os
root=Path(__file__).resolve().parents[2]
out=root/'assets'/'refined'/'desk';out.mkdir(parents=True,exist_ok=True)
orig=json.loads((root/'assets/print/keymap.json').read_text(encoding='utf8'))
fonts=Path(os.environ['SystemRoot'])/'Fonts'
latin=ImageFont.truetype(str(fonts/'arialbd.ttf'),36)
mini=ImageFont.truetype(str(fonts/'arialbd.ttf'),21)
kana=ImageFont.truetype(str(fonts/'msgothic.ttc'),34)
jmini=ImageFont.truetype(str(fonts/'msgothic.ttc'),23)
tile=128
im=Image.new('L',(tile*22,tile*6),0)
d=ImageDraw.Draw(im)
jp0=list('ぬふあうえおやゆよわほへ')
jp1=list('たていすかんなにらせ゛゜む')
jp2=list('ちとしはきくまのりれけ')
jp3=list('つさそひこみもねるめ')
def put(x,y,top,right='',sub=''):
    def letters(s,x0,y0,anchor='lt',face=latin,stroke=0):
        if s:d.text((x+x0,y+y0),s,font=face,fill=255,stroke_width=stroke,anchor=anchor)
    if '\n' in top:
        for i,t in enumerate(top.split('\n')):letters(t,12,27+i*26,face=jmini)
    else:
        face=latin if len(top)<3 else mini
        if any(ord(c)>255 for c in top) and all(ord(c)>255 for c in top):face=jmini if len(top)>2 else kana
        letters(top,14,20,face=face)
    letters(right,111,18,'rt',mini)
    letters(sub,111,107,'rb',kana,1)
for i,row in enumerate(orig):
    for j,k in enumerate(row):
        a,b,c=k,'',''
        if i==1:
            if j==0:a='半角\n全角'
            elif 1<=j<=12:a=str(j%10) if j<=10 else ['-','^'][j-11];b='!"#$%&'+chr(39)+'() =~';b=b[j-1].strip();c=jp0[j-1]
            elif j==13:a='BS'
        if i==2 and 1<=j<=13:
            c=jp1[j-1]
            if j in (11,12,13):a,b={11:('@',chr(96)),12:('[','{'),13:('¥','|')}[j]
        if i==3 and 1<=j<=11:c=jp2[j-1];b='+' if j==10 else '*' if j==11 else ''
        if i==4 and 1<=j<=10:c=jp3[j-1];b='<' if j==8 else '>' if j==9 else '?' if j==10 else ''
        if k=='Num':a='Num Lk'
        if k=='Ent':a='Enter'
        if k=='BS':a='BS'
        put(tile*j,tile*i,a,b,c)
rgba=Image.new('RGBA',im.size,(56,54,48,255));rgba.putalpha(im)
rgba.save(out/'keys-v2.png')
im=Image.new('RGBA',(1024,256),(0,0,0,0));d=ImageDraw.Draw(im)
titles=['MENU','▲','▼','◀','▶','POWER','SYNC','DATA','AUX']
for i,t in enumerate(titles):
    x=round(1024*(i%6+.5)/6)
    y=67+128*(i//6)
    d.text((x,y),t,font=ImageFont.truetype(str(fonts/'arialbd.ttf'),29),fill=(186,180,156,255),anchor='mm')
im.save(out/'transfers-v2.png')
