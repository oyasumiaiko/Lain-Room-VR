from pathlib import Path
import bpy,sys,math
from mathutils import Vector
root=Path(__file__).resolve().parents[2];OUT=root/'checks/district-exterior'
s=bpy.context.scene
opts=sys.argv[sys.argv.index('--')+1:];W=int(opts[0]);N=int(opts[1]);EX=1.6-3.11
CAM={
 'exit':((3.11,-7.15,EX),(14.4,-5.66,-.20),29),
 'gate':((4.66,-7.15,EX),(10.32,-1.35,-.57),27),
 'lane':((4.65,.973,EX),(8.41,7.16,-.46),28),
 'south':((4.63,3.602,EX),(8.5,-7.56,-.56),27),
 'window':((2.176,1.02,1.52),(14.6,2.48,1.97),27),
 'shop':((11.92,-5.76,EX),(14.48,-5.72,-1.52),27),
 'books':((12.53,-6.133,EX),(14.32,-5.41,-1.58),39),
 'fromPark':((28.796,14.15,EX),(21.81,17.3,-1.22),26),
 'park':((24.78,16.27,EX),(26.655,21.522,-1.862),27),
 'cross':((12.1,3.60,EX),(16.52,12.2,-.72),26),
 'alley':((14.28,4.40,EX),(27.24,7.76,-.69),28),
 'corner':((31.25,4.4,EX),(30.67,-4.77,-.67),28),
 'reverse':((30.53,4.42,EX),(14.52,8.37,-.67),28),
 'west':((-15.54,2.64,EX),(-16.54,-11.24,-.71),28),
 'toward':((12.07,2.68,EX),(3.33,-5.61,-.21),27),
 'far':((8.52,29.78,EX),(9.54,47.36,-.53),27),
 'vender':((11.95,-3.31,EX),(13.53,-1.67,-1.77),28),
 'platform':((4.667,-12.2,EX),(6.87,-20.06,-.41),27),
 'left':((2.97,-7.14,EX),(4.65,4.22,-.67),27),
 'map':((7,-1,111),(7,-1,-3.11),32)
}
s.render.engine='CYCLES';p=bpy.context.preferences.addons['cycles'].preferences;p.compute_device_type='OPTIX';p.refresh_devices()
for dev in p.devices:dev.use=dev.type=='OPTIX'
s.cycles.device='GPU' if any(d.use for d in p.devices) else 'CPU';s.cycles.samples=N;s.cycles.use_denoising=True;s.cycles.adaptive_threshold=.043 if N>12 else .088
s.cycles.max_bounces=4;s.cycles.diffuse_bounces=2;s.cycles.glossy_bounces=2
s.render.resolution_x=W;s.render.resolution_y=round(W*.643);s.render.resolution_percentage=100
s.render.image_settings.file_format='JPEG';s.render.image_settings.quality=96;s.render.use_persistent_data=True
data=bpy.data.cameras.new('Survey');cam=bpy.data.objects.new('Survey',data);s.collection.objects.link(cam);s.camera=cam
for key in opts[2:]:
    pos,target,lens=CAM[key]
    data.lens=lens;data.clip_start=.015;data.clip_end=365
    cam.location=pos;cam.rotation_euler=(Vector(target)-Vector(pos)).to_track_quat('-Z','Y').to_euler()
    s.render.filepath=str(OUT/(key+'.jpg'));bpy.ops.render.render(write_still=True)
    print('RENDERED',key,flush=True)
