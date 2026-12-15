"""Meter-based modeling tools for the apartment. No Blender context-sensitive mesh operators."""
import bpy,bmesh,os,sys,math,random,time,json,warnings,traceback,hashlib
from pathlib import Path
from collections import Counter,defaultdict
from contextlib import contextmanager
from math import pi,tau,sin,cos,atan2,acos,sqrt,exp,radians as deg,copysign,floor
from mathutils import Vector as V,Matrix,Euler,Quaternion
warnings.filterwarnings('ignore',category=DeprecationWarning)
R=random.Random(19840706); rr=R.uniform; pick=R.choice; odds=R.random
A=ROOT/'assets';P=A/'print';T=A/'scans'
S=bpy.context.scene
assert bpy.app.background and not bpy.data.filepath
bpy.ops.object.select_all(action='SELECT');bpy.ops.object.delete(use_global=False)
for c in list(bpy.data.collections):bpy.data.collections.remove(c)
for seq in (bpy.data.meshes,bpy.data.curves,bpy.data.materials,bpy.data.cameras,bpy.data.lights):
    for x in list(seq):
        if not x.users:seq.remove(x)
S.name='Layer 09  |  A room in Setagaya'
S.unit_settings.system='METRIC'; S.unit_settings.length_unit='METERS';S.unit_settings.scale_length=1.
S.render.engine='CYCLES'; S.cycles.samples=128;S.cycles.use_denoising=True;S.cycles.preview_samples=20
S.cycles.use_adaptive_sampling=True;S.cycles.adaptive_threshold=.021; S.cycles.max_bounces=7; S.cycles.diffuse_bounces=4;S.cycles.glossy_bounces=4;S.cycles.transmission_bounces=6
S.cycles.transparent_max_bounces=8;S.cycles.sample_clamp_indirect=6
S.render.resolution_x=2304;S.render.resolution_y=1536;S.render.resolution_percentage=100
S.render.image_settings.file_format='PNG';S.render.image_settings.color_depth='16'
S.render.film_transparent=False;S.view_settings.view_transform='AgX'; S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=0
S.render.filepath='//views/Layer_09.png'
S.world.use_nodes=True
S.world.node_tree.nodes['Background'].inputs['Color'].default_value=(.108,.205,.39,1)
S.world.node_tree.nodes['Background'].inputs['Strength'].default_value=.45
bpy.context.preferences.filepaths.save_version=0
timer=time.monotonic()
def progress(s):
    msg='%7.2fs   %5d objects     %s'%(time.monotonic()-timer,len(bpy.data.objects),s)
    print(msg,flush=True)
    with open(ROOT/'checks'/'progress.log','a',encoding='utf8') as f:f.write(msg+'\n')
def linear(c):
    if not isinstance(c,str):return tuple(c[:3])+(1.,)
    a=tuple(int(c.lstrip('#')[i:i+2],16)/255 for i in (0,2,4))
    return tuple(x/12.92 if x<=.04045 else ((x+.055)/1.055)**2.4 for x in a)+(1.,)
