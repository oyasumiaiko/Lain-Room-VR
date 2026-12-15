"""Verify resolutions and image data from the actual Cycles renders. Also make a compact overview."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps,ImageStat
import json,hashlib,sys,time
root=Path(__file__).resolve().parents[1]
out=root/'views'
notes=['At the door','Between the wires','At the console','By the sill','The other room','Boards and gaskets','After school','Service side']
lst={}
small=Image.new('RGB',(1840,4*689+86),'#121820');d=ImageDraw.Draw(small)
f=ImageFont.truetype('C:/Windows/Fonts/consola.ttf',24)
t=ImageFont.truetype('C:/Windows/Fonts/arialbd.ttf',38)
d.text((34,20),'LAYER 09     /     23:48',font=t,fill='#d1dfe9')
d.text((1800,40),'S E T A G A Y A     •     J U L Y    1 9 9 8',font=f,fill='#96b3c4',anchor='rm')
for i,name in enumerate(notes,1):
    path=out/f'{i:02}.png'
    if not path.is_file() and '--partial' in sys.argv:continue
    with Image.open(path) as im:
        im.load()
        assert im.width=={1:2688,2:2040,3:2040,4:2040,5:2040,6:1920,7:1920,8:1920}[i]
        assert im.width*2==im.height*3 and im.mode in ('RGB','RGBA')
        image=im.convert('RGB');stat=ImageStat.Stat(image.convert('L'));avg=stat.mean[0]
        assert 10<avg<238 and stat.stddev[0]>10
        bit=path.read_bytes();assert bit[24]==16
        lst[f'{i:02}']={'title':name,'size':im.size,'bit':bit[24],'average_luma':round(avg,2),'std':round(stat.stddev[0],2),'bytes':len(bit),'sha256':hashlib.sha256(bit).hexdigest()}
        print(i,name,im.size,bit[24],round(avg,2),len(bit),flush=True)
        x,y=32+((i-1)%2)*904,95+((i-1)//2)*689
        small.paste(image.resize((876,584),Image.Resampling.LANCZOS),(x,y))
        d.text((x,y+608),f'{i:02}  /  {name}',fill='#a9c1d0',font=f)
        if i==1:
            image.thumbnail((1968,1312),Image.Resampling.LANCZOS)
            image.save(out/'Doorway.jpg',quality=95,subsampling=0,optimize=True)
if len(lst)==8:
    small.save(out/'Contact sheet.jpg',quality=93,subsampling=0,optimize=True)
    (root/'checks/render_manifest.json').write_text(json.dumps(lst,indent=2,ensure_ascii=False),encoding='utf8')
    print('ALL EIGHT VIEWPOINTS VERIFIED',flush=True)
