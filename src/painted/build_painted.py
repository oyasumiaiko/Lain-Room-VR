"""Painted Layer 09: original project opened read-only, shape inventory frozen."""
from pathlib import Path
import hashlib,sys,json,math,importlib
import bpy
from mathutils import Vector
ROOT=Path(__file__).resolve().parents[2]
CHECK=ROOT/'checks/painted'
SOURCE=ROOT/'Layer 09 - Lain - Refined.blend'
FILES={
 'Layer 09 - Lain.blend':'BA052735332F2C9C319BBAA74F80A9486F8106D861E241BC463936943192BD23',
 SOURCE.name:'12BC9F8FB4A1C7F59B270FA24F958E55A8AB67BB216FC74317ADD8527BF10308',
 'Lain Room - Scene Studies.blend':'A5CE0C648874D6DB551E135634E8432B80721DE56589FB8663C69AB836273B8E',
 'Lain Room - Animation Art Direction.blend':'6E58095E3F43272219AD8E792DACEBF88EF17FAD8E0F24A5CA414CD3F870F06D'}
OUT=ROOT/'Lain Room - Painted Background.blend'
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest().upper()
def orig():
    o={p:sha(ROOT/p) for p in FILES};assert o==FILES,o
    return o
def lin(x):
    x=x/255.;return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
def rgb(h):return tuple(lin(int(h[i:i+2],16)) for i in (0,2,4))
def fp_scene(s):
    return {o.name:(o.data.name,tuple(round(float(v),7) for row in o.matrix_world for v in row),len(o.data.vertices),len(o.data.polygons)) for o in s.objects if o.type=='MESH'}
def rig(s):
    root=bpy.data.collections.new('81  •  Layer 09 | painted practicals')
    s.collection.children.link(root)
    by=lambda x:next((o for o in s.objects if o.name==x and o.type=='LIGHT'),None)
    for n,f,h in [
      ('Window  /  overcast key',.38,'91b4ed'),('Window  /  sky return',.26,'7d9bd6'),
      ('Sill  /  blue bounce',.65,'8ba4e7'),('Phosphor  /  local spill',.73,'83beff'),
      ('Phosphor  /  local spill.001',.81,'a1a8ff'),('Phosphor  /  local spill.003',.97,'77cbfd'),
      ('Phosphor  /  local spill.004',.65,'7acbfa'),('Return  /  soft blue',.64,'9b9dde'),
      ('Amber  /  filament',.63,'e5aa80'),('Bedside  /  downwash',.64,'df9b85')]:
        o=by(n)
        if o:
            o.data.energy*=f;o.data.color=rgb(h)
    def add(n,p,t,power,h,sx,sy,spread):
        d=bpy.data.lights.new(n,'AREA');d.shape='RECTANGLE';d.size=sx;d.size_y=sy;d.energy=power;d.color=rgb(h)
        d.spread=math.radians(spread)
        o=bpy.data.objects.new(n,d);root.objects.link(o);o.location=p
        o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    add('Cerulean halftone / cooler lip and enamel',(-.34,-.33,1.72),(-.9,.91,.72),3.9,'a3d6f8',.45,.31,64)
    add('Dull violet scumble / seam and left ranks',(-.61,-1.83,1.93),(-1.28,-.55,.58),2.05,'aca2db',.56,.33,53)
    add('Powder blue across desk keys (not the whole room)',(.64,1.022,1.372),(.215,1.73,.934),3.0,'a7ccf7',.41,.30,73)
    add('Falling sky / desk behind and pipe shoulder',(.81,1.16,2.29),(.30,1.88,1.46),2.7,'799ed2',.33,.57,53)
    add('Chromatic charcoal / walnut and rust return',(.67,-1.51,1.65),(-.64,-.08,.15),1.4,'d7a69a',.50,.33,50)
    add('Reflected lilac at the bed seam',(1.04,-1.18,1.61),(1.58,-.40,.42),2.45,'b795c3',.54,.31,70)
    add('Distant phosphor on side-facing cabinet',(.86,1.006,1.49),(1.36,1.72,.61),2.1,'7fb4ae',.26,.50,53)
    add('Swoop / thin slate-rim from the right',(.18,-.21,2.257),(-.62,-.81,2.226),.68,'728abf',.31,.20,67)
    add('Very narrow top shapes / far enclosure',(-.56,1.20,2.23),(-1.27,1.83,1.28),1.65,'89a5db',.71,.22,75)
    s.view_settings.view_transform='AgX'
    s.view_settings.look='AgX - Medium High Contrast'
    s.view_settings.exposure=.08
    for m in bpy.data.materials:
        if not m.use_nodes or not m.name.startswith(('Floor  /','Ceiling  /')):continue
        nt=m.node_tree;p=next((q for q in nt.nodes if q.type=='BSDF_PRINCIPLED'),None)
        if p is None:continue
        if m.name.startswith('Ceiling  /'):
            ic=p.inputs['Base Color'];src=ic.links[0].from_socket if ic.is_linked else None
            if src is not None:
                mix=nt.nodes.new('ShaderNodeMixRGB');mix.label='Quiet indigo plaster wash';mix.inputs[0].default_value=.22
                mix.inputs[1].default_value=(.108,.122,.165,1);nt.links.new(src,mix.inputs[2]);nt.links.new(mix.outputs[0],ic)
            p.inputs['Specular IOR Level'].default_value=.19
        else:
            r=p.inputs['Roughness'];src=r.links[0].from_socket if r.is_linked else None
            q=nt.nodes.new('ShaderNodeMath');q.operation='MULTIPLY_ADD';q.label='Matte varnish / keep pore variation';q.inputs[1].default_value=.47;q.inputs[2].default_value=.34
            if src is not None:nt.links.new(src,q.inputs[0])
            else:q.inputs[0].default_value=r.default_value
            nt.links.new(q.outputs[0],r)
            p.inputs['Specular IOR Level'].default_value=.32
    if s.compositing_node_group:
        for nd in s.compositing_node_group.nodes:
            if nd.bl_idname=='CompositorNodeGlare':
                for k,v in {'Threshold':1.9,'Strength':.19,'Size':.57,'Smoothness':.32}.items():
                    if k in nd.inputs:nd.inputs[k].default_value=v
