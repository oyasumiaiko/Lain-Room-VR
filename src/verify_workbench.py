"""Reproduce the saved free-perspective Solid/Texture shading as a Workbench test render."""
from pathlib import Path
import bpy
root=Path(__file__).resolve().parents[1]
S=bpy.context.scene;S.render.engine='BLENDER_WORKBENCH'
sp=next(a.spaces.active for a in bpy.data.screens['Layout'].areas if a.type=='VIEW_3D')
for attr in ['light','color_type','cavity_type','show_cavity','show_specular_highlight','studio_light']:
    setattr(S.display.shading,attr,getattr(sp.shading,attr))
S.render.resolution_x=1152;S.render.resolution_y=768
S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='8'
S.render.filepath=str(root/'checks/workbench.png')
S.render.use_compositing=False
bpy.ops.render.render(write_still=True)
print('SOLID TEXTURE RENDER COMPLETE',flush=True)
