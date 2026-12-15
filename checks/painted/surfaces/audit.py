import bpy, json, sys
from pathlib import Path
root=Path(__file__).resolve().parents[3]
assert Path(bpy.data.filepath)==root/'Layer 09 - Lain - Refined.blend'
sys.path.insert(0,str(root/'src/painted'))
from surfaces import apply
s=bpy.context.scene
before={m.name:(len(m.node_tree.nodes),tuple((i.name,i.links[0].from_node.name if i.is_linked else None) for i in m.node_tree.nodes['Principled BSDF'].inputs if i.name!='Base Color')) for m in bpy.data.materials if m.use_nodes and m.node_tree.nodes.get('Principled BSDF')}
o0=len(s.objects);mes0=len(bpy.data.meshes);i0=set(i.name for i in bpy.data.images);a=apply(s)
assert o0==len(s.objects) and mes0==len(bpy.data.meshes) and i0==set(i.name for i in bpy.data.images)
selected=[]
for m in bpy.data.materials:
    if 'Paint layer family' not in m: continue
    b=m.node_tree.nodes.get('Principled BSDF')
    assert tuple((i.name,i.links[0].from_node.name if i.is_linked else None) for i in b.inputs if i.name!='Base Color')==before[m.name][1]
    assert len(m.node_tree.nodes)>=before[m.name][0]+12 and b.inputs['Base Color'].links[0].from_node.blend_type=='ADD'
    selected.append([m.name,m['Paint layer family']])
report={'result':a,'objects':o0,'meshes':mes0,'images':len(i0),'affected':selected}
(root/'checks/painted/surfaces/audit.json').write_text(json.dumps(report,indent=2),encoding='utf8')
print('PAINTED SURFACES VERIFIED',a,'unchanged object mesh and image inventories',o0,mes0,len(i0),flush=True)
