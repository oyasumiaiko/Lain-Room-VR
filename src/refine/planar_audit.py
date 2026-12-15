"""从 Blender 后台只读筛查任意朝向的近共面重叠面，不判定实体穿透。
用法：blender -b --factory-startup --disable-autoexec file.blend --python-exit-code 2
      -P src/refine/planar_audit.py -- [--output path] [--evaluated]
"""
from __future__ import annotations
from argparse import ArgumentParser
from collections import defaultdict,Counter
from dataclasses import dataclass
from itertools import product
from math import floor,sqrt
from pathlib import Path
import json, sys, time
import bpy
from mathutils import Vector
from mathutils.geometry import tessellate_polygon

PLANE=1e-5        # 10 µm 的平行表面间距
NORMAL=1.5e-5     # 分量误差包络，不将明显有角度的相交面算作共面
AREA=25.e-6       # 25 mm²: 滤掉微小的砂粒/刷毛/布料面
N_BIN=1e-4
D_BIN=1.e-4
X_BIN=.36
UV_EPS=2.e-11
EXTERIOR={'03','04'}
def sgn(v):
    return 1. if v>=0 else -1.
def cross2(a,b,p):
    return (b[0]-a[0])*(p[1]-a[1])-(b[1]-a[1])*(p[0]-a[0])
def signed(p):
    return .5*sum(a[0]*b[1]-a[1]*b[0] for a,b in zip(p,p[1:]+p[:1]))
def ccw(p):
    return p if signed(p)>0 else p[::-1]
def normalize_poly(p):
    q=[]
    for v in p:
        if not q or abs(v[0]-q[-1][0])+abs(v[1]-q[-1][1])>1e-9:q.append(v)
    if len(q)>1 and abs(q[0][0]-q[-1][0])+abs(q[0][1]-q[-1][1])<=1e-9:q.pop()
    return ccw(q) if len(q)>=3 else ()
def convex_pieces(p):
    if len(p)<3:return ()
    if all(cross2(p[i-1],a,p[(i+1)%len(p)])>=-UV_EPS for i,a in enumerate(p)):
        return (p,)
    poly=[Vector((x,y,0.)) for x,y in p]
    return tuple(ccw(tuple(p[v] if isinstance(v,int) else (v.x,v.y) for v in tri)) for tri in tessellate_polygon([poly]))
def clip(subject,clipper):
    for a,b in zip(clipper,clipper[1:]+clipper[:1]):
        if not subject:break
        prev=subject[-1]; h0=cross2(a,b,prev); out=[]
        for v in subject:
            h=cross2(a,b,v)
            if (h>=-UV_EPS)!=(h0>=-UV_EPS) and abs(h-h0)>1e-20:
                t=min(1.,max(0.,h0/(h0-h)))
                out.append((prev[0]+(v[0]-prev[0])*t,prev[1]+(v[1]-prev[1])*t))
            if h>=-UV_EPS:out.append(v)
            prev,h0=v,h
        subject=tuple(out)
    return subject

@dataclass(slots=True)
class Face:
    name:str
    label:str
    idx:int
    p:tuple
    n:tuple
    d:float
    mn:tuple
    mx:tuple
    area:float
    axis:int
    outward:tuple

def new_face(name,idx,p,n,label=''):
    length=sqrt(sum(v*v for v in n)); n=tuple(v/length for v in n)
    external=n
    # 只将法线确定方向一次；真正比较时支持两片面的反向法线。
    direction=sgn(next((v for v in n if abs(v)>.02),n[-1]))
    n=tuple(direction*v for v in n)
    axis=max(range(3),key=lambda i:abs(n[i]))
    d=sum(u*v for u,v in zip(n,p[0]))
    if max(abs(sum(n[i]*q[i] for i in range(3))-d) for q in p)>PLANE: return None
    u,v=(i for i in range(3) if i!=axis)
    pp=normalize_poly(tuple((q[u],q[v]) for q in p))
    area=abs(signed(pp))/abs(n[axis]) if pp else 0.
    if area<AREA*.999: return None
    return Face(name,label,idx,p,n,d,tuple(min(q[k] for q in p) for k in range(3)),
                tuple(max(q[k] for q in p) for k in range(3)),area,axis,external)

def binned(lo,hi,size):
    return range(floor(lo/size),floor(hi/size)+1)
