"""后台比对进入该文件时的 Solid/Texture 颜色；不模拟鼠标或键盘。"""
import bpy,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent))
from common import FINAL,AUDITS
assert bpy.app.background and Path(bpy.data.filepath).resolve()==FINAL.resolve()
s=bpy.context.scene;sp=next(a.spaces.active for a in bpy.data.screens['Layout'].areas if a.type=='VIEW_3D')
assert sp.region_3d.view_perspective=='PERSP' and sp.shading.type=='SOLID' and sp.shading.color_type=='TEXTURE'
s.render.engine='BLENDER_WORKBENCH'
for a in ('light','color_type','cavity_type','show_cavity','show_specular_highlight','studio_light'):
    setattr(s.display.shading,a,getattr(sp.shading,a))
s.render.resolution_x=1152;s.render.resolution_y=768;s.render.resolution_percentage=100
s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='8'
s.render.filepath=str(AUDITS/'workbench.png');s.render.use_compositing=False
bpy.ops.render.render(write_still=True)
assert Path(s.render.filepath).stat().st_size>100_000
print('REFINED SOLID TEXTURE RENDER COMPLETE',flush=True)