M={}
def mat(name,c,rough=.45,metal=0,coat=0,sheen=0,emit=0,trans=0,micro=0,grit=0,noise=0):
    m=bpy.data.materials.new(name);m.use_nodes=True;M[name]=m
    col=linear(c);m.diffuse_color=col;m.metallic=metal;m.roughness=rough
    n=m.node_tree.nodes; l=m.node_tree.links.new;b=n['Principled BSDF'];b.location=(420,120);n['Material Output'].location=(760,125)
    for key,v in [('Base Color',col),('Roughness',rough),('Metallic',metal),('Coat Weight',coat),('Coat Roughness',max(.08,rough*.48)),('Sheen Weight',sheen),('Emission Strength',emit),('Transmission Weight',trans)]:b.inputs[key].default_value=v
    if emit:b.inputs['Emission Color'].default_value=col
    if micro or grit or noise:
        tc=n.new('ShaderNodeTexCoord');tc.location=(-1090,165)
        if noise:
            big=n.new('ShaderNodeTexNoise');big.location=(-870,320);l(tc.outputs['Object'],big.inputs['Vector']);big.inputs['Scale'].default_value=noise;big.inputs['Detail'].default_value=5;big.inputs['Roughness'].default_value=.66
            ramp=n.new('ShaderNodeValToRGB');ramp.location=(-430,345);l(big.outputs['Fac'],ramp.inputs[0])
            lo,hi=ramp.color_ramp.elements;lo.position=.29;hi.position=.71
            lo.color=tuple(k*.74 for k in col[:3])+(1.,);hi.color=tuple(k*1.1 for k in col[:3])+(1.,)
            l(ramp.outputs[0],b.inputs['Base Color'])
        if micro or grit:
            dust=n.new('ShaderNodeTexNoise');dust.location=(-860,-10);l(tc.outputs['Object'],dust.inputs['Vector']);dust.inputs['Scale'].default_value=micro or 570;dust.inputs['Detail'].default_value=3.8;dust.inputs['Roughness'].default_value=.7
            bump=n.new('ShaderNodeBump');bump.location=(116,-178);l(dust.outputs['Fac'],bump.inputs['Height']);bump.inputs['Strength'].default_value=grit or .18;bump.inputs['Distance'].default_value=.00013 if micro>240 else .00024;l(bump.outputs[0],b.inputs['Normal'])
            rng=n.new('ShaderNodeMapRange');rng.location=(-250,-29);rng.inputs[1].default_value=.25;rng.inputs[2].default_value=.72;rng.inputs[3].default_value=max(.03,rough-.095);rng.inputs[4].default_value=min(1.,rough+.09);l(dust.outputs['Fac'],rng.inputs[0]);l(rng.outputs[0],b.inputs['Roughness'])
    return m
def img(filepath,raw=False):
    im=bpy.data.images.load(str(filepath),check_existing=True)
    if raw:im.colorspace_settings.name='Non-Color'
    return im
def scanned(name,src,tint,rough=.48,strength=.38,amount=.60,sheen=0.,coat=0.,magnitude=.9):
    m=mat(name,tint,rough,coat=coat,sheen=sheen);n=m.node_tree.nodes;l=m.node_tree.links.new;b=n.get('Principled BSDF')
    maps={}
    for i,k in enumerate(['Diffuse','Rough','nor_gl']):
        node=n.new('ShaderNodeTexImage');node.location=(-1060,560-i*380);node.image=img(T/(src+'_'+k+'.jpg'),i>0);node.label=k;maps[k]=node.outputs['Color']
    # Pull scanned chroma toward the chosen dyed finish; keep fibres and pores intact.
    mix=n.new('ShaderNodeMixRGB');mix.location=(-488,470);mix.blend_type='MULTIPLY';mix.inputs[0].default_value=amount
    mix.inputs[1].default_value=tuple(v*magnitude for v in linear(tint)[:3])+(1.,)
    l(maps['Diffuse'],mix.inputs[2]);l(mix.outputs[0],b.inputs['Base Color'])
    rng=n.new('ShaderNodeMapRange');rng.location=(-451,140);rng.inputs[1].default_value=.12;rng.inputs[2].default_value=.85;rng.inputs[3].default_value=max(.08,rough-.17);rng.inputs[4].default_value=min(.99,rough+.12);l(maps['Rough'],rng.inputs[0]);l(rng.outputs['Result'],b.inputs['Roughness'])
    nm=n.new('ShaderNodeNormalMap');nm.location=(-426,-175);l(maps['nor_gl'],nm.inputs['Color']);nm.inputs['Strength'].default_value=strength;l(nm.outputs['Normal'],b.inputs['Normal'])
    return m
