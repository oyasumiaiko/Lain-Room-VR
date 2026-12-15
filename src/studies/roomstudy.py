"""从只读的原精修房间派生并列观察场景。共享不改的网格，单独保存有改动的对象和照明。"""
from __future__ import annotations
from pathlib import Path
from contextlib import contextmanager
from collections import Counter,defaultdict
from importlib.util import spec_from_file_location,module_from_spec
from types import SimpleNamespace
import bpy,sys,math,hashlib,json
from mathutils import Vector as V, Matrix, Quaternion, Euler
ROOT=Path(__file__).resolve().parents[2]
REFINED=ROOT/'Layer 09 - Lain - Refined.blend'
BASE_VERSION=ROOT/'Layer 09 - Lain.blend'
REFINED_SHA='12BC9F8FB4A1C7F59B270FA24F958E55A8AB67BB216FC74317ADD8527BF10308'
BASE_SHA='BA052735332F2C9C319BBAA74F80A9486F8106D861E241BC463936943192BD23'
OUTPUT=ROOT/'Lain Room - Scene Studies.blend'
CHECKS=ROOT/'checks'/'studies'
def hashfile(p):
    with open(p,'rb') as f:return hashlib.file_digest(f,'sha256').hexdigest().upper()
def load_from(path,name):
    s=spec_from_file_location(name,path)
    m=module_from_spec(s);s.loader.exec_module(m)
    return m
_HELPERS=load_from(ROOT/'src/refine/common.py','lain_refine_helpers')
REGISTRY={
 '01':('01  /  Layer 02 · New NAVI','early','Reference-led | early room as the new NAVI is set up'),
 '01B':('01B  /  Layer 03 · Open cases','psyche','Reference-led | the floor-based bench illustrated in the official guide'),
 '02':('02  /  Layer 09 · Backlit window','middle','Reference-led | window and electronics during Layer 09'),
 '03':('03  /  Layer 12 · Landscape','late','Reference-led | the room at Alice’s arrival in Layer 12'),
 '04':('04  /  Layer 09 · Phosphor night','night','Reference-led lighting variation | deep black, cold CRTs, restrained green'),
 '05':('05  /  Study · Silver morning','silver','Interpretive light study | pearly sky, cool natural daylight'),
 '06':('06  /  Study · Last warm lamp','amber','Interpretive light study | sodium amber versus device greens'),
}
def numbered_orig(obj,s):
    return obj.name==s or (obj.name.startswith(s+'.') and obj.name[len(s)+1:].isdigit())
def by_prefix(name,root):
    return name.startswith(root)
def _activate(scene):
    w=bpy.context.window
    if w is not None:w.scene=scene
    assert bpy.context.scene==scene or w is None
def _settings(base,new):
    new.unit_settings.system='METRIC'
    new.unit_settings.length_unit='METERS'
    new.unit_settings.scale_length=1.
    new.render.engine=base.render.engine
    for a in ('resolution_x','resolution_y','resolution_percentage','film_transparent','pixel_aspect_x','pixel_aspect_y'):
        setattr(new.render,a,getattr(base.render,a))
    new.render.image_settings.file_format='PNG';new.render.image_settings.color_depth='16'
    new.render.filepath='//views-studies/'
    for a in ('samples','preview_samples','use_adaptive_sampling','adaptive_threshold','use_denoising','max_bounces','diffuse_bounces',
              'glossy_bounces','transmission_bounces','transparent_max_bounces','sample_clamp_indirect'):
        setattr(new.cycles,a,getattr(base.cycles,a))
    new.cycles.device='CPU'
    new.view_settings.view_transform=base.view_settings.view_transform
    new.view_settings.look=base.view_settings.look
    new.view_settings.exposure=0
    new.world=base.world.copy()
    new.world.name=new.name+'  /  World'
    # 各场景的合成独立，不能共享原场景的引用。
    if base.compositing_node_group:
        new.compositing_node_group=base.compositing_node_group.copy()
        new.compositing_node_group.name=new.name+'  /  Lens bloom'
        for node in new.compositing_node_group.nodes:
            if node.bl_idname=='CompositorNodeRLayers':
                node.scene=new
                node.layer=new.view_layers[0].name
    new['Scale']='meters; one Blender unit equals one meter'
    new['Navigation']='Start in free perspective; View > Navigation > Walk Navigation'

def _collections(scene,origin,tag):
    """每个场景分别拥有集合；不会在一个场景里隐藏而误伤其它场景。"""
    for c in origin.collection.children:
        k=bpy.data.collections.new(tag+' / '+c.name)
        k['Derived from']=c.name; k.color_tag=c.color_tag
        scene.collection.children.link(k)
        for o in c.objects:
            if o.type not in {'LIGHT','CAMERA'}:k.objects.link(o)
        if c.children:
            raise RuntimeError('Original scene layout changed: nested collection should be handled explicitly '+c.name)
