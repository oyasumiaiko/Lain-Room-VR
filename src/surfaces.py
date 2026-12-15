"""Fetch measured Poly Haven PBR surfaces used by the set. Originals kept locally."""
from pathlib import Path
from concurrent.futures import ThreadPoolExecutor as Pool, as_completed
import json,subprocess,hashlib,sys
from PIL import Image,ImageOps,ImageDraw
ROOT=Path(__file__).resolve().parents[1]
cache=ROOT/'assets'/'scans';cache.mkdir(exist_ok=True,parents=True)
def get(link,p):
    if not p.exists():
        temp=p.with_suffix(p.suffix+'.part')
        subprocess.run(['curl.exe','-fsSL','--max-time','60','--retry','2','-A','LainRoom/1.0 (local Blender art scene)','-o',str(temp),link],check=True)
        temp.replace(p)
    return p
def jsonpath(name):
    f=get('https://api.polyhaven.com/files/'+name,cache/(name+'.json'))
    data=json.loads(f.read_text('utf8'))
    return data
def load(n,k,rx):
    vv=jsonpath(n)
    v=vv[k].get(rx,vv[k]['1k'])['jpg']
    out=cache/(n+'_'+k+'.jpg')
    get(v['url'],out)
    if v.get('md5'):assert hashlib.md5(out.read_bytes()).hexdigest()==v['md5']
    Image.open(out).verify()
    print(n,k,out.stat().st_size,flush=True)
names={'oak_veneer_01':'2k','wood_table_worn':'2k','white_plaster_02':'2k','rough_linen':'1k','cotton_jersey':'1k','brown_leather':'1k','terry_cloth':'1k','grey_oak_veneer_01':'2k'}
with Pool(5) as p:
    for n,v in zip(names,p.map(jsonpath,names)):
        print(n,list(v),flush=True)
    f=[p.submit(load,n,k,r) for n,r in names.items() for k in ['Diffuse','Rough','nor_gl'] if k in jsonpath(n)]
    for future in as_completed(f):
        try:future.result()
        except Exception as e:print(e)
col=Image.new('RGB',(1000,560),'#141415')
for i,n in enumerate(names):
    image=cache/(n+'_Diffuse.jpg')
    if image.exists():
        x=(i%4)*250;y=i//4*280
        col.paste(ImageOps.fit(Image.open(image).convert('RGB'),(250,250)),(x,y));ImageDraw.Draw(col).text((x+12,y+255),n)
col.save(ROOT/'checks/scans.jpg')
