"""Layer 09 practical spill: hand-directed local light pickup on the original intact meshes."""
from mathutils import Vector
import bpy

def node(n,t,title,x,y):
    a=n.new(t);a.label=title;a.location=(x,y);return a

def put(l,src,dst):
    if hasattr(src,'is_output'):l(src,dst)
    else:dst.default_value=src

def vec(n,l,op,a,b,label,x,y):
    m=node(n,'ShaderNodeVectorMath',label,x,y);m.operation=op
    put(l,a,m.inputs[0]);put(l,b,m.inputs[1]);return m.outputs['Value'] if op=='DOT_PRODUCT' else m.outputs['Vector']

def mathnode(n,l,op,a,b,label,x,y):
    v=node(n,'ShaderNodeMath',label,x,y);v.operation=op
    put(l,a,v.inputs[0]);put(l,b,v.inputs[1]);return v.outputs[0]

def tone(n,l,driver,low,high,lo,hi,label,x,y):
    a=node(n,'ShaderNodeMapRange',label,x,y);a.clamp=True;a.interpolation_type='SMOOTHERSTEP'
    for j,p in enumerate((driver,low,high,lo,hi)):put(l,p,a.inputs[j])
    return a.outputs[0]

def group(label,center,extents,normal,palette,power):
    g=bpy.data.node_groups.new('L09 painted light | '+label,'ShaderNodeTree')
    g.interface.new_socket(name='Light glaze',in_out='OUTPUT',socket_type='NodeSocketShader')
    n=g.nodes;l=g.links.new
    geo=node(n,'ShaderNodeNewGeometry','World anchored; unaffected by camera',-900,80)
    p=vec(n,l,'SUBTRACT',geo.outputs['Position'],center,'relative to active device',-685,180)
    p=vec(n,l,'MULTIPLY',p,tuple(1/a for a in extents),'planar brushed region',-495,180)
    dist=vec(n,l,'DOT_PRODUCT',p,p,'elliptical footprint',-284,185)
    uv=vec(n,l,'MULTIPLY',geo.outputs['Position'],(4.9,9.4,40.0),'mostly horizontal brush drag',-700,-109)
    tex=node(n,'ShaderNodeTexNoise','Broad irregular opacity in the pigment',-492,-113)
    l(uv,tex.inputs['Vector']);tex.inputs['Scale'].default_value=1.0;tex.inputs['Detail'].default_value=2.0
    offset=mathnode(n,l,'MULTIPLY',tex.outputs['Fac'],.27,'uncertain edge',-278,-111)
    dist=mathnode(n,l,'ADD',dist,offset,'soft nonuniform fallout',-68,191)
    core=tone(n,l,dist,.17,1.25,1,0,'long and soft paint falloff',141,213)
    facing=vec(n,l,'DOT_PRODUCT',geo.outputs['Normal'],Vector(normal).normalized(),'lit face orientation',-287,-380)
    facing=tone(n,l,facing,.04,.95,0,1,'hide glaze from the back of parts',-66,-266)
    opacity=mathnode(n,l,'MULTIPLY',core,facing,'front/side adhesion',355,201)
    grain=tone(n,l,tex.outputs['Fac'],.23,.78,.46,1,'staggered stop-and-start pigment',120,-165)
    opacity=mathnode(n,l,'MULTIPLY',opacity,grain,'never a solid neon outline',559,193)
    strength=mathnode(n,l,'MULTIPLY',opacity,power,'subordinate to actual CRT',765,193)
    pigment=node(n,'ShaderNodeMixRGB','blue-green pickup to cool reflected ink',553,-105)
    put(l,tex.outputs['Fac'],pigment.inputs[0]);pigment.inputs[1].default_value=palette[0];pigment.inputs[2].default_value=palette[1]
    e=node(n,'ShaderNodeEmission','Localized original light glaze',979,187)
    l(pigment.outputs[0],e.inputs['Color']);l(strength,e.inputs['Strength'])
    o=node(n,'NodeGroupOutput','Additive glaze only',1207,191);l(e.outputs[0],o.inputs[0])
    return g

