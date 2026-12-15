from PIL import Image,ImageDraw,ImageFont,ImageOps
from pathlib import Path
import struct,hashlib,json
root=Path(__file__).resolve().parents[2]; p=root/'views-painted'
stats={}
for n in ('Original doorway','Painted doorway','Cooler detail','Console detail'):
 f=p/(n+'.png')
 if n=='Console detail' and not f.is_file():continue
 with f.open('rb') as q:
  b=q.read(32)
 w,h,depth,c=struct.unpack('>IIBB',b[16:26])
 assert depth==16 and (w,h)==(1920,1440)
 with Image.open(f) as q:q.load(); pic=q.convert('RGB')
 if n!='Original doorway':
  q=pic.copy();q.thumbnail((1664,1248),Image.Resampling.LANCZOS);q.save(p/(n+'.jpg'),quality=94,subsampling=0,optimize=True)
 stats[n]=dict(w=w,h=h,depth=depth,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
b=Image.new('RGB',(1760,796),'#111821');d=ImageDraw.Draw(b);fg='#edf1f2';blue='#8abae9'
fnt=lambda s:ImageFont.truetype('C:/Windows/Fonts/consola.ttf',s)
d.text((36,22),'LAYER 09  /  PAINTED BACKGROUND',font=fnt(39),fill=fg)
d.text((38,77),'REFINED BASE AND PAINTED PASS  /  IDENTICAL DOORWAY CAMERA, 4:3',font=fnt(20),fill=blue)
for i,n in enumerate(('Original doorway','Painted doorway')):
 with Image.open(p/(n+'.png')) as q:
  b.paste(ImageOps.fit(q.convert('RGB'),(824,618),Image.Resampling.LANCZOS),(36+i*864,123))
 d.text((36+i*864,755),('BEFORE / REFINED','AFTER / PAINTED BACKGROUND')[i],font=fnt(23),fill=fg)
b.save(p/'Matched doorway.jpg',quality=94,subsampling=0,optimize=True)
(root/'checks/painted/render-manifest.json').write_text(json.dumps(stats,indent=2),encoding='utf8')
print('PAINTED BOARD VERIFIED',len(stats))