def art(name,key,power=0,rough=.58,coat=0):
    m=mat(name,'c5ccc5',rough,coat=coat);n=m.node_tree.nodes;l=m.node_tree.links.new;b=n['Principled BSDF']
    a=n.new('ShaderNodeTexImage');a.image=img(P/(key+'.png'));a.location=(-765,356);a.extension='EXTEND'
    if power:
        b.inputs['Base Color'].default_value=linear('121920');l(a.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=power
        g=n.new('ShaderNodeTexImage');g.image=img(P/'grime.png',True);g.location=(-770,-100)
        v=n.new('ShaderNodeMapRange');v.location=(-195,0);v.inputs[1].default_value=.20;v.inputs[2].default_value=.86;v.inputs[3].default_value=.073;v.inputs[4].default_value=.29;l(g.outputs[0],v.inputs[0]);l(v.outputs[0],b.inputs['Roughness'])
    else:l(a.outputs[0],b.inputs['Base Color'])
    return m
C=None; parent=None
def section(name):
    global C,parent
    parent=None
    if name in bpy.data.collections:C=bpy.data.collections[name]
    else:C=bpy.data.collections.new(name);S.collection.children.link(C)
def put(name,data,loc,rot=None):
    o=bpy.data.objects.new(name,data);C.objects.link(o)
    if parent is not None:o.parent=parent
    o.location=loc
    if rot is None:pass
    elif isinstance(rot,(int,float)):o.rotation_euler[2]=rot
    elif isinstance(rot,Quaternion):o.rotation_mode='QUATERNION';o.rotation_quaternion=rot
    else:o.rotation_euler=rot
    return o
@contextmanager
def group(name,loc=(0,0,0),rot=None):
    global parent
    prev=parent;node=put(name,None,loc,rot);node.empty_display_type='PLAIN_AXES';node.empty_display_size=.045
    parent=node
    try:yield node
    finally:parent=prev
def mesh(name,v,f,m=None,uv=None,smooth=False,perloop=False):
    me=bpy.data.meshes.new(name);me.from_pydata(v,[],f)
    if m:me.materials.append(m)
    if uv is not None:
        layer=me.uv_layers.new(name='Surface').data
        if perloop:vals=[a for xy in uv for a in xy]
        else:vals=[a for face in f for k in face for a in uv[k]]
        layer.foreach_set('uv',vals)
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(f))
    me.update()
    return me
def bevel(o,w,seg=3):
    if w<=0:return o
    b=o.modifiers.new('Machined radii','BEVEL');b.width=w;b.segments=seg;b.limit_method='ANGLE';b.angle_limit=.48;b.harden_normals=True;b.use_clamp_overlap=True
    return o
memo={}
def box(name,loc,d,m,w=0,rot=None,seg=3,grain=None):
    x,y,z=[dd/2 for dd in d];key=('box',tuple(d),m.name) if grain is None else None
    if key in memo:me=memo[key]
    else:
        v=[(-x,-y,-z),(x,-y,-z),(x,y,-z),(-x,y,-z),(-x,-y,z),(x,-y,z),(x,y,z),(-x,y,z)]
        f=[(3,2,1,0),(4,5,6,7),(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7)]
        uv=None
        if grain:
            u,vv=grain[:2];du,dv=(grain[2],grain[3]) if len(grain)>2 else (rr(.0,.91),rr(.0,.91))
            uv=[]
            for i,q in enumerate(f):
                for k in q:
                    a,b,c=v[k]
                    a,b=[(a,b),(a,b),(a,c),(b,c),(-a,c),(-b,c)][i]
                    if u<0:a,b=b,a
                    uv.append((du+a/abs(u),dv+b/vv))
        me=mesh(name,v,f,m,uv,perloop=True)
        if key:memo[key]=me
    return bevel(put(name,me,loc,rot),min(w,x*.99,y*.99,z*.99),seg)
def cyl(name,loc,r,h,m,axis='Z',n=24,w=0,rot=None):
    if rot is None:rot={'Z':None,'X':(0,pi/2,0),'Y':(pi/2,0,0)}[axis]
    key=('cyl',r,h,m.name,n)
    if key not in memo:
        v=[(r*cos(tau*i/n),r*sin(tau*i/n),z) for z in (-h/2,h/2) for i in range(n)]
        f=[(i,(i+1)%n,(i+1)%n+n,i+n) for i in range(n)]+[list(reversed(range(n))),list(range(n,2*n))]
        me=mesh(name,v,f,m,smooth=True);me.polygons[-1].use_smooth=False;me.polygons[-2].use_smooth=False;memo[key]=me
    return bevel(put(name,memo[key],loc,rot),w,2)
def align(a,b):return (V(b)-V(a)).normalized().to_track_quat('Z','Y')
def rod(name,a,b,r,m,n=12,w=0):
    a,b=V(a),V(b)
    if (b-a).length<.000001:return None
    return cyl(name,(a+b)*.5,r,(b-a).length,m,n=n,w=w,rot=align(a,b))