def run(mode):
    assert bpy.app.background and not bpy.data.filepath
    before=orig(); assert bpy.ops.wm.open_mainfile(filepath=str(SOURCE),load_ui=True,use_scripts=False)=={'FINISHED'}
    s=bpy.context.scene
    p=fp_scene(s); lens=tuple(tuple(row) for row in s.camera.matrix_world); lname=s.camera.name
    s.name='Layer 09  |  Painted background'
    results={}
    for n in ('surfaces','window','practicals','foreground'):
        if mode!='final' and not (ROOT/'src/painted'/f'{n}.py').exists():continue
        results[n]=importlib.import_module(n).apply(s)
    rig(s)
    after=fp_scene(s)
    assert all(after.get(k)==v for k,v in p.items())
    assert bpy.data.objects[lname]==s.camera and tuple(tuple(row) for row in s.camera.matrix_world)==lens
    s['Art direction']='Layer 09: painted background, shot 13. Intact base machinery and rooms with spatial spill, scumbling, selective reflected detail.'
    s['How to view']='Use View > Navigation > Walk Navigation in free perspective, Rendered (Cycles) for final spill.'
    notes=bpy.data.texts.new('Painted background | source provenance')
    notes.write('Layer 09 / aired reference 00013 (fan archival host): https://lainru.org/storage/gallery/Screenshots/layer_09_00013.jpg\nOriginal approved room A8/A9: https://lainarchive.com/books/inside-restore/pages/0223.jpg & /0224.jpg\nLicensed cel: https://digitalart.anique.jp/works/42\nNo reference imagery used as texture. Original mesh topology, world transforms and exact doorway camera preserved.\n')
    bpy.context.preferences.filepaths.save_version=0
    out=OUT if mode=='final' else CHECK/'candidate.blend'
    bpy.ops.wm.save_as_mainfile(filepath=str(out),compress=True,relative_remap=False)
    assert orig()==before
    log={'out':out.name,'sha':sha(out),'base_meshes':len(p),'base_camera':lname,'results':results}
    (CHECK/f'{mode}.json').write_text(json.dumps(log,ensure_ascii=False,indent=2,default=str),encoding='utf8')
    print('PAINTED BUILD COMPLETE',log,flush=True)
