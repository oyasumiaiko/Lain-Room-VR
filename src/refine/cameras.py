"""新增近景只用于检查节点，不改变原有第一人称观察点。"""
from common import Context
import bpy
SPECS={
 '09':('Legends and bezel',(.196,1.184,1.155),(.266,1.625,.856),27,0,9.0),
 '10':('Service folio',(.221,-.578,.569),(-.289,-.014,.070),40,.930,8.0),
 '11':('Duvet and terminal',(.625,-.155,1.345),(1.46,-.855,.414),28,1.35,8.0),
 '12':('Union and reservoir',(-.839,-1.691,1.192),(-1.726,-1.482,.825),38,.978,9.0),
 '13':('Sash and shoulders',(1.040,.543,1.433),(1.982,1.283,1.233),29,1.23,8.0),
}
def ensure():
    ctx=Context('cameras');ctx.use('91  •  Detail | inspection points')
    for k,(n,p,t,lens,focus,aperture) in SPECS.items():
        label=f'{k}  /  {n}'
        if label not in bpy.data.objects:
            cam=ctx.h.cam(label,p,t,lens,focus)
            cam.data.clip_start=.015
            cam.data.dof.aperture_fstop=aperture
            cam.data.display_size=.065
    ctx.update()
