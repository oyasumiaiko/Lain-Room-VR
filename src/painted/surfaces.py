"""Directional gouache scumble over the original complete mesh/shader package.

All coordinates belong to the material/surface, not to the view. Nothing is
reprojected from a frame or replaced with an unlit/cel material. Base maps,
roughness, bump, fine dirt, atlas text, screens and glass are retained.
"""
from collections import Counter
import bpy

# Family choices describe the pigment bias of individual materials rather than
# grading the entire room. Ramp RGB here consists of linear multiplicative
# exposure/pigment ratios and may exceed 1.
RECIPES = {
 'ivory': ((3.7, 3.7, 15.5), 0.80,
           ((.53,.63,.79),(.80,.84,.89),(1.19,1.13,.98),(1.37,1.34,1.21)),.20),
 'machine':((4.3,4.3,18),.81,
           ((.60,.68,.85),(.84,.85,.95),(1.15,1.12,1.17),(1.35,1.30,1.20)),.20),
 'resin': ((5.4,5.4,15.7),.65,
           ((.57,.56,.80),(.78,.82,.98),(1.12,1.19,1.21),(1.30,1.32,1.33)),.08),
 'wood': ((17.5,2.55,10),.77,
           ((.58,.66,.76),(.81,.82,.88),(1.17,1.09,1.01),(1.44,1.31,1.22)),.10),
 'wall': ((2.6,2.4,6.3),.85,
           ((.60,.66,.82),(.82,.86,.98),(1.15,1.13,1.09),(1.32,1.28,1.22)),.09),
 'cloth': ((6.8,3.65,15.2),.68,
           ((.60,.59,.75),(.81,.90,.94),(1.11,1.16,1.18),(1.28,1.22,1.34)),.08),
 'rust': ((6.2,5.2,18),.66,
           ((.58,.57,.78),(.91,.75,.75),(1.22,1.06,.89),(1.36,1.27,1.04)),.14),
}
RULES = {
 'ivory': ('ABS  /','Epoxy case','White enamel trim','Painted wood'),
 'machine': ('Epoxy  /  petrol','Gunmetal','Enamel  /','Satin aluminum','Nickel','Flex  /  foil','CRT  /  aperture'),
 'resin': ('Bakelite','Cable  /','Rubber  /','Flex  /  black','Vinyl  /','PCB  /'),
 'wood': ('Floor  /','Desk  /','Trim  /','Maple veneer'),
 'wall': ('Walls  /','Ceiling  /','Wall liner'),
 'cloth': ('Bed  /','Terry  /','Cotton  /','Chair  /','Flex  /  canvas','Linen','Wool felt'),
 'rust': ('Copper  /  heat','Brass ferrules','Vulcanized rubber','Paint  /  vermilion','Board  /  kraft'),
}
def fabric(tree, key):
    scale,strength,colors,dry=RECIPES[key]
    n=tree.nodes;l=tree.links
    frame=n.new('NodeFrame');frame.label='Painted background | '+key+' • ground, scumble and dry strokes'
    def node(cls,x,y,name=''):
        a=n.new(cls);a.parent=frame;a.location=(x,y)
        if name:a.label=name
        return a
    tex=next((q for q in n if q.bl_idname=='ShaderNodeTexCoord'),None)
    if tex is None:tex=node('ShaderNodeTexCoord',-1510,445)
    def vector(op,x,y,vec,other):
        a=node('ShaderNodeVectorMath',x,y);a.operation=op
        l.new(vec,a.inputs[0])
        if hasattr(other,'node'):l.new(other,a.inputs[1])
        else:a.inputs[1].default_value=other
        return a.outputs[0]
    def noise(x,y,vec,scale,detail,label):
        z=node('ShaderNodeTexNoise',x,y,label)
        z.inputs['Scale'].default_value=scale;z.inputs['Detail'].default_value=detail
        z.inputs['Roughness'].default_value=.57
        l.new(vec,z.inputs['Vector'])
        return z
    def fac(op,x,y,a,b):
        q=node('ShaderNodeMath',x,y);q.operation=op
        l.new(a,q.inputs[0])
        if hasattr(b,'node'):l.new(b,q.inputs[1])
        else:q.inputs[1].default_value=b
        return q.outputs[0]
    def ramp(x,y,a,arr,label,interp='EASE'):
        q=node('ShaderNodeValToRGB',x,y,label);q.color_ramp.interpolation=interp
        for j,(pos,col) in enumerate(arr):
            e=q.color_ramp.elements[j] if j<2 else q.color_ramp.elements.new(pos)
            e.position=pos;e.color=col[:3]+(1.,)
        l.new(a,q.inputs[0]);return q.outputs['Color']
    xyz=tex.outputs['Object']
    warp=noise(-1500,135,xyz,7.7,1.2,'Load of coarse brush').outputs['Color']
    bend=vector('MULTIPLY',-1290,130,warp,(.090,.075,.070))
    bend=vector('ADD',-1070,180,xyz,bend)
    coarse=vector('MULTIPLY',-860,440,bend,scale)
    field=noise(-650,440,coarse,1,1.5,'Overlapping scumble patches · 2–30 cm').outputs['Fac']
    ratio=ramp(-410,450,field,list(zip((.27,.43,.57,.75),colors)),
               'Cool wash in wells / warmer shallow ridges')
    if key=='wood':
        fine=(62.,7.6,23.)
    else:
        fine=(9.8,11.,36.) if key!='wall' else (6.7,7.1,23.)
    fringe=vector('MULTIPLY',-865,-85,bend,fine)
    stripe=noise(-630,-78,fringe,1.5,1.25,'Interrupted fine drag / not film grain').outputs['Fac']
    ridge=fac('MULTIPLY',-416,-92,field,stripe)
    mark=ramp(-208,-70,ridge,[(.210,(.009,.009,.009)),(.38,(.13,.13,.13)),(.55,(1.,1.,1.))],
             'Sparse broken glints only at load peaks')
    return frame,ratio,mark,strength,dry
