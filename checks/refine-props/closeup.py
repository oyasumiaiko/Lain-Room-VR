"""Matched, read-only floor prop close-up. The saved project camera is untouched."""
import bpy,sys,time
from pathlib import Path
from mathutils import Vector as V
s=bpy.context.scene
camera=bpy.data.cameras.new('QA only')
camera.lens=36
camera.clip_start=.015
ob=bpy.data.objects.new('QA props',camera)
s.collection.objects.link(ob)
ob.location=(-.573,-1.169,.943)
ob.rotation_mode='QUATERNION'
ob.rotation_quaternion=(V((-1.225,-2.094,.237))-ob.location).to_track_quat('-Z','Y')
s.camera=ob
s.render.engine='CYCLES'
s.cycles.device='CPU'
s.cycles.samples=20
s.cycles.use_adaptive_sampling=True
s.cycles.adaptive_threshold=.058
s.cycles.use_denoising=True
s.cycles.max_bounces=4
s.cycles.diffuse_bounces=2
s.cycles.glossy_bounces=2
s.render.resolution_x=936
s.render.resolution_y=642
s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG'
s.render.image_settings.quality=93
s.render.image_settings.color_depth='8'
s.render.filepath=str(Path(__file__).parent/(sys.argv[-1]+'.jpg'))
bpy.ops.render.render(write_still=True)
