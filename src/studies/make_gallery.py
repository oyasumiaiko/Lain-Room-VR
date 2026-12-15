"""用自己的 Blender 渲染做版本与光色索引；不同命名和来源不会混在一起。"""
from pathlib import Path
from PIL import Image,ImageOps,ImageDraw,ImageFont,ImageStat
import hashlib,json,struct,sys
ROOT=Path(__file__).resolve().parents[2]
D=ROOT/'views-studies'
H=ROOT/'checks'/'studies'
REF=[
 ('01','LAYER 02 / NEW NAVI','Reference-led • setup night','Warm domestic ceiling / cobalt exterior'),
 ('01B','LAYER 03 / OPEN CASES','Reference-led • the floor repair scene','Neutral cream / honey oak / sleeping blue'),
 ('02','LAYER 09 / BACKLIT WINDOW','Reference-led • amber-window cut','Pale olive gold / one cold cyan screen'),
 ('04','LAYER 09 / PHOSPHOR NIGHT','Reference-led light variation','Ink-black / ice blue / a localized green bay'),
 ('03','LAYER 12 / LANDSCAPE','Reference-led • the room at Alice’s arrival','Pale gold against ink and dark-violet cable'),
]
STUDIES=[
 ('05','STUDY / SILVER MORNING','Interpretation • refined geometry','Overcast pearl / warm-neutral wood grain'),
 ('06','STUDY / LAST WARM LAMP','Interpretation • refined geometry','Amber washi / indigo glass / cold phosphor')
]
INK='#dce7ec';BG='#11191d';TEAL='#94c9df';BROWN='#dbab76';muted='#aabfca'
def font(prefer,sz):
    try:return ImageFont.truetype(str(Path.home().drive+'/Windows/Fonts/'+prefer),sz)
    except OSError:return ImageFont.load_default(sz)
def thumb(path,sz):
    with Image.open(path) as f:
        f.load()
        return ImageOps.fit(f.convert('RGB'),sz,Image.Resampling.LANCZOS)
def draw_top(d,left,title,sub,w):
    d.text((left,27),title,font=font('bahnschrift.ttf',48),fill=INK)
    d.text((left,88),sub,font=font('consola.ttf',22),fill=muted)
    d.line((left,120,w-left,120),fill='#39545f',width=1)
def block(d,x,y,title,subtitle,color=INK):
    d.text((x,y),title,font=font('consola.ttf',23),fill=color)
    d.text((x,y+29),subtitle,font=font('consola.ttf',17),fill=muted)
def montage(out,entries,cols=2,w=720):
    left=35;gap=20;top=154;h=w*2//3; step=h+78
    W=left*2+cols*w+(cols-1)*gap;H0=top+((len(entries)+cols-1)//cols)*step
    s=Image.new('RGB',(W,H0),BG);d=ImageDraw.Draw(s)
    draw_top(d,left,out[1],out[2],W)
    for j,(path,title,sub,color) in enumerate(entries):
        u=left+(j%cols)*(w+gap);v=top+(j//cols)*step
        s.paste(thumb(path,(w,h)),(u,v));d.rectangle((u,v,u+w-1,v+h-1),outline='#30424e')
        block(d,u,v+h+10,title,sub,color)
    s.save(D/out[0],quality=92,subsampling=0,optimize=True)
def raster(path,depth):
    with path.open('rb') as f:
        assert f.read(8)==b'\x89PNG\r\n\x1a\n'
        l,k=struct.unpack('>I4s',f.read(8))
        w,h,p,c=struct.unpack('>IIBB',f.read(10))
        assert l==13 and k==b'IHDR' and p==depth
    with Image.open(path) as v:
        v.load()
        m=float(ImageStat.Stat(v.convert('L')).mean[0])
    assert w>=1200 and m>3.8,(path,w,h,m)
    with path.open('rb') as f: digest=hashlib.file_digest(f,'sha256').hexdigest().upper()
    return {'width':w,'height':h,'color_bits':p,'luminance_mean':round(m,3),'sha256':digest}
def main():
    report={}
    for tag,title,src,palette in REF+STUDIES:
        for number in (1,2):
            p=D/(f'{tag}-{number}.png')
            report[p.name]=raster(p,16)
    extras=['02-3.png','03-3.png']
    for n in extras:
        p=D/n
        if p.exists():report[p.name]=raster(p,16)
    a=[]
    for tag,title,src,palette in REF:
        a.extend([(D/f'{tag}-1.png',title,src,TEAL),(D/f'{tag}-2.png','DETAIL VIEW',palette,INK)])
    montage(('Reference rooms.jpg','LAIN ROOM    /    SOURCE STUDIES','ENVIRONMENTAL RECONSTRUCTIONS  •  MODEL SHEETS / ANIME FRAMES'),a)
    light_entries=[
        (ROOT/'views-refined'/'01.png','ORIGINAL REFINED / BLUE HOUR','Previously delivered room',muted),
        *[(D/f'{tag}-1.png',title,palette,BROWN) for tag,title,_,palette in STUDIES],
    ]
    montage(('Same room - different light.jpg','SAME ROOM    /    LIGHT STUDIES','MATCHED DOORWAY • SAME GEOMETRY • PHYSICALLY CHANGED LIGHTS'),light_entries,cols=3,w=620)
    review=[(D/f'{tag}-1.png',title,src,TEAL if tag not in ('05','06') else BROWN)
            for tag,title,src,_ in REF+STUDIES]
    montage(('Scene index.jpg','LAIN ROOM    /    SEVEN SCENES','FLOOR PLAN VARIANTS  •  ADDITIONAL COLOR AND LIGHT'),review)
    for tag,title,src,palette in REF+STUDIES:
        thumb(D/f'{tag}-1.png',(1668,1112)).save(D/f'{tag} preview.jpg',quality=92,subsampling=0,optimize=True)
    (H/'render-manifest.json').write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
    print('STUDY GALLERY COMPLETE',len(report),'verified PNGs; scene and light contact sheets exported.')
if __name__=='__main__':main()
