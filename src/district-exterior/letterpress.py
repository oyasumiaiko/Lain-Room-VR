"""Original lettering / painted shopboards, water notices, cabinet and timetable transfers.
No external signage, photography, on-line font or fan artwork. All signs are fictional.
"""
from pathlib import Path
from PIL import Image,ImageFont,ImageDraw,ImageFilter,ImageOps,ImageChops
from functools import lru_cache
import json, random, os
here=Path(__file__).resolve().parent
R=random.Random(309)
S=4096
atlas=Image.new("RGB",(S,S),"#2c3442"); names={}
X=4;Y=4;ROW=0
fonts=['YuGothB.ttc','msgothic.ttc','YuGothM.ttc','impact.ttf']
@lru_cache(512)
def F(i,n):return ImageFont.truetype(str(Path(os.environ['WINDIR'])/'Fonts'/fonts[i]),max(1,n))
def label(img,xyxy,s,c,face=0,stroke=0,stroke_fill=None,track=False):
    x,y,X1,Y1=xyxy
    # Use black-type masks instead of a precomposed bitmap for the handmade storefront letters.
    a=Image.new('L',(4500,450),0); d=ImageDraw.Draw(a)
    d.text((14,10),s,font=F(face,132),fill=255,stroke_width=stroke)
    bb=a.getbbox()
    if not bb:return
    a=a.crop(bb).resize((int(X1-x),int(Y1-y)),Image.Resampling.LANCZOS)
    img.paste(c,(round(x),round(y),round(x)+a.width,round(y)+a.height),a)
def put(n,p):
    global X,Y,ROW
    w,h=p.size
    if X+w+5>=S:X=4;Y+=ROW+7;ROW=0
    assert Y+h+4<S,(n,X,Y,h)
    atlas.paste(p,(X,Y))
    # Duplicate texture edge by three pixels so trilinear filtering won't pick up adjacent labels.
    for a in range(1,4):
        for i in (0,w-1):atlas.paste(p.crop((i,0,i+1,h)),(X+i+(-a if i==0 else a),Y))
        for i in (0,h-1):atlas.paste(p.crop((0,i,w,i+1)),(X,Y+i+(-a if i==0 else a)))
    names[n]=[(X+.5)/S,1-(Y+h-.5)/2048,(X+w-.5)/S,1-(Y+.5)/2048];X+=w+7;ROW=max(ROW,h)
W='#efe5c6';K='#192638';D='#302438';red='#a73a36';blue='#274667';G='#2a5353'
shops=[
('静 川 書 店','古本・新刊・雑誌　　SHIZUKAWA BOOKS',G,W,'14'),
('松 原 電 器','テレビ ・ ラジオ ・ 電話　　松原電器店',W,blue,'16'),
('お 食 事　ゆ う','定　 食　 ・　 麺　 類　 ・　 丼',red,W,'20'),
('丸　屋　米　店','こ　め　・　み　そ　・　食　料　品','#413039',W,'05'),
('喫 茶　夜 光','Ｃ Ｏ Ｆ Ｆ Ｅ Ｅ　　喫茶と軽食','#513836','#e1bf8c','03'),
('つ ば め 洗 濯 店','クリーニング　／　ドライ・水洗い','#ced6c9','#2a4a68','22'),
('コ イ ン ラ ン ド リ ー','大 型 洗 濯 機　　夜 １１ 時 ま で','#24566a','#ece5b2','11'),
('北 町　青 果','旬の野菜とくだもの　　お届けします','#bcae74','#213d36','28'),
('ス ズ キ 自 転 車','パンク修理　／　販売・整備　　S CYCLE','#66424b',W,'13'),
('理 容　ア オ キ','B A R B E R　　A O K I','#ebdfc4','#293750','12')]
for i,(name,desc,bg,col,num) in enumerate(shops):
    p=Image.new('RGB',(880,184),bg);d=ImageDraw.Draw(p)
    d.rectangle((4,4,875,179),outline=col,width=3)
    d.line((19,125,860,125),fill=col,width=2)
    label(p,(58,24,825,111),name,col,i%2,1)
    label(p,(200,139,685,165),desc,col,1)
    put('shop'+str(i),p)
