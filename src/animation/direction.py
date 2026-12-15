"""动画版镜头与光色。光沿着场景里实际存在的窗、显像管与检修区域走。"""
from math import pi, radians
from mathutils import Vector as V, Quaternion
import bpy
from atelier import transform,activate

NIGHT='01  /  PROTOCOL · phosphor and ink'
BACKLIT='02  /  PROTOCOL · ochre window'
def world(s,name,hexcode,power):
    w=bpy.data.worlds.new(name);w.use_nodes=True
    a=w.node_tree.nodes.get('Background')
    a.inputs[0].default_value=transform(hexcode);a.inputs[1].default_value=power
    s.world=w
def _halation(s,threshold=1.4,strength=.29):
    t=bpy.data.node_groups.new(s.name+' / optical CRT halation','CompositorNodeTree')
    t.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
    n=t.nodes;links=t.links.new
    r=n.new('CompositorNodeRLayers');r.scene=s;r.layer=s.view_layers[0].name;r.location=(-420,105)
    h=n.new('CompositorNodeGlare');h.location=(-86,118)
    h.inputs['Type'].default_value='Fog Glow';h.inputs['Quality'].default_value='High'
    for k,v in {'Threshold':threshold,'Strength':strength,'Size':.37,'Smoothness':.36}.items():
        if k in h.inputs:h.inputs[k].default_value=v
    o=n.new('NodeGroupOutput');o.location=(258,106)
    links(r.outputs['Image'],h.inputs['Image']);links(h.outputs['Image'],o.inputs['Image'])
    s.compositing_node_group=t
def sky(c,look):
    h=c.h;c.use(look+'  |  outside plane')
    palette=('142039','182d53','2f4167') if look=='Night' else ('a38e63','d4bd7d','e8d69d')
    m=bpy.data.materials.new(look+' / brushed painted sky');m.use_nodes=True
    n=m.node_tree.nodes;l=m.node_tree.links.new;n.clear()
    tc=n.new('ShaderNodeTexCoord');tc.location=(-805,70)
    sep=n.new('ShaderNodeSeparateXYZ');sep.location=(-610,185);l(tc.outputs['UV'],sep.inputs[0])
    tex=n.new('ShaderNodeTexNoise');tex.location=(-610,-93);tex.inputs['Scale'].default_value=7.
    tex.inputs['Detail'].default_value=3.;tex.inputs['Roughness'].default_value=.62;l(tc.outputs['UV'],tex.inputs[0])
    shift=n.new('ShaderNodeMath');shift.location=(-404,-30);shift.operation='MULTIPLY_ADD'
    l(tex.outputs[0],shift.inputs[0]);shift.inputs[1].default_value=.37;shift.inputs[2].default_value=-.16
    var=n.new('ShaderNodeMath');var.operation='ADD';var.location=(-203,137)
    l(shift.outputs[0],var.inputs[1]);l(sep.outputs['Y'],var.inputs[0])
    rr=n.new('ShaderNodeValToRGB');rr.location=(2,137);l(var.outputs[0],rr.inputs[0])
    cr=rr.color_ramp;cr.interpolation='EASE'
    a,b=cr.elements;a.position=.22;b.position=.78;a.color=transform(palette[0]);b.color=transform(palette[2])
    cr.elements.new(.51).color=transform(palette[1])
    s=n.new('ShaderNodeEmission');s.location=(241,137);l(rr.outputs[0],s.inputs[0])
    s.inputs[1].default_value=.88 if look=='Night' else 1.05
    o=n.new('ShaderNodeOutputMaterial');o.location=(439,137);l(s.outputs[0],o.inputs['Surface'])
    plate=h.plate(look+' / broad weather beyond the sash',(8.35,.55,3.7),(32.,16.),m,'-X')
    plate.display_type='WIRE'
    plate.visible_shadow=False
    if hasattr(m.cycles,'emission_sampling'):m.cycles.emission_sampling='NONE'

