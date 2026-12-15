from pathlib import Path
from PIL import Image, ImageDraw, ImageFont,ImageOps
P=Path(__file__).resolve().parent; R=P.parent.parent
c=Image.new('RGB',(1460,1072),'#202429'); d=ImageDraw.Draw(c); font=ImageFont.truetype('segoeui.ttf',22); small=ImageFont.truetype('segoeui.ttf',15)
d.text((22,9),'LAYER 09:  CABINET GEOMETRY',font=font,fill='#d7dde3')
d.text((908,16),'Same camera transforms  •  Independent OptiX test',font=small,fill='#aeb8c4')
for j,number in enumerate(('06','08')):
    for i,where in enumerate((R/'views',P)):
        with Image.open(where/(number+'.png')) as im:
            im=im.convert('RGB')
            tile=ImageOps.fit(im,(698,465))
        x=22+i*718;y=65+j*508
        c.paste(tile,(x,y))
        d.text((x,y-22),('BASE  /  ' if i==0 else 'REFINED DRAFT  /  ')+('H-02 controller bay' if j==0 else 'West cabinet intake'),font=small,fill='#d7dde3')
c.save(P/'Cabinet comparison.jpg',quality=90,subsampling=0)
