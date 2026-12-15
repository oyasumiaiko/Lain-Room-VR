"""Blue-hour paint for inherited exterior geometry. No scene plates, filters or image imports."""
import bpy
from collections import Counter

def rgb(s):
    return tuple((a/12.92 if a<=.04045 else ((a+.055)/1.055)**2.4) for a in (int(s[i:i+2],16)/255 for i in (0,2,4)))+(1,)

# Formal perspective cues: the pole is a hard silhouette; behind it the housetops cool and lose contrast.
SWATCH={
 'wire':('090f21','131e31','283544'),
 'pole':('131a2c','273344','414859'),
 'porcelain':('273047','465569','737b89'),
 'base0':('202a46','344561','4a5670'),
 'base1':('324360','4b5b75','606b83'),
 'base2':('455774','5c6a84','69798f'),
 'fascia0':('131c31','2c3b53','4e5b70'),
 'fascia1':('2f415d','465874','5b6981'),
 'fascia2':('415372','576584','697789'),
 'balcony':('1d263a','394858','57667a'),
 'roof':('283550','475971','65718d'),
 'dark glass':('141b30','2e3a56','485570'),
 'cool panes':('2e4661','4b697c','7893a3'),
 'ochre lamp':('796353','ae9371','cdad86'),
 'dull lamp':('514645','786959','a38a6b'),
 'inner cloth':('3a4c64','536b80','758797'),
}
def make_surface(orig,kind):
    m=orig.copy()
    m.name='Painted L09 exterior • '+kind+' / '+orig.name
    m.use_nodes=True
    t=m.node_tree;n=t.nodes;l=t.links
    out=next(k for k in n if k.type=='OUTPUT_MATERIAL' and k.is_active_output)
    old=out.inputs['Surface'].links[0].from_socket if out.inputs['Surface'].is_linked else None
    for src in list(out.inputs['Surface'].links):l.remove(src)
    out.location=(690,80)
    g=n.new('ShaderNodeNewGeometry');g.location=(-880,-210)
    v=n.new('ShaderNodeVectorMath');v.operation='MULTIPLY'
    v.label='Horizontal strokes on weathered faces'
    v.inputs[1].default_value=(.24,.64,2.55)
    l.new(g.outputs['Position'],v.inputs[0])
    nz=n.new('ShaderNodeTexNoise');nz.location=(-460,-220)
    nz.inputs['Scale'].default_value=.64 if kind in ('base0','base1','base2','roof') else 1.2
    nz.inputs['Detail'].default_value=1.8
    nz.inputs['Roughness'].default_value=.62
    nz.inputs['Distortion'].default_value=.22
    l.new(v.outputs[0],nz.inputs['Vector'])
    normal=n.new('ShaderNodeVectorMath');normal.operation='DOT_PRODUCT';normal.location=(-482,20)
    normal.inputs[1].default_value=(-.48,-.25,.54)
    l.new(g.outputs['Normal'],normal.inputs[0])
    brightness=n.new('ShaderNodeMath');brightness.operation='MULTIPLY_ADD';brightness.location=(-255,5)
    l.new(normal.outputs['Value'],brightness.inputs[0]);brightness.inputs[1].default_value=.31
    l.new(nz.outputs['Fac'],brightness.inputs[2])
    ramp=n.new('ShaderNodeValToRGB');ramp.location=(-50,-70);ramp.label='Pigment body, bodywash, paper reserve'
    l.new(brightness.outputs[0],ramp.inputs[0])
    color=ramp.color_ramp;color.interpolation='EASE'
    lo,mid,hi=SWATCH[kind]
    color.elements[0].position=.27;color.elements[0].color=rgb(lo)
    color.elements[1].position=.79;color.elements[1].color=rgb(hi)
    color.elements.new(.52).color=rgb(mid)
    paint=n.new('ShaderNodeEmission');paint.location=(220,-120);l.new(ramp.outputs['Color'],paint.inputs[0])
    paint.inputs['Strength'].default_value=.78 if kind in ('ochre lamp','dull lamp') else .65
    # Old wet polymer and physically reflective finish still feed shaded faces; paint also has a bounded value shape.
    mix=n.new('ShaderNodeMixShader');mix.label='Original reflective relief / painted planes'
    mix.location=(454,80)
    mix.inputs[0].default_value=.47 if kind in ('wire','pole','porcelain') else (.62 if kind in ('ochre lamp','dull lamp') else .69)
    if old:l.new(old,mix.inputs[1]);l.new(paint.outputs[0],mix.inputs[2]);l.new(mix.outputs[0],out.inputs['Surface'])
    else:l.new(paint.outputs[0],out.inputs['Surface'])
    # Cel wash doesn't create a giant area light over the whole exterior.
    if hasattr(m.cycles,'emission_sampling'):m.cycles.emission_sampling='NONE'
    return m

