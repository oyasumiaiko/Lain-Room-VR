from pathlib import Path
import bpy,math
from mathutils import Vector,Quaternion,Euler
ROOT=Path(__file__).resolve().parents[2]
CHECK=ROOT/'checks/district-interior'
OUT=ROOT/'district-modules/District - Interior.blend'
def color(value):
 if not isinstance(value,str):return tuple(value[:3])
 h=value.strip('#')
 def cv(n):
  x=int(n,16)/255;return x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4
 return tuple(cv(h[i:i+2]) for i in (0,2,4))
class Kit:
 def __init__(self,s):
  self.s=s;self.root=bpy.data.collections.new('DISTRICT_INTERIOR');s.collection.children.link(self.root);self.active=self.root
 def section(self,name):
  c=self.root.children.get(name)
  if c is None:c=bpy.data.collections.new(name);self.root.children.link(c)
  self.active=c;return c
 def mat(self,name,hex,rough=.6,metal=0):
  name='District intérieur / '+name
  m=bpy.data.materials.get(name)
  if m:return m
  m=bpy.data.materials.new(name);m.diffuse_color=(*color(hex),1);m.use_nodes=True
  p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Base Color'].default_value=m.diffuse_color;p.inputs['Roughness'].default_value=rough;p.inputs['Metallic'].default_value=metal
  return m
 def glow(self,name,hex,power):
  m=self.mat(name,hex);p=m.node_tree.nodes.get('Principled BSDF');p.inputs['Emission Color'].default_value=(*color(hex),1);p.inputs['Emission Strength'].default_value=power;return m
 def place(self,name,data,center=(0,0,0),mat=None,rot=None,bevel=0):
  o=bpy.data.objects.new(name,data);self.active.objects.link(o);o.location=center
  if mat and data:o.data.materials.append(mat)
  if rot is not None:
   if isinstance(rot,Quaternion):o.rotation_mode='QUATERNION';o.rotation_quaternion=rot
   else:o.rotation_euler=rot
  if bevel and o.type=='MESH':
   b=o.modifiers.new('Radius / worn separation of faces','BEVEL');b.width=bevel;b.segments=2
   b.affect='EDGES';b.harden_normals=True
   n=o.modifiers.new('Weighted face normals','WEIGHTED_NORMAL');n.keep_sharp=True
  return o
 def mesh(self,name,v,f,mat=None,center=(0,0,0),rot=None,bevel=0):
  d=bpy.data.meshes.new(name);d.from_pydata(v,[],f);d.update();return self.place(name,d,center,mat,rot,bevel)
 def box(self,name,center,size,mat,bevel=.015,rot=None):
  x,y,z=(a*.5 for a in size)
  return self.mesh(name,[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)],[(0,3,2,1),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)],mat,center,rot,bevel)
 def cyl(self,name,center,radius,depth,mat,rot=None,verts=32,bevel=.003):
  v=[(radius*math.cos(a*math.tau/verts),radius*math.sin(a*math.tau/verts),z) for z in (-depth/2,depth/2) for a in range(verts)]
  return self.mesh(name,v,[tuple(reversed(range(verts))),tuple(range(verts,verts*2))]+[(i,(i+1)%verts,(i+1)%verts+verts,i+verts) for i in range(verts)],mat,center,rot,bevel)
 def bar(self,name,a,b,r,mat,verts=16,bevel=.001):
  a,b=Vector(a),Vector(b);return self.cyl(name,(a+b)/2,r,(b-a).length,mat,(b-a).to_track_quat('Z','Y'),verts,bevel)
 def pipe(self,name,points,radius,mat,soft=True):
  d=bpy.data.curves.new(name,'CURVE');d.dimensions='3D';d.bevel_depth=radius;d.bevel_resolution=4;d.resolution_u=12;d.use_fill_caps=True
  if soft:
   s=d.splines.new('BEZIER');s.bezier_points.add(len(points)-1)
   for p,v in zip(s.bezier_points,points):p.co=v;p.handle_left_type=p.handle_right_type='AUTO'
  else:
   s=d.splines.new('POLY');s.points.add(len(points)-1)
   for p,v in zip(s.points,points):p.co=(*v,1)
  return self.place(name,d,mat=mat)
 def area(self,name,center,target,size,power,hex,size_y=None):
  d=bpy.data.lights.new(name,'AREA');d.energy=power;d.color=color(hex)
  if size_y is None:d.size=size
  else:d.shape='RECTANGLE';d.size=size;d.size_y=size_y
  return self.place(name,d,center,rot=(Vector(target)-Vector(center)).to_track_quat('-Z','Y'))
 def label(self,name,text,center,size,mat,face='-Y',font=None):
  d=bpy.data.curves.new(name,'FONT');d.body=text;d.size=size;d.align_x='CENTER';d.align_y='CENTER'
  if font:d.font=font
  ro={'-Y':(math.pi/2,0,0),'+Y':(math.pi/2,0,math.pi),'X':(math.pi/2,0,math.pi/2),'+X':(math.pi/2,0,math.pi/2),'-X':(math.pi/2,0,-math.pi/2),'+Z':(0,0,0),'-Z':(math.pi,0,0)}[face]
  return self.place(name,d,center,mat,ro)
 def mark(self,name,center):
  o=self.place(name,None,center);o.empty_display_type='ARROWS';o.empty_display_size=.14;return o
 def camera(self,name,p,t,lens=21):
  d=bpy.data.cameras.new(name);d.lens=lens;d.sensor_width=36;d.clip_start=.028;d.clip_end=120
  return self.place(name,d,p,rot=(Vector(t)-Vector(p)).to_track_quat('-Z','Y'))
 def finish(self):
  self.s.unit_settings.system='METRIC';self.s.unit_settings.length_unit='METERS'
