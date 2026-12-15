"""Layer 09 动画美术版：色指定、模型助手和可编辑空间。"""
from __future__ import annotations
from pathlib import Path
from importlib.util import spec_from_file_location,module_from_spec
from contextlib import contextmanager
from mathutils import Vector as V, Matrix, Quaternion, Euler
from types import SimpleNamespace
import bpy,sys,math,random,hashlib,json

ROOT=Path(__file__).resolve().parents[2]
REFINED=ROOT/'Layer 09 - Lain - Refined.blend'
STUDIES=ROOT/'Lain Room - Scene Studies.blend'
ORIGINAL=ROOT/'Layer 09 - Lain.blend'
FINAL=ROOT/'Lain Room - Animation Art Direction.blend'
CHECKS=ROOT/'checks'/'animation'
VIEWS=ROOT/'views-animation'
BOUND={
 ORIGINAL:'BA052735332F2C9C319BBAA74F80A9486F8106D861E241BC463936943192BD23',
 REFINED:'12BC9F8FB4A1C7F59B270FA24F958E55A8AB67BB216FC74317ADD8527BF10308',
 STUDIES:'A5CE0C648874D6DB551E135634E8432B80721DE56589FB8663C69AB836273B8E'
}
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest().upper()
def module(name,p):
    sp=spec_from_file_location(name,p);m=module_from_spec(sp);sp.loader.exec_module(m);return m
HELP=module('original_workshop_helpers_r3',ROOT/'src/refine/common.py')
def transform(c):
    if not isinstance(c,str):return tuple(c[:3])+(1.,)
    c=c.lstrip('#'); v=[int(c[k:k+2],16)/255 for k in (0,2,4)]
    return tuple(x/12.92 if x<.04045 else ((x+.055)/1.055)**2.4 for x in v)+(1.,)
def painted(name,colors,edge=1.0,paper=.072,shift=.44,brush=(.8,5.,.9),levels=None):
    """先限制大的受光面，再让灯光的色相与手工底料进入色指定。仅 Eevee。"""
    assert len(colors)==4
    m=bpy.data.materials.new('Cel / '+name);m.use_nodes=True
    m.diffuse_color=transform(colors[2]);m.roughness=.64
    n=m.node_tree.nodes;l=m.node_tree.links.new;n.clear()
    out=n.new('ShaderNodeOutputMaterial');out.location=(1090,116)
    em=n.new('ShaderNodeEmission');em.location=(868,118);l(em.outputs[0],out.inputs['Surface'])
    diff=n.new('ShaderNodeBsdfDiffuse');diff.location=(-1050,280)
    diff.inputs['Color'].default_value=(.82,.82,.82,1)
    diff.inputs['Roughness'].default_value=.44
    s=n.new('ShaderNodeShaderToRGB');s.location=(-858,278);l(diff.outputs[0],s.inputs[0])
    y=n.new('ShaderNodeRGBToBW');y.location=(-648,340);l(s.outputs['Color'],y.inputs[0])
    ramp=n.new('ShaderNodeValToRGB');ramp.location=(-424,398);r=ramp.color_ramp;r.interpolation='LINEAR'
    l(y.outputs[0],ramp.inputs[0])
    # 稍微柔化电位断点；不是后期描边。视角移动时各形体阴影仍由三维灯产生。
    lv=levels or (.026,.092,.208)
    first,last=r.elements
    first.position=0.;first.color=transform(colors[0]);last.position=1.;last.color=transform(colors[-1])
    for i,t in enumerate(lv):
        vv=max(0.,min(.925,t*edge))
        for a,k in ((vv-.0035,i),(vv+.0068+i*.002,i+1)):
            e=r.elements.new(max(.0002,a));e.color=transform(colors[k])
    col=ramp.outputs[0]
    if shift>0:
        sep=n.new('ShaderNodeSeparateXYZ');sep.location=(-680,115);l(s.outputs['Color'],sep.inputs[0])
        mx=n.new('ShaderNodeMath');mx.operation='MAXIMUM';mx.location=(-525,137)
        l(sep.outputs['X'],mx.inputs[0]);l(sep.outputs['Y'],mx.inputs[1])
        m2=n.new('ShaderNodeMath');m2.operation='MAXIMUM';m2.location=(-369,128)
        l(mx.outputs[0],m2.inputs[0]);l(sep.outputs['Z'],m2.inputs[1])
        m3=n.new('ShaderNodeMath');m3.operation='MAXIMUM';m3.inputs[1].default_value=.014;m3.location=(-211,103);l(m2.outputs[0],m3.inputs[0])
        v=n.new('ShaderNodeVectorMath');v.operation='DIVIDE';v.location=(-31,108)
        l(s.outputs['Color'],v.inputs[0]);l(m3.outputs[0],v.inputs[1])
        k=n.new('ShaderNodeMapRange');k.location=(-218,-45);k.inputs[1].default_value=.03;k.inputs[2].default_value=.27;k.inputs[4].default_value=shift
        l(y.outputs[0],k.inputs[0])
        mu=n.new('ShaderNodeMixRGB');mu.blend_type='MULTIPLY';mu.location=(206,272)
        l(k.outputs[0],mu.inputs[0]);l(col,mu.inputs[1]);l(v.outputs[0],mu.inputs[2]);col=mu.outputs[0]
    if paper:
        tc=n.new('ShaderNodeTexCoord');tc.location=(-860,-194)
        vm=n.new('ShaderNodeVectorMath');vm.operation='MULTIPLY';vm.inputs[1].default_value=brush;vm.location=(-676,-208);l(tc.outputs['Object'],vm.inputs[0])
        ns=n.new('ShaderNodeTexNoise');ns.location=(-495,-217);ns.inputs['Scale'].default_value=16.;ns.inputs['Detail'].default_value=2.4
        ns.inputs['Roughness'].default_value=.66;l(vm.outputs[0],ns.inputs[0])
        mp=n.new('ShaderNodeMapRange');mp.location=(-258,-236)
        mp.inputs[1].default_value=.2;mp.inputs[2].default_value=.8;mp.inputs[3].default_value=1-paper;mp.inputs[4].default_value=1+paper*.7
        l(ns.outputs[0],mp.inputs[0])
        mm=n.new('ShaderNodeMixRGB');mm.location=(456,118);mm.blend_type='MULTIPLY';mm.inputs[0].default_value=1.
        l(col,mm.inputs[1]);l(mp.outputs[0],mm.inputs[2]);col=mm.outputs[0]
    l(col,em.inputs['Color']);em.inputs['Strength'].default_value=1.
    return m