def add_sky(scene):
    t=scene.world.node_tree
    n=t.nodes;l=t.links
    out=next(k for k in n if k.type=='OUTPUT_WORLD' and k.is_active_output)
    old=out.inputs[0].links[0].from_socket if out.inputs[0].is_linked else None
    if old is None:return False
    x,y=out.location
    tex=n.new('ShaderNodeTexCoord');tex.location=(x-1260,y-330)
    sep=n.new('ShaderNodeSeparateXYZ');sep.location=(x-1020,y-250);l.new(tex.outputs['Normal'],sep.inputs[0])
    texv=n.new('ShaderNodeVectorMath');texv.operation='MULTIPLY';texv.location=(x-1060,y-495)
    texv.inputs[1].default_value=(.45,1.35,5.0);l.new(tex.outputs['Normal'],texv.inputs[0])
    cloud=n.new('ShaderNodeTexNoise');cloud.location=(x-850,y-495)
    cloud.inputs['Scale'].default_value=2.8;cloud.inputs['Detail'].default_value=2.1;cloud.inputs['Roughness'].default_value=.54
    l.new(texv.outputs[0],cloud.inputs['Vector'])
    sv=n.new('ShaderNodeMath');sv.operation='MULTIPLY_ADD';sv.location=(x-850,y-250)
    # World normal faces the opposite of the incoming camera ray. On this orientation high sky reads as darker indigo.
    sv.inputs[1].default_value=1.85;sv.inputs[2].default_value=.28;l.new(sep.outputs['Z'],sv.inputs[0])
    nv=n.new('ShaderNodeMath');nv.operation='MULTIPLY_ADD';nv.location=(x-640,y-300);nv.inputs[1].default_value=.31
    l.new(cloud.outputs['Fac'],nv.inputs[0]);l.new(sv.outputs[0],nv.inputs[2])
    ramp=n.new('ShaderNodeValToRGB');ramp.location=(x-463,y-270);l.new(nv.outputs[0],ramp.inputs[0])
    c=ramp.color_ramp;c.interpolation='EASE';c.elements[0].position=.0;c.elements[0].color=rgb('1b243b')
    c.elements[1].position=.89;c.elements[1].color=rgb('63708b')
    c.elements.new(.28).color=rgb('343e5f');c.elements.new(.49).color=rgb('4b5477');c.elements.new(.66).color=rgb('555e77')
    bg=n.new('ShaderNodeBackground');bg.location=(x-186,y-240);bg.inputs[1].default_value=.82
    l.new(ramp.outputs[0],bg.inputs[0])
    rays=n.new('ShaderNodeLightPath');rays.location=(x-388,y+240)
    mx=n.new('ShaderNodeMath');mx.operation='MAXIMUM';mx.location=(x-170,y+150)
    l.new(rays.outputs['Is Camera Ray'],mx.inputs[0]);l.new(rays.outputs['Is Transmission Ray'],mx.inputs[1])
    mix=n.new('ShaderNodeMixShader');mix.location=(x+35,y);mix.label='Paint sky seen through glass; real environment for bounced lighting'
    l.new(mx.outputs[0],mix.inputs[0])
    for z in list(out.inputs[0].links):l.remove(z)
    l.new(old,mix.inputs[1]);l.new(bg.outputs[0],mix.inputs[2]);l.new(mix.outputs[0],out.inputs[0]);out.location=(x+266,y)
    return True

def category(o,m):
    name=o.name.lower();x,y,z=o.matrix_world.translation
    d=0 if x<14 else 1 if x<24 else 2
    if name.startswith(('street wire','optical span','primary loop','yagi','aerial pole')):return 'wire'
    if name.startswith(('porcelain','pole band')):return 'porcelain'
    if name.startswith(('utility pole','pole canister','line bracket','crossarm','bracket','clamp')):return 'pole'
    if name.startswith(('distant house','storey break','brick coping')):return 'base'+str(d)
    if name.startswith(('fascia','balcony','rooftop duct','rail cap','balustrade','divider','jamb','head / sill','transom','downpipe','drain clamp')):return 'fascia'+str(d)
    if name.startswith(('outdoor unit','foot','cooling fan','fan guard','condenser line','water tank','tank seam','vent','rain cap')):return 'roof' if d<2 else 'fascia2'
    if name.startswith(('window over the street','drapery','curtain pleat','blind slat','lamp pool')):
        mn=m.name
        if name.startswith('lamp pool'):return 'dull lamp'
        if ('lamp 0' in mn or 'Curtain  / 0' in mn):return 'ochre lamp'
        if ('lamp 2' in mn or 'Curtain  / 2' in mn):return 'dull lamp'
        if 'lamp 1' in mn:return 'cool panes'
        if 'Curtain  / 1' in mn:return 'inner cloth'
        return 'dark glass'
    return None

def apply(scene):
    if scene.get('L09_EXTERIOR_PAINT'):return {'already_applied':True}
    assets=[c for c in scene.collection.children if c.name.startswith(('03  •','04  •'))]
    assert len(assets)==2,[(c.name,len(c.objects)) for c in scene.collection.children]
    cache={};classes=Counter();changed=set()
    for coll in assets:
        for o in coll.all_objects:
            if o.type!='MESH':continue
            for slot in o.material_slots:
                mat=slot.material
                if mat is None:continue
                kind=category(o,mat)
                if not kind:continue # including all existing wet glazing and rain droplets
                key=(mat.name,kind)
                if key not in cache:cache[key]=make_surface(mat,kind)
                slot.link='OBJECT';slot.material=cache[key]
                classes[kind]+=1;changed.add(o.name)
    assert len(changed)>200,len(changed)
    sky=add_sky(scene)
    scene['L09_EXTERIOR_PAINT']='Source-inspired night sky, street depth and restrained ochre windows; no geometry changed.'
    report={'exterior_objects_preserved_and_painted':len(changed),'material_variants':len(cache),'by_painted_value_group':dict(classes),'view_sky':sky,'prior_geometry_changed':0}
    print('WINDOW PAINT',report,flush=True)
    return report