def rig_night(c):
    s=c.s;h=c.h
    world(s,'Protocol / dark navy air','162741',.20)
    sky(c,'Night')
    c.use('Night  |  motivated illumination')
    h.area('Slit from a cold open window',(2.092,.156,1.83),(-.67,.78,1.08),1.59,18.2,'80a8ff',.72)
    h.area('Window return on plywood and pipe',(2.03,-.461,2.18),(-.46,1.64,1.33),1.03,8.6,'708fdf',.36)
    h.area('Hall return / weak steel blue',(-.333,-2.36,2.247),(.208,1.726,.934),.77,3.9,'827cd0',.63)
    h.area('Side cabinet glow / indigo-violet',(.952,-.803,1.857),(-1.009,.738,1.014),.59,4.6,'9781db',.32)
    h.area('Cooler monitor / focused luminescence',(-.996,.682,1.294),(-.98,.12,1.13),.378,7.4,'8bd4ff',.237)
    h.area('Front note on the clay-white cooler',(-.628,-.104,1.337),(-.901,.705,.682),.252,3.69,'a6c9ff',.203)
    h.area('The main pair has just booted',(.074,1.585,1.082),(.14,.92,.92),.343,4.15,'83c7ff',.221)
    h.area('Upper CRT / faded periwinkle',(.469,1.807,1.646),(.65,1.15,1.50),.217,4.25,'a39bfa',.164)
    h.area('Sideways CRT / a narrow crack',(1.302,1.409,.882),(.72,1.24,.80),.216,4.0,'89d4fc',.174)
    h.area('Green service ballasts into the aisle',(1.547,.489,.956),(1.09,.339,.781),.242,3.50,'8dc19a',.23)
    h.area('Compressed edge on green chest',(1.122,.333,1.197),(1.533,.560,.927),.222,2.65,'93c797',.181)
    h.area('Wired trace / reflection on terminal housings',(.572,1.78,2.048),(.401,1.585,1.262),.27,2.46,'8295ff',.24)
    h.area('Bed / thin violet rim',(1.058,-.281,1.423),(1.461,-.974,.268),.21,1.92,'8e79d2',.22)
    h.area('CRT behind the side frame',(-1.69,-.313,.95),(-1.52,-.91,.85),.231,3.14,'76b6e7',.181)
    h.area('Five watts off the underside',(.423,-.714,.631),(-.203,.397,.020),.61,2.25,'7a78bd',.24)
    _halation(s,1.35,.21)
def rig_warm(c):
    s=c.s;h=c.h
    world(s,'Protocol / yellow backlight in slate shadows','495b7b',.24)
    sky(c,'Ochre')
    c.use('Ochre  |  motivated illumination')
    h.area('Amber very broad sky',(2.221,.134,1.711),(-.71,.918,.76),1.88,29.,'fff0b4',.99)
    h.area('High strip of pale ochre',(2.167,.428,2.137),(-.262,.965,.894),1.06,13.3,'e1ce8d',.29)
    h.area('Cold CRT spilling very locally',(-.953,.722,1.243),(-.419,-.033,.713),.36,7.3,'78cafa',.22)
    h.area('Blue and distant off-window fill',(-.18,-2.112,2.21),(1.183,.902,.83),.72,2.12,'6588be',.5)
    h.area('Warm long bounce through power cables',(.053,-.89,1.708),(-.84,.87,.381),.498,2.3,'c49f62',.35)
    h.area('Thin cyan reflection along the side rack',(1.37,1.43,1.054),(.827,.816,.783),.236,3.1,'8acbf7',.156)
    _halation(s,1.45,.17)
def camera(c,short,p,t,lens,roll=0,primary=False):
    c.use('90  |  observation and drawing angles')
    h=c.h
    o=h.cam(short,p,t,lens)
    if roll:
        q=o.rotation_quaternion.copy() if o.rotation_mode=='QUATERNION' else o.rotation_euler.to_quaternion()
        o.rotation_mode='QUATERNION';o.rotation_quaternion=q@Quaternion((0,0,1),radians(roll))
    o.data.sensor_width=36
    o.data.sensor_fit='HORIZONTAL'
    o.data.clip_start=.024;o.data.clip_end=90
    o.data.display_size=.11
    if primary or c.s.camera is None:c.s.camera=o
    return o
def views_night(c,match=None):
    camera(c,'N1 / At the room threshold',(-.318,-2.186,1.553),(-.050,1.055,.947),23.7,.8,primary=True)
    camera(c,'N2 / At the backbone',(.19,-.97,1.47),(-.368,1.416,1.034),25.9)
    camera(c,'N3 / Kneeling by the loom',(-.111,-1.459,.922),(.152,1.487,1.091),24.8,-4.0)
    if match is not None:
        pos,rot,lens,source=match
        c.use('90  |  observation and drawing angles')
        o=c.h.cam('M1 / Exact previous doorway composition',pos,pos+rot@V((0,0,-4.)),lens)
        o.rotation_mode='QUATERNION';o.rotation_quaternion=rot;o.data.sensor_fit='HORIZONTAL';o.data.sensor_width=36
        o['Matched to']=source
def views_warm(c):
    camera(c,'W1 / Sill in the ochre cut',(-.349,.099,1.553),(1.964,.405,1.205),27.5,1.8,primary=True)
    camera(c,'W2 / From the clear aisle',(-.186,-.881,1.553),(1.387,.703,1.177),24.8)
def viewport(s):
    activate(s)
    p=s.camera.matrix_world.translation
    q=s.camera.matrix_world.to_quaternion()
    for screen in bpy.data.screens:
        for a in screen.areas:
            if a.type!='VIEW_3D':continue
            sp=a.spaces.active;rv=sp.region_3d
            sp.clip_start=.025;sp.clip_end=120;sp.lens=s.camera.data.lens*2
            # Blender restores Rendered as Solid on reopen. Material Preview with both scene flags persists.
            sp.shading.type='MATERIAL'
            sp.shading.use_scene_world=True;sp.shading.use_scene_lights=True
            sp.shading.use_scene_world_render=True;sp.shading.use_scene_lights_render=True
            sp.show_gizmo=False;sp.overlay.show_overlays=False
            rv.view_rotation=q;rv.view_perspective='PERSP';rv.view_distance=2.0
            rv.view_location=p+q@V((0,0,-2.0))
