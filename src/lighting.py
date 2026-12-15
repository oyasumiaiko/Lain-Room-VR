# Sources are kept apart: blue-hour cross light; low practical in the doorway;
# local, monitor-sized spill sources are parented to the individual CRT housings.
section('80  •  Light | blue hour')
area('Window  /  overcast key',(1.99,1.047,1.765),(-.77,.392,.742),1.907,20.5,'86b6ff',.962)
area('Window  /  sky return',(1.95,.664,2.147),(-1.367,-.752,1.221),1.1,5.1,'9ac8ff',.24)
area('Hall  /  under door',(-.305,-2.428,.021),(-.34,-1.495,.064),.736,1.17,'ffb16c',.013)
area('Hall  /  soft spill',(-.636,-2.294,.221),(-1.209,-1.574,.352),.314,.8,'ffab69',.094)
area('City  /  diffuse return',(-.486,-1.971,2.15),(.1,1.85,.88),1.11,1.2,'8497ca',1.04)
section('90  •  Observation | standing & seated')
S.camera=cam('01  /  At the door',(-.342,-2.174,1.553),(.063,1.186,.832),20.35)
cam('02  /  Between the wires',(.808,-.772,1.308),(-.473,1.302,1.081),23.6)
cam('03  /  At the console',(.236,.695,1.23),(.346,1.759,1.013),28.1,1.03)
sillcam=cam('04  /  By the sill',(-.35,.177,1.458),(1.94,.961,1.266),37.5,2.441)
sillcam.data.dof.aperture_fstop=2.5
cam('05  /  The other room',(.112,.672,1.518),(.53,-1.471,.971),20.7)
cam('06  /  Boards and gaskets',(.197,.634,1.022),(-.855,1.14,.747),35,1.165)
cam('07  /  After school',(.315,-1.211,1.182),(-.244,.287,.216),25.,1.884)
cam('08  /  Service side',(.19,-.126,1.389),(-1.469,-1.244,.777),24.,1.896)
area('Sodium  /  street bounce',(-1.091,.375,2.049),(-1.565,1.711,1.461),.58,.79,'e9b281',.335)
area('Phosphor  /  spill on paper',(-.391,.473,.709),(-.157,-.124,.024),.37,1.02,'88c4ff',.27)
area('Return  /  soft blue',(-.768,-.795,1.456),(-1.703,-1.347,.571),.565,2.65,'92b9e9',.348)
area('Hall  /  graze',(-.049,-2.221,.113),(-.298,-2.401,.904),.383,.81,'ebb17e',.101)
# Gentle, optically plausible highlight bloom; no overlays or painted lighting.
tree=bpy.data.node_groups.new('Phosphor  /  restrained halation','CompositorNodeTree')
S.compositing_node_group=tree
tree.interface.new_socket(name='Image',in_out='OUTPUT',socket_type='NodeSocketColor')
inp=tree.nodes.new('CompositorNodeRLayers');inp.location=(-500,90)
glow=tree.nodes.new('CompositorNodeGlare');glow.inputs['Type'].default_value='Fog Glow';glow.inputs['Quality'].default_value='High';glow.location=(-152,90)
for k,v in {'Threshold':1.14,'Strength':.38,'Size':.58,'Smoothness':.27}.items():
    if k in glow.inputs:glow.inputs[k].default_value=v
out=tree.nodes.new('NodeGroupOutput');out.location=(191,90)
tree.links.new(inp.outputs['Image'],glow.inputs['Image']);tree.links.new(glow.outputs['Image'],out.inputs['Image'])