class Context:
    def __init__(self,tag,base,scene=None,copy_geometry=True):
        self.tag=tag;self.base=base
        self.scene=scene or bpy.data.scenes.new(REGISTRY[tag][0]);self.s=self.scene
        _settings(base,self.scene)
        self.scene['Edition']=REGISTRY[tag][2]
        _activate(self.scene)
        if copy_geometry:_collections(self.scene,base,tag)
        seed=int.from_bytes(hashlib.sha256(('scene-study:'+tag).encode()).digest()[:4],'big')
        self.h,self._g=_HELPERS._helpers(seed)
        self._g['S']=self.scene
        self.notes=[];self.views=[]
        self.clones={}
        self.use('modeled detail')
    def use(self,name):
        self.h.section(self.tag+'  •  '+name)
        return self._g['C']
    @contextmanager
    def parent(self,o):
        old=self._g['parent'];self._g['parent']=o
        try:yield o
        finally:self._g['parent']=old
    def obj(self,name):return self.base.objects[name]
    def material(self,name):return bpy.data.materials[name]
    def orig(self,name):return self.base.objects[name]
    def objects(self,prefix,source=None,exact=False):
        pool=(self.base if source=='base' else self.scene).objects
        return [o for o in pool if (numbered_orig(o,prefix) if exact else o.name.startswith(prefix))]
    def update(self):
        if bpy.context.scene==self.scene:bpy.context.view_layer.update()
        elif self.scene.view_layers:self.scene.view_layers[0].update()
    def drop(self,seq,recursive=True):
        """只解除目标场景与对象的关系。旧对象及旧集合都不会删。"""
        if isinstance(seq,(str,bpy.types.Object)):seq=[seq]
        links=set(self.scene.collection.children)
        remove=set()
        for item in seq:
            o=self.base.objects.get(item) if isinstance(item,str) else item
            if o is None:o=self.scene.objects.get(item)
            if o is None:raise KeyError(item)
            remove.add(o)
            if recursive:remove.update(o.children_recursive)
        for o in remove:
            for c in tuple(o.users_collection):
                if c in links:c.objects.unlink(o)
        return len(remove)
    def drop_where(self,pred):
        return self.drop([o for o in self.scene.objects if pred(o)],recursive=False)
    def drop_collection(self,prefix):
        count=0
        for c in tuple(self.scene.collection.children):
            n=str(c.get('Derived from',c.name))
            if n.startswith(prefix):
                self.scene.collection.children.unlink(c);count+=len(c.objects)
        return count
    def clone(self,name,descendants=True,replace=True,data=False,location=None,rotation=None):
        src=self.obj(name) if isinstance(name,str) else name
        if src in self.clones:
            res=self.clones[src]
        else:
            seq=[src]+(list(src.children_recursive) if descendants else [])
            target=self._g['C']; prev=self._g['parent']
            if replace:self.drop(seq,recursive=False)
            for o in seq:
                c=o.copy()
                c.name=self.tag+' · '+o.name
                # 光和相机的数据必须完全独立。造型对象按需复制材质/网格。
                if o.data and (data or o.type in {'LIGHT','CAMERA'}): c.data=o.data.copy()
                target.objects.link(c)
                self.clones[o]=c
            for o in seq:
                if o.parent in self.clones:self.clones[o].parent=self.clones[o.parent]
            res=self.clones[src]
            if prev is not None:
                world=src.matrix_world.copy()
                res.parent=prev;res.matrix_world=world
        if location is not None:res.location=location
        if rotation is not None:
            if isinstance(rotation,(float,int)):res.rotation_euler.z=rotation
            else:res.rotation_euler=rotation
        self.update()
        return res
    def local_material(self,o,m,index=0):
        mat=bpy.data.materials[m] if isinstance(m,str) else m
        assert self.base.objects.get(o.name)!=o, ('not a writable variant object',o.name)
        if not o.material_slots:
            o.data=o.data.copy();o.data.materials.append(mat)
        else:
            o.material_slots[index].link='OBJECT'
            o.material_slots[index].material=mat
        return o
    def view(self,title,p,target,lens,focus=0,aperture=8.0,primary=False):
        # 相机是编排的观察位，不是 VR 特定的锚点。
        hold=self._g['C'];par=self._g['parent']
        self.use('viewpoints');name=self.tag+' / '+title
        o=self.h.cam(name,p,target,lens,focus)
        o.data.display_size=.09
        o.data.clip_start=.018
        if focus:o.data.dof.aperture_fstop=aperture
        self._g['C']=hold;self._g['parent']=par
        if primary or self.scene.camera is None:self.scene.camera=o
        self.views.append(o)
        return o
    def camera(self,*a,**k):return self.view(*a,**k)
    def note(self,source,decision,inference=None):
        d={'scene':self.tag,'source':source,'decision':decision}
        if inference:d['inference']=inference
        self.notes.append(d)
        print('STUDY',self.tag,decision,flush=True)
    def lights(self,*names):
        prev=self._g['C'];self.use('lighting')
        out=[self.clone(name,descendants=False,replace=False) for name in names]
        self._g['C']=prev
        return out
    def write_proof(self):
        self.update()
        return {'title':self.scene.name,'objects':Counter(o.type for o in self.scene.objects),
                'views':[{'name':o.name,'position_m':[round(v,4) for v in o.location],'lens':o.data.lens} for o in self.views],
                'notes':self.notes}

def viewport(scene):
    _activate(scene)
    cam=scene.camera
    assert cam is not None
    vcam=cam.matrix_world.to_quaternion()
    for scr in bpy.data.screens:
        for a in scr.areas:
            if a.type!='VIEW_3D':continue
            sp=a.spaces.active
            sp.shading.type='SOLID';sp.shading.color_type='TEXTURE'
            sp.overlay.show_overlays=False;sp.show_gizmo=False
            sp.clip_start=.025;sp.clip_end=130
            reg=sp.region_3d;reg.view_perspective='PERSP';reg.view_rotation=vcam
            reg.view_distance=2.1
            reg.view_location=cam.matrix_world.translation+vcam@V((0,0,-2.1))
            sp.lens=cam.data.lens*2
