"""参考版共用的少量房间原画要点，不改精修版的空间。"""
from mathutils import Vector as V
from math import pi
PANELS=((-.34,-.94,2.5),(-.34,.856,2.5))
def apply(ctx):
    h=ctx.h
    touched=ctx.drop_where(lambda o:o.name.startswith(('Ceiling medallion','Light fixture  /','Opal glass  /  switched off','Switch pull','Switch toggle','Early ceiling fixture','Early / ceiling panel','Early fluorescent ceiling','Early / fluorescent panel','A8 ceiling fixture /')) or any(k in o.name.lower() for k in ('beads  /  rain on sash','wet glazing / gravity streaks')))
    ctx.use('settei room fittings')
    paint=ctx.material('White enamel trim')
    gasket=ctx.material('CRT  /  aperture mask')
    screwmat=ctx.material('Nickel')
    diffuser=h.mat(ctx.tag+' /  cold rolled opal panel','dad9c2',.37,coat=.13,trans=.12,micro=380,grit=.065,
                   noise=7,emit=.60 if ctx.tag in {'01','01B'} else 0)
    for i,(x,y,z) in enumerate(PANELS):
        # 两块吸顶浅板保留独立铝遮罩、接缝、磨砂罩和卡扣。
        h.box(f'Ceiling A8 / flat mounting shoe {i+1}',(x,y,2.532),(.940,.546,.023),paint,.0031)
        h.box(f'Ceiling A8 / rubber dust line {i+1}',(x,y,2.516),(.913,.518,.010),gasket,.0015)
        for s in (-1,1):
            h.box('Fluorescent / long lacquer return',(x,y+s*.255,2.505),(.911,.020,.02),paint,.0019)
            h.box('Fluorescent / short lacquer return',(x+s*.445,y,2.505),(.024,.492,.02),paint,.0019)
            h.box('Fluorescent / hinged retainer',(x+s*.451,y,2.5),(.030,.062,.010),screwmat,.0011)
        h.box(f'Ceiling A8 / prismatic opal {i+1}',(x,y,2.498),(.870,.481,.0105),diffuser,.0024)
        for k in range(17):
            h.rod('Fluorescent / micro-prism extrusion',
                  (x-.423,y+(k-8)*.025,2.4927),(x+.423,y+(k-8)*.025,2.4927),.00040,diffuser,6,0)
    ctx.note('Inside | RESTORE A8/A9 bedroom final model sheets, https://lainarchive.com/books/inside-restore/pages/0223.jpg and /0224.jpg',
             '参考场景用两块浅矩形吸顶灯、靠窗的低床和百叶柜；没有照搬旧版的圆灯。',
             '相对关系取自决定稿；灯具精确尺寸、内部构造与坐标为合理补形。')
