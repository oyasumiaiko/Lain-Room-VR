"""输出高分图索引和同机位前后对照。"""
from pathlib import Path
from PIL import Image,ImageOps,ImageStat,ImageDraw,ImageFont
import struct,hashlib,json
R=Path(__file__).resolve().parents[2]
D=R/'views-animation';C=R/'checks'/'animation'
D.mkdir(exist_ok=True)
BG='#111928';INK='#edf2ee';MID='#a5b8c8';GOLD='#dfc58b';CYAN='#87c5f0'
def ft(n,sz):
    try:return ImageFont.truetype(str(Path.home().drive+'/Windows/Fonts/'+n),sz)
    except OSError:return ImageFont.load_default(sz)
def openimg(n):
    with Image.open(D/(n+'.png')) as v:
        v.load()
        return v.convert('RGB')
def montage(items,name,headline,sub,w=775,cols=2):
    g=20;x0=34;y0=125
    h=w*3//4
    W=2*x0+cols*w+(cols-1)*g;H=y0+((len(items)+cols-1)//cols)*(h+68)+12
    bw=Image.new('RGB',(W,H),BG);d=ImageDraw.Draw(bw)
    d.text((x0,20),headline,font=ft('bahnschrift.ttf',44),fill=INK)
    d.text((x0,78),sub,font=ft('consola.ttf',20),fill=MID)
    d.line((x0,108,W-x0,108),fill='#314263',width=1)
    for j,(n,title,line,col) in enumerate(items):
        x=x0+(j%cols)*(w+g);y=y0+(j//cols)*(h+68)
        im=ImageOps.fit(openimg(n),(w,h),Image.Resampling.LANCZOS)
        bw.paste(im,(x,y));d.rectangle((x,y,x+w-1,y+h-1),outline='#25375b')
        d.text((x,y+h+8),title,font=ft('consola.ttf',22),fill=col)
        d.text((x,y+h+33),line,font=ft('consola.ttf',17),fill=MID)
    bw.save(D/name,quality=92,subsampling=0,optimize=True)
def inspect(n):
    p=D/(n+'.png')
    with p.open('rb') as f:
        assert f.read(8)==b'\x89PNG\r\n\x1a\n'
        num,tag=struct.unpack('>I4s',f.read(8));w,h,depth,color=struct.unpack('>IIBB',f.read(10))
        assert num==13 and tag==b'IHDR' and depth==16 and abs(w*.75-h)<.01
    a=openimg(n);l=ImageStat.Stat(a.convert('L')).mean[0]
    assert l>7 and l<182 and w>=1280,(n,l,w,h)
    with p.open('rb') as f:hash=hashlib.file_digest(f,'sha256').hexdigest().upper()
    return dict(width=w,height=h,depth=depth,mean_luminance=round(l,2),sha256=hash)
def main():
    frames=['N1','N2','N3','W1','W2','M0','M1']
    stats={k:inspect(k) for k in frames}
    q=openimg('N1');q.thumbnail((1712,1284),Image.Resampling.LANCZOS);q.save(D/'Key frame.jpg',quality=94,subsampling=0,optimize=True)
    z=openimg('W1');z.thumbnail((1712,1284),Image.Resampling.LANCZOS);z.save(D/'Ochre window.jpg',quality=94,subsampling=0,optimize=True)
    montage([('M0','BEFORE / REFINED','Photoreal material treatment (Cycles)',GOLD),
             ('M1','AFTER / ANIMATION ART DIRECTION','New shape groups and painted lighting (Eevee)',CYAN)],
             'Matched doorway.jpg','PROTOCOL    /    BEFORE AND AFTER','MATCHED DOORWAY POSITION, LENS AND 4:3 CROP')
    montage([('N1','01 / THE THRESHOLD','Standing / night',CYAN),
             ('N2','02 / AT THE BACKBONE','Standing close / night',CYAN),
             ('N3','03 / KNEELING BY THE LOOM','Low angle / night',CYAN),
             ('W1','04 / OCHRE WINDOW','Standing / alternate cut',GOLD)],
            'Art direction sheet.jpg','LAYER 09    /    ANIMATION ART DIRECTION','INKY NAVY  •  PHOSPHOR GLOWS  •  WINDOW SILHOUETTES')
    (C/'render-manifest.json').write_text(json.dumps(stats,indent=2)+'\n',encoding='utf-8')
    print('ANIMATION ART DIRECTION GALLERY COMPLETE',len(stats),'verified 16-bit renders',flush=True)
if __name__=='__main__':main()
