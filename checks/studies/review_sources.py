"""只作本次原画/剧照视觉比对，不进入项目贴图或输出图。"""
from pathlib import Path
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
from io import BytesIO
from PIL import Image,ImageOps,ImageDraw
import os,tempfile,sys
D=Path(tempfile.gettempdir())/'lain-room-visual-research';D.mkdir(exist_ok=True)
base='https://lainru.org/storage/gallery/Screenshots/'
URLS={
 'L02-setup-55':base+'layer_02_00055.jpg','L02-sill-51':base+'layer_02_00051.jpg',
 'L02-copland-59':base+'layer_02_00059.jpg','L02-login-60':base+'layer_02_00060.jpg',
 'L09-floor-04':base+'layer_09_00004.jpg','L09-canted-06':base+'layer_09_00006.jpg',
 'L09-leftscreen-09':base+'layer_09_00009.jpg','L09-blue-13':base+'layer_09_00013.jpg',
 'Konaka-L12-doorway':'https://cdn-ak.f.st-hatena.com/images/fotolife/y/yamaki_nyx/20180703/20180703145751.png',
}
URLS.update({f'Official-L{layer}-{i}':f'https://serial-experiments-lain.com/assets/images/layer/{layer}/{i}.jpg' for layer,N in ((2,10),(3,10),(9,10),(12,15)) for i in range(1,N+1)})
def get(pair):
    k,url=pair
    dest=D/(k+'.jpg')
    if dest.exists():
        return k,dest
    try:
        req=Request(url,headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/131.0.0.0 Safari/537.36'})
        with urlopen(req,timeout=12) as h:
            raw=h.read(10_000_000)
        a=Image.open(BytesIO(raw)).convert('RGB');a.thumbnail((980,760));a.save(dest,quality=93)
        return k,dest
    except Exception as ex:
        print(k,type(ex).__name__,str(ex)[:80])
        return k,None
with ThreadPoolExecutor(max_workers=5) as pool: res=dict(pool.map(get,URLS.items()))
for group,items in [('Reference frames (private)',[(k,p) for k,p in res.items() if p and not k.startswith('Official')])]+[(f'Official-L{g}',[(k,p) for k,p in res.items() if p and k.startswith(f'Official-L{g}-')]) for g in (2,3,9,12)]:
    if not items:continue
    cols=3;w,h=345,255
    board=Image.new('RGB',(cols*w,((len(items)+cols-1)//cols)*h),'#17232a');d=ImageDraw.Draw(board)
    for i,(k,p) in enumerate(items):
        x=i%cols*w;y=i//cols*h
        a=Image.open(p);a.thumbnail((w-18,h-32))
        board.paste(a,(x+(w-a.width)//2,y+(h-28-a.height)//2))
        d.text((x+8,y+h-20),k,fill='white')
    board.save(D/(group+'.jpg'),quality=92,subsampling=0)
print('REFERENCE REVIEW DIRECTORY',D,len([x for x in res.values() if x]),flush=True)