def glow(name,color,power=1):
    m=bpy.data.materials.new('Practical / '+name);m.use_nodes=True;m.diffuse_color=transform(color)
    n=m.node_tree.nodes;l=m.node_tree.links.new;n.clear()
    e=n.new('ShaderNodeEmission');e.inputs[0].default_value=transform(color);e.inputs[1].default_value=power;e.location=(0,0)
    o=n.new('ShaderNodeOutputMaterial');o.location=(247,0);l(e.outputs[0],o.inputs[0])
    return m

PAL={
 'ink':('030a18','0a1729','1c2c44','40556a'),
 'hardblack':('020713','07121e','162437','34495a'),
 'black':('030a15','0e1828','24354e','475d75'),
 'navy':('071124','112340','2c4062','586e92'),
 'slate':('080f22','192840','3b4a61','77818e'),
 'violet':('0e1125','241d3d','473d60','7b6a8c'),
 'wire':('031020','14233a','2c4462','58788f'),
 'wire2':('08101e','171c35','333652','686380'),
 'wire3':('192130','364254','5d6b74','a4a498'),
 'rubber':('020612','0c1725','253449','516277'),
 'steel':('101c31','304967','5d7993','c1ced4'),
 'steel_dark':('07101e','182a40','3f576f','788c9f'),
 'steel_hi':('223144','516b85','a2b5c4','e2e5dc'),
 'bezel':('0a111a','222b39','495775','828a8b'),
 'cream':('242c3d','536075','8e999a','e2dac0'),
 'cream_side':('1a283c','46546a','78848e','bcb99e'),
 'cream_rim':('354a63','6985a0','a4c0c8','eee8d7'),
 'ivory':('29384d','636a77','a5a696','e8debf'),
 'rust':('1d1827','3d2638','764745','b1785b'),
 'oxide':('191831','40304b','785352','bf875a'),
 'brass':('23233a','56463f','997344','cdac71'),
 'teal':('071c2e','132d48','306280','75a3ac'),
 'green':('0b1d29','203c4c','3a6b65','81a289'),
 'floor':('080f20','18263c','404650','75675d'),
 'floor_warm':('0c1222','252e43','4a454f','918071'),
 'floor_cool':('091323','172a41','3d4b61','7f7b73'),
 'floor_line':('040d1c','0c1825','263244','534e49'),
 'wall':('101527','26304a','46536b','9a9886'),
 'wall_alt':('101429','292e4a','56617b','9b9691'),
 'ceiling':('090f24','202742','3f4d70','868e9b'),
 'closet':('101b2f','2e3950','586071','a6a190'),
 'closet_dark':('070f1d','171d33','3c4254','777b81'),
 'cloth':('0c1125','231f39','463854','84778e'),
 'cloth_dark':('080f21','1b1c31','382c44','6a657d'),
 'pillow':('1b273e','414864','76809f','b5b6ba'),
 'plush':('17152a','422b41','76504e','ac7e5e'),
 'plush_dark':('090f20','272842','56566b','8c8191'),
 'plush_lite':('252638','59556b','a19091','d7bea3'),
 'opaque_glass':('020819','0b1531','1f3455','537492')
}
GLOWS={
 'cyan':('aae3ff',2.10),'cyan_dim':('389dca',.83),'cyan_trace':('a8dcff',.82),
 'blue':('265b99',.53),'screenblack':('060f2b',.80),'mint':('b0e5bd',.91),
 'amber_led':('ffc67b',1.22),'red_led':('e87979',.98),'green_led':('9ce9bf',.85),
 'green_dim':('518f79',.61),'dustlight':('82a6ca',.35),'bloom_ink':('789fb7',.34),
 'sky':('112342',.83)
}
ALIASES={'ceramic':'cream','ceramic_rim':'cream_rim','pale':'cream','charcoal':'slate','phosphor':'cyan','inkline':'hardblack','nickel':'steel_hi','paper':'ivory'}

