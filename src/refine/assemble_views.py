"""生成方便浏览的 JPEG、同机位 A/B 对照和渲染校验记录。"""
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageStat
import hashlib,json,struct
ROOT=Path(__file__).resolve().parents[2]
C=ROOT/'checks'/'refined'
V=ROOT/'views-refined';V.mkdir(exist_ok=True)
names=['At the door','Between the wires','At the console','By the sill','The other room','Boards and gaskets','After school','Service side','Legends and bezel','Service folio','Duvet and terminal','Union and reservoir','Sash and shoulders']
BG='#0e1720'
INK='#dee5e6'
TEXT='#a3b7c2'
BLUE='#71afce'
GOLD='#d4a983'
def font(file,size):
    f=Path.home().drive+'/Windows/Fonts/'+file
    try:return ImageFont.truetype(f,size)
    except OSError:return ImageFont.load_default(size)
head=font('bahnschrift.ttf',47)
label=font('consola.ttf',23)
cap=font('consola.ttf',18)
def file(k,d=V):return d/f'{k:02d}.png'
def im(k,d=V):
    p=file(k,d)
    with Image.open(p) as f:
        f.load()
        return f.convert('RGB')
def gallery(grid,out,columns=2,thumbw=760,tag='REFINED VIEW SET'):
    gap=24;left=34;top=128;thh=round(thumbw*2/3);tall=thh+57
    h=top+((len(grid)+columns-1)//columns)*tall+12
    total=2*left+columns*thumbw+(columns-1)*gap
    sheet=Image.new('RGB',(total,h),BG);ds=ImageDraw.Draw(sheet)
    ds.text((left,23),'LAYER 09    /    23:48',font=head,fill=INK)
    ds.text((left+1,83),tag+'    •    SETAGAYA, JULY 1998',font=label,fill=TEXT)
    ds.line((left,112,total-left,112),fill='#365061',width=1)
    for i,(picture,title,sub,color) in enumerate(grid):
        x=left+(i%columns)*(thumbw+gap);y=top+(i//columns)*tall
        picture=ImageOps.fit(picture,(thumbw,thh),Image.Resampling.LANCZOS)
        sheet.paste(picture,(x,y));ds.rectangle((x,y,x+thumbw-1,y+thh-1),outline='#253640')
        ds.text((x,y+thh+8),title,font=label,fill=color)
        ds.text((x,y+thh+32),sub,font=cap,fill=TEXT)
    sheet.save(out,quality=92,subsampling=0,optimize=True)
def inspect_png(p,expected_depth):
    with p.open('rb') as f:
        assert f.read(8)==b'\x89PNG\r\n\x1a\n',str(p)
        length,tag=struct.unpack('>I4s',f.read(8));w,h,depth,color=struct.unpack('>IIBB',f.read(10))
        assert tag==b'IHDR' and length==13 and depth==expected_depth,(p,depth)
    with Image.open(p) as a:
        a.load(); m=ImageStat.Stat(a.convert('L')).mean[0]
    assert w>900 and h>550 and 5<m<130,(p,w,h,m)
    return {'width':w,'height':h,'bits':depth,'luminance_mean_8bit':round(m,2),'sha256':hashlib.file_digest(p.open('rb'),'sha256').hexdigest().upper()}
def main():
    checks={}
    for d,depth in [(V,16),(C/'before',8),(C/'after',8)]:
        checks[d.name]={f'{k:02d}':inspect_png(file(k,d),depth) for k in range(1,14)}
    for k in range(1,14):
        key=f'{k:02d}'
        assert all(checks['before'][key][axis]==checks['after'][key][axis] for axis in ('width','height','bits'))
    for k,n,y in [(1,'Doorway',1968),(9,'Keyboard and bezel',1824),(12,'Coolant unions',1656)]:
        img=im(k);img.thumbnail((y,round(y*2/3)),Image.Resampling.LANCZOS)
        img.save(V/(n+'.jpg'),quality=92,subsampling=0,optimize=True)
    gallery([(im(i),f'{i:02d}  /  {names[i-1]}','First-person viewpoint' if i<=8 else 'Model inspection',INK)
             for i in range(1,9)],V/'Contact sheet.jpg',tag='REFINED  •  FIRST PERSON')
    gallery([(im(i),f'{i:02d}  /  {names[i-1]}','Refined edition',INK)
             for i in [6,8,9,10,11,12,13,4]],V/'Detail sheet.jpg',tag='REFINED  •  CLOSE INSPECTION')
    sel=[(1,'Doorway and walking approach'),(9,'Legends, glass & worktop'),(6,'Chassis staging & seated pipes'),(12,'Fluid and mechanical unions'),
         (10,'Bound paper and floor cable routes'),(11,'Computer feet and mattress clearance'),(13,'Sash and toy contacts')]
    gallery([(im(k,d),f'{k:02d}  /  {phase}',desc,color)
             for k,desc in sel
             for phase,d,color in [('ORIGINAL',C/'before',GOLD),('REFINED',C/'after',BLUE)]],
            V/'Before and after.jpg',thumbw=690,tag='MATCHED A/B  •  SAME CAMERA, SAME RENDER SETTINGS')
    # 门洞站位另有一张不会改变分辨率的 A/B 图。
    gallery([(im(1,d),'01  /  '+n,'Standing at the entry',c)
             for n,d,c in [('ORIGINAL',C/'before',GOLD),('REFINED',C/'after',BLUE)]],
             V/'Doorway comparison.jpg',thumbw=775,tag='MATCHED A/B  •  FIRST PERSON')
    (C/'render-verification.json').write_text(json.dumps(checks,ensure_ascii=False,indent=2),encoding='utf8')
    print('39 validated render files at 13 matched pairs and 13 final optics; delivery sheets saved.')

if __name__=='__main__':main()