def apply(scene):
    materials={slot.material for o in scene.objects if o.type=='MESH' for slot in o.material_slots if slot.material}
    counts=Counter()
    for m in sorted(materials,key=lambda q:q.name):
        if not m.use_nodes:continue
        key=next((name for name,starts in RULES.items() if m.name.startswith(starts)),None)
        if not key:continue
        nt=m.node_tree
        src=next((q for q in nt.nodes if q.bl_idname=='ShaderNodeBsdfPrincipled'),None)
        if src is None or 'Paint layer family' in m:continue
        base=src.inputs['Base Color']; rgba=base.default_value[:]
        socket=base.links[0].from_socket if base.is_linked else None
        original=base.links[0] if base.is_linked else None
        if src.inputs['Transmission Weight'].default_value>.04 or src.inputs['Emission Strength'].default_value>.06:continue
        frame,ratio,mark,strength,dry=fabric(nt,key)
        frame.location=(445,1150);n=nt.nodes;l=nt.links
        mix=n.new('ShaderNodeMixRGB');mix.parent=frame;mix.location=(50,420)
        mix.label='Scumble over original albedo';mix.blend_type='MULTIPLY';mix.inputs[0].default_value=strength
        if socket:l.new(socket,mix.inputs[1])
        else:mix.inputs[1].default_value=rgba
        l.new(ratio,mix.inputs[2])
        glint=n.new('ShaderNodeMixRGB');glint.parent=frame;glint.location=(270,400)
        glint.label='Broken highlights · preserve pigment';glint.blend_type='ADD'
        # Scale the local color itself rather than introduce pale speckles in deep blacks.
        msk=n.new('ShaderNodeMath');msk.parent=frame;msk.location=(30,20)
        msk.operation='MULTIPLY';l.new(mark,msk.inputs[0]);msk.inputs[1].default_value=dry
        l.new(msk.outputs[0],glint.inputs[0]);l.new(mix.outputs[0],glint.inputs[1]);l.new(mix.outputs[0],glint.inputs[2])
        if original:l.remove(original)
        l.new(glint.outputs[0],base)
        src.location=(1120,120)
        for z in n:
            if z.bl_idname=='ShaderNodeOutputMaterial':z.location=(1500,125)
        m['Paint layer family']=key
        counts[key]+=1
    assert counts['ivory']>=4 and counts['wood']>=7 and counts['machine']>=4,counts
    return {'scumble_material_families':dict(counts),'count':sum(counts.values()),'retained':'Original texture nodes, map links, atlas lettering, display emission, reflection, roughness and normals; base color is passed through an additional adjustable pigment layer.'}