def sphere(name,loc,rad,m,rot=None,n=24,st=14,warp=0,seed=0):
    if isinstance(rad,(int,float)):rad=(rad,)*3
    x,y,z=rad;key=('sphere',tuple(rad),m.name,n,st,warp,seed)
    if key not in memo:
        v=[];uv=[];f=[]
        for j in range(st+1):
            a=pi*j/st
            for i in range(n+1):
                t=tau*i/n
                noise=warp*(sin(t*7+j*.8+seed)*.43+sin(t*13-j*.5)*.13+cos(t*3+j*.9+seed)*.37)*sin(a)
                v.append((x*sin(a)*cos(t)*(1+noise),y*sin(a)*sin(t)*(1+noise),z*cos(a)*(1+noise)))
                uv.append((i/n,1-j/st))
                if j<st and i<n:
                    k=j*(n+1)+i
                    f.append((k,k+n+1,k+n+2,k+1))
        memo[key]=mesh(name,v,f,m,uv,True)
    return put(name,memo[key],loc,rot)
def torus(name,loc,R,r,m,axis='Z',n=36,s=8,rot=None):
    if rot is None:rot={'Z':None,'X':(0,pi/2,0),'Y':(pi/2,0,0)}[axis]
    key=('ring',R,r,m.name,n,s)
    if key not in memo:
        v=[];f=[]
        for i in range(n):
            for j in range(s):
                t=tau*i/n;p=tau*j/s
                v.append(((R+r*cos(p))*cos(t),(R+r*cos(p))*sin(t),r*sin(p)))
                f.append((i*s+j,((i+1)%n)*s+j,((i+1)%n)*s+(j+1)%s,i*s+(j+1)%s))
        memo[key]=mesh(name,v,f,m,smooth=True)
    return put(name,memo[key],loc,rot)
def catmull(pts,sub):
    ps=[V(p) for p in pts]
    if not sub:return ps
    pp=[ps[0]]+ps+[ps[-1]]; result=[]
    for k in range(1,len(pp)-2):
        a,b,c,d=pp[k-1:k+3]
        for j in range(sub):
            t=j/sub
            result.append((2*b+(-a+c)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t*t*t)*.5)
    return result+[ps[-1]]
def sweep(name,pts,r,m,n=9,sub=5,rib=0,ribamp=.10,cap=True):
    # Parallel transport keeps the corrugated conduit cross-section stable in tight bends.
    ps=catmull(pts,sub)
    if rib:
        lens=[0.]
        for i in range(1,len(ps)):lens.append(lens[-1]+(ps[i]-ps[i-1]).length)
        np=max(2,round(lens[-1]/rib*6));ix=0;out=[]
        for j in range(np+1):
            dist=lens[-1]*j/np
            while ix<len(ps)-2 and lens[ix+1]<dist:ix+=1
            out.append(ps[ix].lerp(ps[ix+1],min(1,max(0,(dist-lens[ix])/(lens[ix+1]-lens[ix]+1e-10)))))
        ps=out
    v=[];f=[];u=None
    for k,p in enumerate(ps):
        t=(ps[min(k+1,len(ps)-1)]-ps[max(0,k-1)]).normalized()
        if u is None:u=t.orthogonal().normalized()
        u=(u-u.dot(t)*t).normalized()
        if u.length<.1:u=t.orthogonal().normalized()
        b=t.cross(u).normalized()
        rr0=r[k] if not isinstance(r,(int,float)) else r
        if rib:rr0*=1+ribamp*(cos(k*tau/6)*.76+cos(k*tau/3)*.24)
        for i in range(n):
            a=tau*i/n;v.append(tuple(p+rr0*(cos(a)*u+sin(a)*b)))
            if k:
                q=(k-1)*n+i;z=(k-1)*n+(i+1)%n
                f.append((q,z,z+n,q+n))
    if cap:f.extend([list(reversed(range(n))),list(range(len(v)-n,len(v)))])
    origin=ps[0];v=[(p[0]-origin.x,p[1]-origin.y,p[2]-origin.z) for p in v]
    me=mesh(name,v,f,m,smooth=True)
    if cap:me.polygons[-1].use_smooth=me.polygons[-2].use_smooth=False
    return put(name,me,origin)