blades=['古本','電器','食事','米店','喫茶','白洋','洗濯','青果','輪業','理容']
for i,a in enumerate(blades):
    bg,fg=shops[i][2:4]
    p=Image.new('RGB',(154,398),bg);d=ImageDraw.Draw(p);d.rectangle((5,5,148,392),outline=fg,width=4)
    label(p,(24,31,128,154),a[0],fg,0,1)
    label(p,(24,178,128,300),a[1],fg,0,2)
    d.line((20,328,133,328),fill=fg,width=2);label(p,(34,348,120,370),'静 川',fg)
    put('blade'+str(i),p)
for n,bg,fg,t,s in [
('stop','#ad3331','#fff6de','止まれ',''),
('gas','#ac4836',W,'消火栓',''),
('st',' #214955'.strip(),W,'静 川 三 丁 目','SHIZUKAWA 3-CHOME'),
('park','#536442',W,'しずかわ児童遊園','ゴミはお持ち帰りください'),
('caution','#d6bd67',K,'飛 び 出 し 注 意','学 校 あ り　　最 徐 行'),
('coal','#f4eed4','#98412e','火 の 用 心','町内会  ・  消防団'),
('tube',W,G,'営業中','ＯＰＥＮ'),
('closed','#cdc8b6','#442c2b','準備中','ＣＬＯＳＥＤ'),
('paid',blue,W,'月 極 駐 車 場','無 断 駐 車 お 断 り'),
('gate',W,K,'朝 凪 荘','シ ズ カ ワ ３－８'),
('fire',W,'#923c37','消火器','ＦＩＲＥ'),
('rail',blue,W,'静 川 線','SHIZUKAWA LINE'),
('books',W,'#2a4535','古本　買います','文庫 ・ 雑誌 ・ マンガ'),
('bento','#8c3533',W,'お 弁 当','お 持 ち 帰 り'),
('ice','#e5e6d9',red,'つ め た い','よく冷えてます'),
('pet',blue,W,'空き缶・ビン','リサイクル'),
('coin','#324258',W,'硬貨投入口','10  50  100  500'),
('return','#893c38',W,'取　出　口','忘れものにご注意'),
('bus',W,G,'静 川 三 丁 目','路 線 バ ス　　北 口 行'),
('post','#ac3e31',W,'〒　郵 便','ＰＯＳＴ'),
('parking',blue,W,'Ｐ　空　車','２４ 時 間'),
('bill',W,K,'1000 円札','紙幣挿入口'),
('fiz','#9a413f',W,'シズカ 天然水','Ｓ Ｈ Ｉ Ｚ Ｕ Ｋ Ａ'),
('cross','#e6dbb0',red,'児 童 横 断','左右をよく見て'),
('quiet','#4d6053',W,'夜 は お 静 か に','静 川 町 内 会'),
('plate','#cdb560',K,'練馬４０　あ','３６－２８'),
('plate2','#cfcdc0',G,'品川５５　と','７１－２３'),
('rain','#ece2c7',blue,'雨やどり','明かりと珈琲'),
('meter','#babfb4',K,'０３６２７５','電力量計　/　６０Ｈｚ'),
('rail2','#dfcb93',K,'高さ制限 ３．８ｍ','橋 桁 注 意'),
('toys','#306277',W,'おもちゃ','模型 ・ 模型塗料'),
('canal',G,W,'静 川 緑 道','遊 歩 道　　３００ｍ'),
]:
    p=Image.new('RGB',(360,134),bg);d=ImageDraw.Draw(p)
    if s:
        d.rectangle((3,3,356,130),outline=fg,width=2);label(p,(26,18,334,77),t,fg,0,2)
        label(p,(59,94,301,117),s,fg,1)
    else:label(p,(10,20,350,116),t,fg,0,2)
    put(n,p)
for i,(t,b) in enumerate([('紅 茶','#7c4036'),('珈 琲','#392a27'),('緑 茶','#5d7e4d'),('レモン','#b99a36'),('ソーダ','#3d7d91'),('ココア','#6c4a37'),('天然水','#4972a4'),('みかん','#c56e36'),('ミルク','#aea891'),('ＣＯＦＦＥＥ','#514237')]):
    p=Image.new('RGB',(128,164),b);d=ImageDraw.Draw(p);d.rectangle((0,15,128,21),fill=W)
    d.ellipse((39,40,89,88),outline=W,width=5);d.line((64,33,64,94),fill=W,width=3)
    label(p,(10,103,118,135),t,W,0,2)
    put('can'+str(i),p)