def overlap(a,b):
    if a.name==b.name or any(a.mn[i]>b.mx[i]+PLANE or b.mn[i]>a.mx[i]+PLANE for i in range(3)):return None
    rev=1. if sum(x*y for x,y in zip(a.n,b.n))>=0 else -1.
    nb=[rev*x for x in b.n]; bd=rev*b.d
    if max(abs(x-y) for x,y in zip(a.n,nb))>NORMAL: return None
    axis=a.axis; u,v=(i for i in range(3) if i!=axis)
    if abs(nb[axis])<.55:return None
    if (min(a.mx[u],b.mx[u])-max(a.mn[u],b.mn[u]))*(min(a.mx[v],b.mx[v])-max(a.mn[v],b.mn[v]))<AREA*.55:return None
    pa=normalize_poly(tuple((p[u],p[v]) for p in a.p))
    projected=[]
    for p in b.p:
        gap=sum(x*y for x,y in zip(a.n,p))-a.d
        projected.append((p[u]-gap*a.n[u],p[v]-gap*a.n[v]))
    pb=normalize_poly(tuple(projected))
    areas=0.; max_gap=0.; best=(0.,(),())
    for m in convex_pieces(pa):
        for n in convex_pieces(pb):
            q=clip(m,n)
            if len(q)<3: continue
            w=abs(signed(q))/abs(a.n[axis])
            if w<1e-11:continue
            c=[]
            for x,y in q:
                pa0=(a.d-a.n[u]*x-a.n[v]*y)/a.n[axis]
                pb0=(bd-nb[u]*x-nb[v]*y)/nb[axis]
                gap=abs(pa0-pb0)*abs(a.n[axis])
                max_gap=max(max_gap,gap)
                vertex=[0.,0.,0.];vertex[u]=x;vertex[v]=y;vertex[axis]=(pa0+pb0)*.5
                c.append(vertex)
            if w>best[0]:best=(w,tuple(sum(p[i] for p in c)/len(c) for i in range(3)),q)
            areas+=w
    if areas+1e-11<AREA or max_gap>PLANE+1e-10:return None
    facing='same' if sum(x*y for x,y in zip(a.outward,b.outward))>0 else 'opposed'
    return {'a':a.name, 'b':b.name, 'group_a':a.label, 'group_b':b.label, 'a_face':a.idx, 'b_face':b.idx,
            'area_mm2':round(areas*1e6,3),'gap_um':round(max_gap*1e6,3),'facing':facing,
            'axial':sum(abs(x)>5.e-6 for x in a.n)==1,
            'point_m':[round(v,6) for v in best[1]], 'outward':[round(v,8) for v in a.outward]}

def screen(faces):
    # 分箱范围含整个公差区间，避免恰落在取整边界时漏报；保留共面精测。
    bins={}
    counters=Counter()
    hits=[]
    envelope=max((sum(max(abs(a.mn[i]),abs(a.mx[i])) for i in range(3)) for a in faces),default=0.)
    dp=PLANE+NORMAL*(envelope+.0001)
    for j,a in enumerate(faces):
        out=a.n
        candidates=set()
        # Canonical sign tie near zero can yield opposite representatives.
        signs=(1,-1) if any(abs(abs(v)-.02)<NORMAL for v in a.n) else (1,)
        for sign in signs:
            ns=[v*sign for v in out]; d=sign*a.d
            for k in product(*(binned(v-NORMAL,v+NORMAL,N_BIN) for v in ns),binned(d-dp,d+dp,D_BIN)):
                b=bins.get(k)
                if b:
                    for x in binned(a.mn[0]-PLANE,a.mx[0]+PLANE,X_BIN):
                        candidates.update(b.get(x,()))
        for k in candidates:
            b=faces[k]
            got=overlap(a,b)
            counters['tested_pairs']+=1
            if got: hits.append(got)
        key=tuple(floor(v/N_BIN) for v in out)+(floor(a.d/D_BIN),)
        bucket=bins.setdefault(key,{})
        for x in binned(a.mn[0],a.mx[0],X_BIN):bucket.setdefault(x,[]).append(j)
    return hits,counters

def selfcheck():
    # 一个 37° 旋转的 400 mm² 平面：同向、反向、同平面不重叠、超差。
    from math import cos,sin,radians
    t=radians(37)
    normal=(0.,-sin(t),cos(t))
    def square(name,offset=0.,dx=0.,s=.02,reverse=False):
        p=tuple((x+dx, y*cos(t)+offset*normal[1],y*sin(t)+offset*normal[2])
                for x,y in ((0.,0.),(s,0.),(s,s),(0.,s)))
        return new_face(name,0,p[::-1] if reverse else p,Vector(normal)*(-1 if reverse else 1))
    a=square('A'); b=square('B',PLANE*.8,.01); c=square('C',0,.022)
    d=square('D',PLANE*1.2,0); e=square('E',0,0,.02,True)
    assert overlap(a,b)['area_mm2']==200. and overlap(a,b)['axial'] is False
    assert overlap(a,c) is None and overlap(a,d) is None
    assert overlap(a,e)['facing']=='opposed'
    allhits,_=screen([a,b,c,d,e]); assert any({k['a'],k['b']}=={'A','B'} for k in allhits)
    # Concave L is tested by tessellation; its empty corner may not count.
    a0=((0.,0.,0.),(.06,0.,0.),(.06,.02,0.),(.02,.02,0.),(.02,.06,0.),(0.,.06,0.))
    a1=((.03,.03,0.),(.05,.03,0.),(.05,.05,0.),(.03,.05,0.))
    f=new_face('L',0,a0,(0.,0.,1.)); g=new_face('hole',0,a1,(0.,0.,1.))
    assert overlap(f,g) is None
    print('PLANAR SELF CHECK PASSED',flush=True)