class Palette(dict):
    def __call__(self,name):return self[name]
    def __getitem__(self,k):
        k=ALIASES.get(k,k)
        return super().__getitem__(k)
def shades():
    p=Palette()
    for t,colors in PAL.items():
        p[t]=painted(t,colors,paper=.1 if t in {'floor','floor_warm','floor_cool','wall','wall_alt','cloth','plush'} else .058,
                     shift=.51 if t in {'cream','cream_side','cream_rim','wall','floor','closet','ivory'} else .38)
    for t,(color,v) in GLOWS.items():p[t]=glow(t,color,v)
    return p
def activate(s):
    assert bpy.context.window
    bpy.context.window.scene=s
    assert bpy.context.scene==s
class Studio:
    def __init__(self,s,key='final'):
        self.s=self.scene=s;activate(s)
        seed=int.from_bytes(hashlib.sha256(key.encode()).digest()[:4],'big')
        self.h,self.g=HELP._helpers(seed);self.g['S']=s
        self.m=shades()
        self.g['steel']=self.m['steel']
        self.g['void']=self.m['hardblack']
        self.notes=[];self.key=key
        self.use('00  |  Set')
    def use(self,name):
        current=bpy.data.collections.get(name)
        if current is not None and self.s.collection.children.get(current.name) is None:
            name=self.s.name[:2]+' · '+name
        self.h.section(name)
        return self.g['C']
    @contextmanager
    def parent(self,o):
        old=self.g['parent'];self.g['parent']=o
        try:yield o
        finally:self.g['parent']=old
    def note(self,source,work,inference=None):
        x={'evidence':source,'art direction':work}
        if inference:x['interpretation']=inference
        self.notes.append(x);print('ART',work,flush=True)
    def update(self):bpy.context.view_layer.update()
    def mat(self,k):return self.m[k]
    def paint(self,*a,**b):return painted(*a,**b)
    def emit(self,*a,**b):return glow(*a,**b)
    def obj(self,k):return self.s.objects[k]
def init_scene(s):
    s.render.engine='BLENDER_EEVEE'
    s.unit_settings.system='METRIC';s.unit_settings.length_unit='METERS';s.unit_settings.scale_length=1.
    s.render.resolution_x=1920;s.render.resolution_y=1440;s.render.resolution_percentage=100
    s.render.image_settings.file_format='PNG';s.render.image_settings.color_depth='16'
    s.render.film_transparent=False
    s.view_settings.view_transform='Standard'
    s.view_settings.look='None'
    s.view_settings.exposure=0
    if hasattr(s,'eevee'):
        if hasattr(s.eevee,'taa_render_samples'):s.eevee.taa_render_samples=64
        if hasattr(s.eevee,'taa_samples'):s.eevee.taa_samples=24
        if hasattr(s.eevee,'use_gtao'):s.eevee.use_gtao=True
    s.render.filepath='//views-animation/'
