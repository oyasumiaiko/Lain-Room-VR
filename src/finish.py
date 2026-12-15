# Make a standalone, packed file. The Blender viewport is not locked to any camera.
if S.camera is None:
    section('90  •  Observation points')
    S.camera=cam('01  /  Doorway',(-.36,-2.15,1.55),(.07,1.15,.98),21.5)
# Set the image shown by Workbench deliberately; don't let a normal map or grime
# mask become the visible texture just because it was the last node added.
for m in bpy.data.materials:
    if not m.node_tree:continue
    opts=[n for n in m.node_tree.nodes if n.type=='TEX_IMAGE' and n.image and n.image.colorspace_settings.name=='sRGB']
    if opts:
        m.node_tree.nodes.active=opts[0]
        for i in m.node_tree.nodes:i.select=(i==opts[0])
    # An empty active texture slot makes Workbench fall back to the tinted diffuse swatch
    # instead of showing blue scan data from before the cloth was dyed. Cycles nodes untouched.
    if m.name.startswith(('Terry  /','Cotton  /','Bed  /  laundered','Bed  /  underside')):
        for node in m.node_tree.nodes:node.select=False
        swatch=m.node_tree.nodes.new('ShaderNodeTexImage')
        swatch.name='Solid  /  use dyed viewport swatch';swatch.label='Solid viewport only  •  use dyed material colour';swatch.location=(-1060,-585);swatch.hide=True
        m.node_tree.nodes.active=swatch
    if m in screens:m.diffuse_color=linear('88caff')
for obj in S.objects:
    if obj.name.startswith('Quiet glass') or obj.name.startswith('Beads  /  rain'):obj.display_type='WIRE'
for area0 in [a for sc in bpy.data.screens for a in sc.areas if a.type=='OUTLINER']:
    try:area0.spaces.active.show_restrict_column_render=True
    except AttributeError:pass
bpy.context.view_layer.update()
for screen in bpy.data.screens:
    for area0 in screen.areas:
        if area0.type!='VIEW_3D':continue
        sp=area0.spaces.active;sp.clip_start=.025;sp.clip_end=130;sp.lens=S.camera.data.lens*2
        sp.overlay.show_overlays=False;sp.show_gizmo=False
        sp.shading.type='SOLID';sp.shading.color_type='TEXTURE';sp.shading.light='STUDIO';sp.shading.show_cavity=True;sp.shading.cavity_type='WORLD';sp.shading.show_specular_highlight=True
        sp.shading.use_scene_world=True;sp.shading.use_scene_lights=True;sp.shading.use_scene_world_render=True;sp.shading.use_scene_lights_render=True
        rv=sp.region_3d;rv.view_perspective='PERSP';rv.view_rotation=S.camera.rotation_euler.to_quaternion() if S.camera.rotation_mode!='QUATERNION' else S.camera.rotation_quaternion
        rv.view_distance=2.1
        rv.view_location=S.camera.location + rv.view_rotation @ V((0,0,-rv.view_distance))
for ob in bpy.context.selected_objects:ob.select_set(False)
bpy.context.view_layer.objects.active=None
for im in bpy.data.images:
    if im.source=='FILE' and not im.packed_file:
        im.pack(); im.filepath='//assets/'+('scans' if '/scans/' in im.filepath.replace('\\','/') else 'print')+'/'+Path(im.filepath).name
inventory={'object_types':dict(Counter(o.type for o in S.objects)),'collections':{c.name:len(c.objects) for c in bpy.data.collections},'materials':len([m for m in bpy.data.materials if m.users]),'images':len([i for i in bpy.data.images if i.packed_file]),'camera':S.camera.name,'camera_positions':{o.name:tuple(round(x,3) for x in o.location) for o in S.objects if o.type=='CAMERA'},'source_faces':sum(len(o.data.polygons) for o in S.objects if o.type=='MESH')}
(ROOT/'checks'/'inventory.json').write_text(json.dumps(inventory,indent=2,ensure_ascii=False),encoding='utf8')
required=[im for im in bpy.data.images if im.source=='FILE' and im.users]
assert required and all(im.packed_file for im in required), "A linked scene image is not packed"
assert len(inventory['camera_positions'])==8 and S.camera.name.startswith('01'), "Viewpoint set incomplete"
assert all(o.data.materials and o.data.polygons for o in S.objects if o.type=='MESH'), "Empty or unshaded mesh"
progress('Pack / save: '+str(inventory['object_types']))
assert bpy.ops.wm.save_as_mainfile(filepath=str(ROOT/'Layer 09 - Lain.blend'),compress=True,relative_remap=False)=={'FINISHED'}