for i in range(8):
    # Distinct small-surround reading, manga prints, promotion, linen flyers.
    bg,fg=[(blue,W),(W,red),('#534457','#d9bd95'),('#aac2bd',K),('#be9765',D),('#d2bcc0','#4a253a'),('#528078',W),('#ceba96',G)][i]
    p=Image.new('RGB',(238,335),bg);d=ImageDraw.Draw(p)
    a=['夏の古本市','町内祭','旅 と 夜','青い鳥','帰 郷','あの日','毎日新聞','おしらせ'][i]
    label(p,(17,22,221,66),a,fg,i%2,2)
    if i<7:
        d.ellipse((90,90,187,187),fill=fg);d.ellipse((103,95,196,174),fill=bg)
        for j in range(5):
            rad=R.randint(12,74);x=R.randint(24,218)
            d.polygon(((x-rad,248),(x,184-rad*.43),(x+rad,248)),fill=fg)
            d.line((20,268+j*7,R.randint(134,218),268+j*7),fill=fg,width=2)
        label(p,(158,309,222,322),'９月号' if i!=1 else '八 月',fg)
    else:
        for j in range(13):
            d.line((20,85+j*10,R.randint(152,218),85+j*10),fill=fg,width=2)
        label(p,(39,236,199,264),'ご近所の皆様へ',fg)
        label(p,(123,303,222,318),'町内会',fg)
    put('poster'+str(i),p)
for i in range(5):
    p=Image.new('RGB',(110,264),'#265159');d=ImageDraw.Draw(p);d.rectangle((3,3,106,260),outline=W,width=2)
    for j,c in enumerate('静川三丁目'):label(p,(39,9+34*j,71,41+34*j),c,W)
    d.line((10,185,100,185),fill=W,width=2)
    label(p,(20,200,90,248),str(11+i),W,1)
    put('addr'+str(i),p)
p=Image.new('RGB',(380,570),'#d5d1b7');d=ImageDraw.Draw(p)
label(p,(36,20,346,64),'静 川 三 丁 目 案 内 図',K)
d.rectangle((20,82,360,524),fill='#cdcfba',outline=K,width=4)
for i in range(6):
    for j in range(9):
        x=27+54*i;y=94+47*j;d.rectangle((x,y,x+R.randint(29,44),y+R.randint(24,40)),fill=R.choice(('#909a8a','#a0987d','#9fa19a','#b48c71')))
d.line((207,88,207,520),fill='#d86641',width=8)
d.line((25,320,355,320),fill='#7293a2',width=8)
d.ellipse((174,260,194,280),fill=red);label(p,(107,535,272,555),'現在地　●　町内会',K)
put('map',p)
p=Image.new('RGB',(323,550),W);d=ImageDraw.Draw(p)
label(p,(28,15,294,44),'バス時刻表',G)
for j in range(22):
    y=65+20*j;d.line((10,y,313,y),fill=G)
    label(p,(15,y+4,290,y+16),str(5+j%20)+'　　01　18　26　42　57',K,1)
put('timetable',p)
for i,t in enumerate(['１１０円','１００円','１２０円','つめたい','あたたかい','売 切','おつり']):
    p=Image.new('RGB',(156,48),[W,W,W,blue,red,K,K][i]);label(p,(11,6,145,42),t,K if i<3 else W,0,1)
    put('price'+str(i),p)
# A very restrained granulation, not a grunge overlay.
assert Y+ROW<2048
atlas=atlas.crop((0,0,S,2048))
mask=Image.effect_noise((S,2048),17).convert('RGB')
atlas=Image.blend(atlas,ImageChops.multiply(atlas,mask),.10)
atlas.save(here/'letterpress.png',compress_level=5)
(here/'letterpress.json').write_text(json.dumps(names,indent=1),encoding='utf8')
print(len(names),'original transfers;',X,Y+ROW,S)
