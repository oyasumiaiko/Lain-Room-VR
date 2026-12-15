"""只读寻找可落地并靠住主机、又不压线的拆机盖摆位。"""
import bpy,math,sys
from mathutils import Matrix,Vector as V,Euler
from mathutils.bvhtree import BVHTree
dg=bpy.context.evaluated_depsgraph_get()
root=bpy.data.objects['Service  /  detached cover']
orig=root.matrix_world.copy()
def bounds(vs):return tuple((min(v[i] for v in vs),max(v[i] for v in vs)) for i in range(3))
def overlap(a,b):return not any(x1<y0 or y1<x0 for (x0,x1),(y0,y1) in zip(a,b))
def get(o,remap=lambda p:p):
    e=o.evaluated_get(dg)
    m=e.data;m.calc_loop_triangles()
    return [remap(e.matrix_world@v.co) for v in m.vertices],[t.vertices[:] for t in m.loop_triangles]
L=[(o,*get(o,lambda v:orig.inverted()@v)) for o in root.children if o.type=='MESH']
ob=[]
roi=((-1.54,-.62),(-1.101,-.38),(.0,.49))
for o in bpy.context.scene.objects:
    if o.type!='MESH' or o.parent==root:continue
    if o.name.startswith(('Oak •','Underlayment')):continue
    if not overlap(bounds([o.matrix_world@V(p) for p in o.bound_box]),roi):continue
    vs,fs=get(o)
    ob.append((o.name,bounds(vs),BVHTree.FromPolygons(vs,fs,all_triangles=True)))
scores=[]
for of in [0,-.036,.036,-.072,.072,-.108,.108,-.144]:
 for x in [-1.08,-1.045,-1.005,-.970,-.932,-1.12,-1.156,-1.198,-1.23]:
  for t in [.18,.25,.33,.39]:
   y=-.814+of
   a=Euler((.0,t,1.37)).to_matrix()
   zz=.0004-min((a@p).z for o,v,f in L for p in v)
   mats=Matrix.LocRotScale(V((x,y,zz)),a,None)
   hits=[]; sumhits=0; gaps=[]
   for o,v,f in L:
    vs=[mats@p for p in v];b=bounds(vs);tr=BVHTree.FromPolygons(vs,f,all_triangles=True)
    for k,bb,T in ob:
     if not overlap(b,bb):continue
     h=T.overlap(tr)
     if h: sumhits+=len(h);hits.append((len(h),o.name,k))
    if o.name=='Removable lid':
     for p in vs:
      if p.z<.375:continue
      for k,bb,T in ob:
       if not k.startswith(('Access','Fan','Host cabinet','Door','Die-cast','Gasket','Fan guard')):continue
       if not overlap(tuple((a-.08,a+.08) for a in p),bb):continue
       q,no,idx,dist=T.find_nearest(p,.08)
       if dist is not None:gaps.append((dist,k))
   gap,gname=min(gaps) if gaps else (.081,'no upper support')
   sc=(abs(x+1.08)+.65*abs(y+.814)+.03*abs(t-.25))
   scores.append((sumhits,round(sc,4),x,y,zz,t,round(gap,5),gname,sorted(hits,reverse=True)[:4]))
print('OBSTACLES',len(ob),'TRIED',len(scores))
for q in sorted(scores)[:22]:print('LID',q,flush=True)