def collect(scene,dg,evaluated):
    faces=[]; stats=Counter()
    for obj in scene.objects:
        if obj.type!='MESH' or obj.hide_render: continue
        if not any(c.name[:2] not in EXTERIOR for c in obj.users_collection):continue
        thing=obj.evaluated_get(dg) if evaluated else obj
        mesh=thing.data
        world=thing.matrix_world
        try: normals=world.to_3x3().inverted().transposed()
        except ValueError:continue
        pts=[tuple(world @ v.co) for v in mesh.vertices]
        parent=obj
        while parent.parent:parent=parent.parent
        for f in mesh.polygons:
            if f.use_smooth:continue
            if f.area<AREA*.95 and max(obj.scale)<1.:continue
            n=(normals@f.normal).normalized()
            if n.length_squared<.99:continue
            face=new_face(obj.name,f.index,tuple(pts[i] for i in f.vertices),n,parent.name)
            if face:faces.append(face)
        stats['objects']+=1
    return faces,stats

def visibility(hits,scene,dg):
    # Diagnostic only: representative point may not capture openings or full exposure;
    # a different first hit suggests overlap is buried in another part.
    for hit in hits:
        p=Vector(hit['point_m']); n=Vector(hit['outward']).normalized()
        result={}
        for distance in (.03,.16):
            yes,loc,nrm,idx,obj,world=scene.ray_cast(dg,p+n*distance,-n,distance=distance+PLANE*2)
            result[str(distance)]={'first':obj.name if yes else None,'raise_mm':round((loc-p).dot(n)*1e3,4) if yes else None}
        hit['ray_hint']=result
def main():
    cli=ArgumentParser()
    cli.add_argument('--output',type=Path)
    cli.add_argument('--evaluated',action='store_true')
    cli.add_argument('--self-only',action='store_true')
    cli.add_argument('--ray-rank',type=int,default=90)
    args=cli.parse_args(sys.argv[sys.argv.index('--')+1:] if '--' in sys.argv else [])
    selfcheck()
    if args.self_only: return
    start=time.monotonic()
    s=bpy.context.scene; dg=bpy.context.evaluated_depsgraph_get()
    faces, stats=collect(s,dg,args.evaluated)
    print('COLLECT',len(faces),stats,'seconds',round(time.monotonic()-start,2),flush=True)
    hits,more=screen(faces)
    hits.sort(key=lambda h:(-h['area_mm2'],h['a'],h['b']))
    ranked={}
    for row in hits:
        k=row['facing']+('_axial' if row['axial'] else '_oblique')
        ranked.setdefault(k,[]).append(row)
    for subset in ranked.values():visibility(subset[:args.ray_rank],s,dg)
    summary={k:len(subset) for k,subset in ranked.items()}
    report={'file':Path(bpy.data.filepath).name,'input':'evaluated' if args.evaluated else 'original mesh data',
            'tested_objects':stats['objects'],'planar_nonsmooth_faces':len(faces),'candidate_pair_tests':more['tested_pairs'],
            'plane_limit_um':PLANE*1e6,'min_projected_overlap_mm2':AREA*1e6,'counts':summary,
            'candidates':ranked,
            'limits':'Not a collision proof. Excludes smooth faces/exterior. Opposed overlap may be a hidden mating surface. Inspect evidence in situ.'}
    path=args.output or Path(__file__).resolve().parents[2]/'checks'/'refine-planar'/(('evaluated-' if args.evaluated else 'source-')+Path(bpy.data.filepath).stem+'.json')
    path.parent.mkdir(parents=True,exist_ok=True)
    path.write_text(json.dumps(report,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print('PLANAR AUDIT',summary,'in',round(time.monotonic()-start,2),'seconds',path,flush=True)
    for key in ('same_oblique','same_axial'):
        for row in ranked.get(key,[])[:32]:
            print(key, row['area_mm2'],row['gap_um'],row['a'],row['b'],row['point_m'],row.get('ray_hint',{}).get('0.16'),flush=True)
if __name__=='__main__':main()