def attach(o,g):
    applied=0
    for i,s in enumerate(o.material_slots):
        m=s.material
        if not m or not m.use_nodes:continue
        n=m.node_tree.nodes
        out=next((v for v in n if v.type=='OUTPUT_MATERIAL' and v.is_active_output),None)
        if not out or not out.inputs['Surface'].is_linked:continue
        m=m.copy();m.name=m.name.split(' — ')[0]+' — '+g.name.split('| ')[-1]+' / '+o.name
        s.link='OBJECT';s.material=m
        n=m.node_tree.nodes;l=m.node_tree.links.new
        out=next(v for v in n if v.type=='OUTPUT_MATERIAL' and v.is_active_output)
        old=out.inputs['Surface'].links[0].from_socket
        p=node(n,'ShaderNodeGroup','Selective painted bounce · 1998 reference',out.location.x-473,out.location.y-250);p.node_tree=g
        ad=node(n,'ShaderNodeAddShader','Preserve original internal surface shader',out.location.x-225,out.location.y)
        l(old,ad.inputs[0]);l(p.outputs[0],ad.inputs[1]);l(ad.outputs[0],out.inputs['Surface'])
        applied+=1
    return applied

def apply(scene):
    """Use after broad material work. No mesh/data modifications or floating graphic plates."""
    cyan=((.10,.34,.52,1),(.31,.74,.89,1))
    indigo=((.06,.095,.29,1),(.32,.38,.67,1))
    jade=((.046,.16,.12,1),(.26,.49,.35,1))
    fog=((.086,.21,.39,1),(.22,.43,.75,1))
    cyanlow=((.037,.19,.30,1),(.16,.46,.53,1))
    cm={k:next(c for c in scene.collection.children if c.name.startswith(k+'  •')) for k in ('10','11','12','13','14','21','21R','22','23')}
    inventory={}
    zones=[
      ('01 | cooler cut, against quarter-blue',(-.676,.672,.665),(.24,.30,.36),(.74,-.64,.28),cyan,.17,
        [o for o in cm['13'].all_objects if o.name.startswith(('Semicircular intake hood','Pale presswork','Enclosure  /  face','Forged cowl','Stiffener','Intake','Compressor  /  adjustable baffle'))]),
      ('02 | Copland screen return',(.322,1.672,.918),(.40,.26,.31),(.16,-.99,.43),cyan,.155,
        [o for o in scene.objects if o.name in ('Bezel  /  cast frame','Tube  /  shroud','Junction / end cap','Junction / aluminum belly')]+
        [o for o in cm['10'].all_objects if o.type=='MESH' and o.parent and o.parent.name=='Writing desk  /  stained oak' and any(x in o.name.lower() for x in ('top','edge','apron','rail'))]),
      ('03 | side display in green-blue', (1.305,1.656,.793),(.26,.30,.18),(-.61,-.75,.55),jade,.21,
        [o for o in cm['11'].all_objects if o.name in ('Bezel  /  cast frame.003','Tube  /  shroud.003') or any(x in o.name.lower() for x in ('front panel','fascia','face plate','frame','rear casing','shield'))]),
      ('04 | hints caught by the far bank',(.40,1.91,1.475),(.68,.48,.38),(-.20,-1,.28),fog,.082,
        [o for o in cm['10'].all_objects if o.type=='MESH' and any(x in o.name.lower() for x in ('drive face','folded  /  front edge','extrusion  /  lip','front molding','face plate','shield'))]),
      ('05 | cool edge lost on the floor',(-.536,-.401,.090),(.54,1.29,.20),(.55,-.05,1),indigo,.145,
        [o for o in cm['23'].all_objects if o.type=='MESH']),
      ('06 | dim shaft along the return',(-1.30,1.35,2.182),(.60,.69,.35),(.83,-.64,-.40),cyanlow,.18,
        [o for o in cm['21R'].all_objects if o.type=='MESH' and o.name.startswith(('Exhaust','Air  /  compressor','Return  /  main condenser'))]),
    ]
    meshes_before={o.name:o.data for o in scene.objects if o.type=='MESH'}
    for label,c,e,n,p,k,objs in zones:
        # Existing marks stay the same; prevent traces from being assigned to distant parts of a rack.
        center=Vector(c);half=Vector(e)*1.26
        keep=[]
        for o in objs:
            if o.type!='MESH' or not o.material_slots:continue
            if any(x in o.name.lower() for x in ('bolt','screw','led','glass','socket','wire label')):continue
            b=[o.matrix_world@Vector(v) for v in o.bound_box]
            if all(min(v[i] for v in b)<=center[i]+half[i] and max(v[i] for v in b)>=center[i]-half[i] for i in range(3)):
                keep.append(o)
        if not keep:continue
        g=group(label,c,e,n,p,k)
        applied=[o.name for o in keep if attach(o,g)]
        if applied:inventory[label]=applied
    assert {o.name:o.data for o in scene.objects if o.type=='MESH'}==meshes_before
    return {'principle':'Selectable additive brushed-emission glaze, world-bounded and surface-facing; source mesh data, textures and physical legends remain in place.','affected':inventory}
