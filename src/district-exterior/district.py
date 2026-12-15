from shire import *
import shire,facades,streets
def run(mode):
    prepare()
    streets.walking()
    facades.town()
    import lines,horizon
    lines.network()
    horizon.depth()
    import market,traffic,corners
    market.main()
    traffic.main()
    corners.main()
    import park,planting
    park.main()
    planting.main()
    # INSERTS
    scene=shire.S
    dest=OUT if mode=='final' else REPORT/'sketch.blend'
    scene['Project']='Shizukawa · 静川三丁目 / 1998'
    scene['Date line']='After the late rain. Painted backdrop extended into walkable geometry.'
    scene['Units']='m | landing z=-3.11 / drive z=-3.17'
    scene['Root collection']='DISTRICT_EXTERIOR'
    scene.camera=None
    bpy.context.view_layer.update()
    for scr in bpy.data.screens:
        for a in scr.areas:
            if a.type=='VIEW_3D':
                sp=a.spaces.active
                sp.overlay.show_overlays=False;sp.clip_start=.018;sp.clip_end=360
                sp.shading.type='SOLID';sp.shading.color_type='MATERIAL';sp.lens=36
                v=sp.region_3d;v.view_perspective='PERSP';v.view_distance=8.6
                t=Vector((14.1,-4.62,-.96));p=Vector((4.63,-7.15,-1.51))
                v.view_rotation=(t-p).to_track_quat('-Z','Y');v.view_location=p+(t-p).normalized()*v.view_distance
    bpy.ops.file.pack_all()
    progress('Saving '+str(dest))
    bpy.ops.wm.save_as_mainfile(filepath=str(dest),compress=True,check_existing=False)
    f={'objects':len(scene.objects),'mesh modules':COUNT['modules'],'instances':COUNT['instances'],'polygons':COUNT['mesh faces'],'vertices':COUNT['mesh points'],'lights':len(NIGHT),'collections':len(COL),'image_sources':{x.name:bool(x.packed_file) for x in bpy.data.images if x.source=='FILE'},'file_size_MB':round(dest.stat().st_size/1048576,2),'elapsed':time.time()-t0}
    (REPORT/(mode+'-manifest.json')).write_text(json.dumps(f,indent=2),encoding='utf8')
    progress(str(f));print('SHIZUKAWA COMPLETE',flush=True)
