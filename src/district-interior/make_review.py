from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont
d=Path(__file__).resolve().parents[2]/'checks/district-interior'
b=Image.new('RGB',(1700,960),'#171918');p=ImageDraw.Draw(b);f=lambda x:ImageFont.truetype('C:/Windows/Fonts/consola.ttf',x)
p.text((25,16),'DISTRICT    /    APARTMENT INTERIOR',font=f(32), fill='#eeebdf')
p.text((26,60),'1.55 m first-person review  ·  detailed residential common spaces',font=f(18),fill='#bcb5a3')
for i,(n,s) in enumerate([('01','UPPER CORRIDOR'),('03','DESCENT INTO THE ENTRY'),('05','APARTMENT / KITCHEN'),('04','LOBBY FITTINGS'),('06','FROM STREET THRESHOLD'),('07','GROUND-FLOOR LAUNDRY')]):
 x=24+(i%3)*552;y=99+(i//3)*427
 with Image.open(d/('Interior-'+n+'.png')) as q:
  assert q.size==(1440,1080)
  pic=ImageOps.fit(q.convert('RGB'),(540,405),Image.Resampling.LANCZOS)
 b.paste(pic,(x,y));p.text((x+10,y+372),n+' · '+s,font=f(17),fill='#faf2df',stroke_width=2,stroke_fill='#171816')
b.save(d/'Interior review.jpg',quality=91,subsampling=0,optimize=True)
