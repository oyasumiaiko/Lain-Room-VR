import bpy,math
def apply(s):
 c=bpy.data.collections.new('24  •  Near service loom');s.collection.children.link(c)
 def add(name,d,m):
  o=bpy.data.objects.new(name,d);c.objects.link(o);d.materials.append(m);return o
 def mat(name,co):
  m=bpy.data.materials.new(name);m.use_nodes=True
  p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=(*co,1);p.inputs['Roughness'].default_value=.62;return m,p
 m,p=mat('Swoop / rubbed navy rubber',(.023,.033,.061))
 n=m.node_tree.nodes;l=m.node_tree.links.new
 g=n.new('ShaderNodeNewGeometry'); a=n.new('ShaderNodeVectorMath');a.operation='DOT_PRODUCT';a.inputs[1].default_value=(.0,-.52,-.82);l(g.outputs['Normal'],a.inputs[0])
 r=n.new('ShaderNodeValToRGB');r.color_ramp.interpolation='EASE'
 for i,(t,co) in enumerate([(.1,(.007,.012,.025,1)),(.48,(.023,.032,.057,1)),(.75,(.059,.081,.123,1)),(.95,(.087,.113,.159,1))]):
  e=r.color_ramp.elements[i] if i<2 else r.color_ramp.elements.new(t);e.position=t;e.color=co
 l(a.outputs['Value'],r.inputs[0]);l(r.outputs[0],p.inputs['Base Color']);l(r.outputs[0],p.inputs['Emission Color']);p.inputs['Emission Strength'].default_value=.15
 k,_=mat('Swoop / pressed slate',(.044,.057,.081))
 pts=[(-1.30,-.96,2.54),(-1.19,-.94,2.382),(-1.065,-.79,2.075),(-.845,-.75,2.062),(-.58,-.71,2.139),(-.23,-.69,2.318),(.104,-.688,2.441),(.192,-.688,2.54)]
 def curve(name,pts,rad):
  d=bpy.data.curves.new(name,'CURVE');d.dimensions='3D';d.resolution_u=20;d.bevel_depth=rad;d.bevel_resolution=5;d.use_fill_caps=True
  b=d.splines.new('BEZIER');b.bezier_points.add(len(pts)-1)
  for i,(key,pt) in enumerate(zip(b.bezier_points,pts)):
   key.co=pt;key.handle_left_type=key.handle_right_type='AUTO';key.radius=1+math.sin(i*.62)*.075
  add(name,d,m)
 curve('Supplemental rubber service loop',pts,.072)
 curve('Supplemental secured telemetry',[(x-.056,y+.035,z+.026) for x,y,z in pts],.024)
 for i,(x,y,z) in enumerate((pts[0],pts[-1])):
  for name,rad,lo,hi in [('flush plate',.115,2.525,2.541),('strain collar',.100,2.486,2.527)]:
   vs=[(x-.015+rad*math.cos(t*math.tau/32),y+.012+rad*math.sin(t*math.tau/32),h) for h in (lo,hi) for t in range(32)]
   fs=[tuple(reversed(range(32))),tuple(range(32,64))]+[(a,(a+1)%32,(a+1)%32+32,a+32) for a in range(32)]
   nm=f'Loop mount {i+1} / {name}'
   d=bpy.data.meshes.new(nm);d.from_pydata(vs,[],fs);o=add(nm,d,k);b=o.modifiers.new('Shallow rolled edge','BEVEL');b.width=.003;b.segments=3
 return {'mounts':'2 secured to ceiling at z=2.54 m','lowest_sleeve_m':1.98,'scope':'added only; all old meshes intact'}
