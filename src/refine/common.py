"""安全地复用第一版造型函数。这个模块不会导入或执行原场景的初始化。"""
from __future__ import annotations
from pathlib import Path
from contextlib import contextmanager
from types import SimpleNamespace
import ast, hashlib, importlib.util, random, warnings
import bpy,bmesh,os,sys,math,time,json,traceback
from collections import Counter,defaultdict
from math import pi,tau,sin,cos,atan2,acos,sqrt,exp,radians as deg,copysign,floor
from mathutils import Vector as V,Matrix,Euler,Quaternion
ROOT=Path(__file__).resolve().parents[2]
BASE=ROOT/'Layer 09 - Lain.blend'
FINAL=ROOT/'Layer 09 - Lain - Refined.blend'
SHA256='BA052735332F2C9C319BBAA74F80A9486F8106D861E241BC463936943192BD23'
MODULES=('coolant','cabinet','desk','softgoods','props','room')
AUDITS=ROOT/'checks'/'refined'
MATERIALS={'steel':'Steel  /  polished edge','void':'Recesses','stickers':'Plates  /  serial numbers'}

def base_hash():
    return hashlib.file_digest(BASE.open('rb'),'sha256').hexdigest().upper()

def _helpers(seed):
    wp=ROOT/'src/workshop.py'
    nodes=ast.parse(wp.read_text(encoding='utf8'),filename=str(wp)).body
    # 只取函数，避免第一版脚本开头清空场景、创建世界、修改偏好。
    # progress 另行实现，以免覆盖/追加第一版日志。
    defs=[n for n in nodes if isinstance(n,ast.FunctionDef) and n.name!='progress']
    assert len(defs)==29 or len(defs)>=25, f'Missing modeling helper definitions: {wp}'
    r=random.Random(seed)
    g=dict(globals(), S=bpy.context.scene, ROOT=ROOT, A=ROOT/'assets',
           P=ROOT/'assets'/'print', T=ROOT/'assets'/'scans',
           C=None,parent=None,memo={},M={},R=r,rr=r.uniform,pick=r.choice,odds=r.random)
    g.update({key:bpy.data.materials[value] for key,value in MATERIALS.items()})
    exec(compile(ast.Module(body=defs,type_ignores=[]),str(wp),'exec'),g)
    return SimpleNamespace(**g),g

class Context:
    def __init__(self,zone='integration'):
        self.zone=zone; self.s=bpy.context.scene; self.scene=self.s
        self.h,self.g=_helpers(int.from_bytes(hashlib.sha256(zone.encode('utf8')).digest()[:4],'big'))
        self.notes=[]
    def use(self,name):
        """用单独的集合保存新部件，但保持物件原有的父子关系。"""
        self.h.section(name)
        return self.g['C']
    @contextmanager
    def parent(self,o):
        prev=self.g['parent']; self.g['parent']=o; self.h.parent=o
        try: yield o
        finally:
            self.g['parent']=prev; self.h.parent=prev
    def obj(self,name):
        return bpy.data.objects[name]
    def material(self,name):
        return bpy.data.materials[name]
    def note(self,issue,before,after,units=None):
        d={'zone':self.zone,'issue':issue,'before':before,'after':after}
        if units:d['units']=units
        self.notes.append(d)
        print('NOTE',self.zone,issue,flush=True)
    def update(self):
        bpy.context.view_layer.update()
    def world_mesh(self,o,m=None):
        bpy.context.view_layer.update()
        return [o.matrix_world@v.co for v in (m or o.data).vertices]

def exact_prefix(prefix, collections=None):
    pool=bpy.context.scene.objects if collections is None else (o for c in collections for o in bpy.data.collections[c].objects)
    return [o for o in pool if o.name==prefix or (o.name.startswith(prefix+'.') and o.name[len(prefix)+1:].isdigit())]

def module(name):
    assert name in MODULES, name
    path=ROOT/'src'/'refine'/(name+'.py')
    spec=importlib.util.spec_from_file_location('lain_refine_'+name,path)
    loaded=importlib.util.module_from_spec(spec);spec.loader.exec_module(loaded)
    return loaded

def apply_modules(modules=MODULES):
    items=[]
    for name in modules:
        assert bpy.context.scene.collection is not None and bpy.data.filepath
        t=time.monotonic()
        ctx=Context(name)
        print('REFINING',name,flush=True)
        mod=module(name)
        mod.apply(ctx)
        ctx.update()
        items.extend(ctx.notes)
        print('FINISHED',name,round(time.monotonic()-t,2),'seconds',len(ctx.notes),'checks',flush=True)
    return items

def write_json(path,data):
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(data,ensure_ascii=False,indent=2)+'\n',encoding='utf8')