def plate(name,loc,d,m,ax='Y',uv=(0,0,1,1),rot=None):
    w,h=d[0]*.5,d[1]*.5
    if rot is None:rot={'Y':(pi/2,0,0),'Z':None,'X':(pi/2,0,pi/2),'-X':(pi/2,0,-pi/2),'-Y':(pi/2,0,pi)}[ax]
    a,b,c,d=uv
    return put(name,mesh(name,[(-w,-h,0),(w,-h,0),(w,h,0),(-w,h,0)],[(0,1,2,3)],m,[(a,b),(c,b),(c,d),(a,d)]),loc,rot)
def label(loc,w,i,ax='Y',rot=None):
    a=(i%4)/4;d=1-(i//4)/8
    return plate('Silk • '+str(i),loc,(w,w*.25),stickers,ax,(a+.001,d-.124,a+.249,d-.001),rot)
def grid(name,loc,nx,ny,func,mat,uvscale=(1.,1.),flip=False):
    v=[];uv=[];f=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u=i/nx;t=j/ny;v.append(tuple(func(u,t)));uv.append((u*uvscale[0],t*uvscale[1]))
            if j<ny and i<nx:
                k=j*(nx+1)+i;face=(k,k+1,k+nx+2,k+nx+1);f.append(face[::-1] if flip else face)
    return put(name,mesh(name,v,f,mat,uv,True),loc)
def screw(loc,r=.004,ax='Y',m=None,slotted=False):
    m=m or steel
    axis={'Y':V((0,-1,0)),'X':V((1,0,0)),'Z':V((0,0,1)),'-X':V((-1,0,0)),'-Y':V((0,1,0))}[ax]
    p=V(loc);pos=p+axis*(r*.28);a=rr(-pi,pi)
    cyl('M • pan-head',pos,r,r*.57,m,ax[-1],12)
    q=axis.to_track_quat('Z','Y')@Quaternion((0,0,1),a)
    pos=p+axis*(r*.57)
    box('Slot',pos,(r*1.41,r*.26,r*.052),void,rot=q)
    if not slotted:box('Cross',pos,(r*.26,r*1.41,r*.054),void,rot=q)
def aim(p,t):return (V(t)-V(p)).to_track_quat('-Z','Y')
def area(name,p,t,size,power,color,sy=None,spread=None):
    data=bpy.data.lights.new(name,'AREA');data.energy=power;data.color=linear(color)[:3]
    if sy:data.shape='RECTANGLE';data.size_y=sy
    else:data.shape='DISK'
    data.size=size
    if spread:data.spread=spread
    return put(name,data,p,aim(p,t))
def point(name,p,pow,c,r=.05):
    m=bpy.data.lights.new(name,'POINT');m.energy=pow;m.color=linear(c)[:3];m.shadow_soft_size=r
    return put(name,m,p)
def cam(name,p,t,lens,focus=0):
    data=bpy.data.cameras.new(name);data.lens=lens;data.sensor_width=36;data.clip_start=.025;data.clip_end=120;data.display_size=.12
    if focus:data.dof.use_dof=True;data.dof.focus_distance=focus;data.dof.aperture_fstop=5.6
    return put(name,data,p,aim(p,t))
def shell(name,profiles,m,steps=7):
    # XY size of each rounded rectangle, extruded along Y. (depth,width,height,radius,z_offset)
    v=[];f=[];N=4*(steps+1)
    for j,(y,w,h,rad,zc) in enumerate(profiles):
        for k,(cx,cz) in enumerate(((1,1),(-1,1),(-1,-1),(1,-1))):
            for i in range(steps+1):
                t=(k+i/steps)*pi/2;v.append((cx*(.5*w-rad)+rad*cos(t),y,zc+cz*(.5*h-rad)+rad*sin(t)))
        if j:
            for k in range(N):
                a=(j-1)*N+k;b=(j-1)*N+(k+1)%N
                f.append((a,a+N,b+N,b))
    return put(name,mesh(name,v,f,m,smooth=True),(0,0,0))
