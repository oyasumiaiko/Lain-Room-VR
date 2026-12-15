"""SHIZUKAWA ward | unit-scale Blender geometry and background-art materials.
Coordinates in metres. Local drawing paper U right, V into facade, Z up.
"""
from pathlib import Path
import bpy,os,sys,json,math,time,random,collections
from math import pi,sin,cos,atan2,hypot,sqrt,tau,radians
from mathutils import Vector,Matrix
from functools import lru_cache
from array import array
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[1]
OUT=ROOT/'district-modules'/'District - Exterior.blend'; REPORT=ROOT/'checks'/'district-exterior'
S=bpy.context.scene; Z=-3.11
t0=time.time()
def progress(msg):
    print('%05.1fs'%(time.time()-t0),msg,flush=True)
    with (REPORT/'progress.log').open('a',encoding='utf8') as f:f.write('%05.1fs %s\n'%(time.time()-t0,msg))
def rgb(hex):
    if not isinstance(hex,str):return tuple(hex)
    return tuple((q/12.92 if q<=.04045 else ((q+.055)/1.055)**2.4) for q in [int(hex[i:i+2],16)/255 for i in (0,2,4)])
def plus(c,s=1):return (*[k*s for k in rgb(c)],1)
def node(tree,kind,x,y,title=None):
    n=tree.nodes.new(kind);n.location=x,y
    if title:n.label=title
    return n
def pl(link,n,*s):
    for k,v in enumerate(s):
        if v is None:continue
        if isinstance(v,bpy.types.NodeSocket):link(v,n.inputs[k])
        else:n.inputs[k].default_value=v
    return n.outputs[0]
def make_group(kind):
    g=bpy.data.node_groups.new('EXT / After rain · '+kind,'ShaderNodeTree')
    l=g.links.new
    N=lambda n,x,y,title=None:node(g,'ShaderNode'+n,x,y,title)
    def mathn(op,*args,x=0,y=0):
        a=N('Math',x,y);a.operation=op
        return pl(l,a,*args)
    def mix(op,t,a,b,x,y,title):
        n=N('MixRGB',x,y,title);n.blend_type=op;return pl(l,n,t,a,b)
    def vec(op,a,b,x,y):
        n=N('VectorMath',x,y);n.operation=op;pl(l,n,a,b)
        return n.outputs[1 if op in ('DOT_PRODUCT','DISTANCE') else 0]
    for k,ty in [('Body','Color'),('Metal','Float'),('Rough','Float'),('Lantern','Color'),('Relief','Float')]:
        g.interface.new_socket(name=k,in_out='INPUT',socket_type='NodeSocket'+ty)
    g.interface.new_socket(name='Surface',in_out='OUTPUT',socket_type='NodeSocketShader')
    mat=node(g,'NodeGroupInput',-1470,850)
    geo=N('NewGeometry',-1500,0);pos=geo.outputs['Position']
    v=vec('MULTIPLY',pos,(.41,.56,3.7) if kind=='wash' else (1.14,1.87,.69),-1270,250)
    a=N('TexNoise',-1040,320,'Gouache drag · world scale')
    l(v,a.inputs['Vector']);a.inputs['Scale'].default_value=.86 if kind=='wash' else .56;a.inputs['Detail'].default_value=3.;a.inputs['Distortion'].default_value=.19
    b=N('TexNoise',-1040,-120,'Mineral grain')
    l(pos,b.inputs['Vector']);b.inputs['Scale'].default_value=72 if kind!='asphalt' else 98;b.inputs['Detail'].default_value=2.
    grain=mathn('MULTIPLY_ADD',b.outputs[0],.43,-.215,x=-810,y=90)
    bias=mathn('ADD',grain,a.outputs[0],x=-620,y=280)
    col=N('ValToRGB',-450,420,'Chromatic troughs rather than grey multiply')
    l(bias,col.inputs[0]);c=col.color_ramp;c.interpolation='EASE'
    c.elements[0].position=.205;c.elements[1].position=.794
    c.elements[0].color=(.44,.51,.61,1) if kind!='asphalt' else (.31,.37,.42,1)
    c.elements[1].color=(1.26,1.21,1.13,1)
    c.elements.new(.505).color=(.91,.91,.93,1)
    body=mix('MULTIPLY',1,mat.outputs['Body'],col.outputs[0],-100,690,'Transparent washes / mottled substrate')
    facing=vec('DOT_PRODUCT',geo.outputs['Normal'],(-.22,-.27,.56),-1180,-550)
    fac=mathn('MULTIPLY_ADD',facing,.84,.84,x=-900,y=-530)
    layer=mix('MULTIPLY',1,body,(.041,.072,.152,1),95,315,'Blue hour underpainting')
    layer=mix('MULTIPLY',1,layer,fac,310,315,'Northwestern reflected sky')
    layer=mix('ADD',1,layer,mat.outputs['Lantern'],510,310,'Practical pigments')
    depth=vec('DISTANCE',pos,(8,-4,0),-1170,-850)
    mist=N('MapRange',-930,-820,'Beyond the commercial street');mist.interpolation_type='SMOOTHERSTEP'
    weight=pl(l,mist,depth,18.,100.,0.,.72)
    layer=mix('MIX',weight,layer,(.039,.058,.107,1),730,320,'Atmospheric recession')
    path=N('LightPath',-150,-830)
    cam=mathn('MAXIMUM',path.outputs['Is Camera Ray'],path.outputs['Is Transmission Ray'],x=100,y=-750)
    allow=mathn('MAXIMUM',cam,path.outputs['Is Glossy Ray'],x=305,y=-744)
    # Large walls are not light sources. Only eye, glass, wet reflection see pigment.
    bs=N('BsdfPrincipled',1090,740)
    wetbody=mix('MULTIPLY',1,body,(.69,.70,.735,1),502,676,'Night-adapted value key')
    l(wetbody,bs.inputs['Base Color']);l(mat.outputs['Metal'],bs.inputs['Metallic'])
    l(layer,bs.inputs['Emission Color']);l(allow,bs.inputs['Emission Strength'])
    rough=mathn('MULTIPLY_ADD',bias,.17,-.078,x=-85,y=-12)
    rough=mathn('ADD',mat.outputs['Rough'],rough,x=143,y=10)
    if kind=='asphalt':
        water=N('MapRange',68,-336,'Shallow pools in aggregate');water.interpolation_type='SMOOTHERSTEP'
        v=pl(l,water,a.outputs[0],.28,.58,.095,.53)
        rough=mathn('ADD',v,grain,x=414,y=8)
        bs.inputs['IOR'].default_value=1.42
        bs.inputs['Coat Weight'].default_value=.25;l(rough,bs.inputs['Coat Roughness'])
    l(rough,bs.inputs['Roughness'])
    relief=N('Bump',751,-40,'Sub-millimetre, not foam');relief.inputs['Distance'].default_value=.0007 if kind=='wash' else .0016
    l(mat.outputs['Relief'],relief.inputs['Strength']);l(b.outputs[0],relief.inputs['Height']);l(relief.outputs['Normal'],bs.inputs['Normal'])
    out=node(g,'NodeGroupOutput',1400,760);l(bs.outputs[0],out.inputs[0])
    return g
M={};AT={};COL={};COUNT=collections.Counter(); LINKS={};NIGHT=[]
def prepare():
    global PROJECT,AT
    assert bpy.app.background and not bpy.data.filepath
    OUT.parent.mkdir(parents=True,exist_ok=True);REPORT.mkdir(parents=True,exist_ok=True);(REPORT/'progress.log').write_text('')
    for o in list(S.objects):bpy.data.objects.remove(o,do_unlink=True)
    for c in list(bpy.data.collections):bpy.data.collections.remove(c)
    for m in list(bpy.data.materials):bpy.data.materials.remove(m)
    bpy.context.preferences.filepaths.save_version=0
    PROJECT=bpy.data.collections.new('DISTRICT_EXTERIOR');S.collection.children.link(PROJECT)
    S.name='Shizukawa · 1998 | Exterior'
    S.unit_settings.system='METRIC';S.unit_settings.length_unit='METERS'
    S.view_settings.view_transform='AgX';S.view_settings.look='AgX - Medium High Contrast';S.view_settings.exposure=.08
    S.render.engine='CYCLES';S.cycles.samples=56;S.cycles.use_denoising=True;S.cycles.max_bounces=6
    S.render.resolution_x=1600;S.render.resolution_y=1000;S.render.resolution_percentage=100
    with bpy.data.libraries.load(str(ROOT/'Lain Room - Painted Background.blend'),link=False) as (old,new):new.worlds=old.worlds
    S.world=next(x for x in new.worlds if x and x.node_tree and len(x.node_tree.nodes)>10)
    for sub in ['01   Crossing / curb cuts','02   Rail and catchments','03   Power and telephone','04   West / entrance','05   East / shopfronts','06   Nakamise / shops','07   Hill apartments','08   North terraces','09   South terraces','10   West backstreet','11   East backstreet','12   Outer ward','13   Railway skyline','14   Street furniture','15   Service equipment','16   Bicycles and vans','17   Planting','18   Shizukawa playlot','19   Signs and notices','20   Practical pools','21   Survey']:
        c=bpy.data.collections.new('EXT  '+sub);COL[int(sub[:2])]=c;PROJECT.children.link(c)
    groups={i:make_group(i) for i in ('wash','asphalt','paving')}
    def m(name,color,rough=.72,metal=.0,relief=.38,lit=0,kind='wash'):
        ma=bpy.data.materials.new('EXT | '+name);M[name]=ma;ma.use_nodes=True;ma.diffuse_color=plus(color);ma.metallic=metal;ma.roughness=rough
        t=ma.node_tree;t.nodes.clear();n=node(t,'ShaderNodeGroup',-280,20);n.node_tree=groups[kind];n.width=245
        n.inputs['Body'].default_value=plus(color);n.inputs['Metal'].default_value=metal;n.inputs['Rough'].default_value=rough
        n.inputs['Relief'].default_value=relief;n.inputs['Lantern'].default_value=plus(color,lit)
        out=node(t,'ShaderNodeOutputMaterial',139,22);t.links.new(n.outputs[0],out.inputs[0])
        if hasattr(ma.cycles,'emission_sampling'):ma.cycles.emission_sampling='NONE'
    # Faded papers and local colors. Pigment wash is shared and scene anchored.
    for k,hex in {
        'plaster':'b7ac98','rice':'d3c8b4','moss':'8b9886','rust':'934f40','tile':'b58371','ochre':'a98665',
        'bluish':'8897a9','pearl':'aab2b6','dust':'8a8985','earth':'756152','stone':'787c79','block':'959184',
        'slate':'4a5565','old':'646566','bark':'4c3a32','timber':'704f38','pine':'966f48','amber':'ba976a',
        'oak':'47342d','dark':'2b2930','shade':'161926','pigeon':'3b424f','slip':'686455','button':'535657',
        'wallink':'43434a','ribbon':'727077','indigo':'343246','roof':'394759','clay':'733f36',
        'felt':'29323c','sea':'395963','blind':'919297','flax':'baaf91','silk':'cec6b6','plum':'5a4551',
        'cloth':'879493','denim':'324760','print':'7692a0','marine':'2a4542','grass':'486044','leaf':'64794f',
        'jade':'2a4540','bud':'82905e','olive':'56683c','bottle':'245653','gloss':'394f50','loam':'55453a',
        'brick':'894f39','brickLight':'ad7254','soil':'2d2420','peach':'ce8268','sand':'a38b6b','umber':'7b5d45',
        'road tar':'22232a','coal':'171820','ash':'9c9d94','lichen':'687355','petal':'a36555','goldleaf':'a08747',
        'rustleaf':'75413d','claret':'76373a','navy':'21344a','leaflet':'c6bc99','peacock':'286969',
        'pad':'c6c3ae','ink':'0f1321','maple':'713631','ivy':'3d5032','topiary':'526552','milk':'b8bfb2',
        'far house':'687081','far shadow':'404751','far panel':'76899a','far ridge':'333a4c','far plaster':'81858a'
    }.items():m(k,hex)
    for k,hex in {'asphalt':'434956','resurfaced':'343945','drive':'52535d'}.items():m(k,hex,.42,.04,.85,0,'asphalt')
    for k,hex in {'walk':'827f7b','walkB':'8a877b','walkC':'7e7c7a','walkD':'78787b','walkE':'858281','kerb':'92928e','gully':'66676a','seam':'515055','white line':'d3cbb5','safety':'d29b45','repair':'68686f','aggregate':'868378','brick road':'8e6657','brick walk':'805548'}.items():m(k,hex,.54,0,.6,0,'paving')
    for k,hex,rough,metal in [
        ('tire','171a20',.7,0),('black','181c25',.41,.17),('lead','2e343f',.38,.32),('iron','555b5f',.43,.62),
        ('wire','121620',.46,.16),('zinc','899095',.36,.56),('nickel','a8a9a0',.29,.72),('chrome','bcc8cb',.21,.89),
        ('mirror','a4abb2',.048,1),('brass','ad8752',.35,.55),('copper','915846',.5,.46),('aluminium','b9b6a6',.41,.53),
        ('oxide','5b4c46',.62,.32),('porcelain','c1caba',.24,0),('iron green','47736b',.44,.29),
        ('brown steel','533e39',.35,.31),('carmine','a12e31',.34,.24),('blue','396486',.35,.3),
        ('celadon','9bb6ae',.36,.43),('enamel','d5d2c1',.32,.23),('ivory','c7bdab',.41,.08),
        ('yellow','d79632',.37,.10),('orange','b54b23',.35,.29),('poppy','be4032',.36,.19),
        ('black glass','1d2637',.15,.19),('smoke','2d3951',.21,.35),('dark glass','253449',.19,.37),
        ('glass','38495f',.19,.23),('cool glass','4b6572',.23,.18),('rain','353e4f',.135,.037),('clear','667078',.18,.35),
        ('burnt','733531',.26,.21),('faded','5c7785',.27,.21),('tin','556778',.38,.3),('teal','396e71',.29,.27)
    ]:m(k,hex,rough,metal,.13)
    for k,hex,lit in [
        ('fluoro','c2eced',3.4),('street lamp','f9dbad',4.1),('mercury','a4cee2',4.5),('tube','eef3d5',3.65),
        ('red led','ec5837',1.95),('blue led','91d1d9',1.35),('orange led','ed8f43',2.6),('green led','5cba87',1.3),
        ('paper lamp','e38345',1.07),('vender','c9e0d9',1.15),('kitchen','f6d598',.63),('cherry','cb6849',.36),
        ('sake','c79868',.49),('amber glass','dcc18f',.23),('pool','97acb8',.21),('flat','b3c6c6',.35),
        ('television','759fc8',.37),('cool dim','6d8093',.09),('rosy','b88568',.31),('night','5a6483',.09),
        ('chalk','efedd8',.073),('face','ecddb3',.72),('cream led','fff6ce',1.45),('far glow','bd9f7a',.27),
        ('far pane','80a0af',.15),('reflector','ea823f',.23),('white car','d9ddc7',.065)
    ]:m(k,hex,.31,.04,.065,lit)
    ma=bpy.data.materials.new('EXT | Rain glass • faint shop reflections');M['glazing']=ma
    ma.use_nodes=True;ma.diffuse_color=(.36,.45,.58,.08);t=ma.node_tree;t.nodes.clear()
    clear=node(t,'ShaderNodeBsdfTransparent',-366,120)
    pane=node(t,'ShaderNodeBsdfPrincipled',-368,-75)
    pane.inputs['Base Color'].default_value=(.485,.609,.71,1);pane.inputs['Metallic'].default_value=1.;pane.inputs['Roughness'].default_value=.114
    fres=node(t,'ShaderNodeFresnel',-417,319);fres.inputs['IOR'].default_value=1.386
    mix=node(t,'ShaderNodeMixShader',0,150);t.links.new(fres.outputs[0],mix.inputs[0]);t.links.new(clear.outputs[0],mix.inputs[1]);t.links.new(pane.outputs[0],mix.inputs[2])
    out=node(t,'ShaderNodeOutputMaterial',250,159);t.links.new(mix.outputs[0],out.inputs[0])
    AT.update(json.loads((HERE/'letterpress.json').read_text()))
    img=bpy.data.images.load(str(HERE/'letterpress.png'));img.name='EXT | Original enamel lettering · Shizukawa';img.pack()
    for name,glow in [('print ink',.074),('sign ink',.34),('can ink',.78),('lit ink',1.23)]:
        ma=bpy.data.materials.new('EXT | '+name);M[name]=ma;ma.use_nodes=True;ma.diffuse_color=plus('b4b496')
        t=ma.node_tree;t.nodes.clear();n=node(t,'ShaderNodeTexImage',-440,0);n.image=img;n.interpolation='Linear';n.extension='EXTEND'
        b=node(t,'ShaderNodeBsdfPrincipled',-60,5);t.links.new(n.outputs[0],b.inputs['Base Color']);t.links.new(n.outputs[0],b.inputs['Emission Color']);b.inputs['Emission Strength'].default_value=glow;b.inputs['Roughness'].default_value=.42
        a=node(t,'ShaderNodeOutputMaterial',265,20);t.links.new(b.outputs[0],a.inputs[0])
        if hasattr(ma.cycles,'emission_sampling'):ma.cycles.emission_sampling='NONE'
    progress('Painted world and %d media'%len(M))
@lru_cache(50)
def circle(n):return [(cos(tau*i/n),sin(tau*i/n)) for i in range(n)]
def basis(v):
    a=Vector(v).normalized()
    u=Vector((0,0,1)) if abs(a.z)<.97 else Vector((1,0,0))
    u=(u-u.dot(a)*a).normalized();return u,a.cross(u),a
def spread(a,b,n):return [a+i*(b-a)/(n-1) for i in range(n)] if n>1 else [(a+b)/2]
def rz(a,x,y):return x*cos(a)-y*sin(a),y*cos(a)+x*sin(a)
def pos(o,a,p):
    x,y=rz(a,p[0],p[1]);return o[0]+x,o[1]+y,o[2]+p[2]
def gl(c):return (c[0],c[1],c[2]+Z)
def light(label,p,t,color,power,r=.5,sy=None,kind='AREA'):
    d=bpy.data.lights.new('EXT / '+label,kind);d.energy=power;d.color=rgb(color)
    if kind=='AREA':
        d.shape='RECTANGLE' if sy else 'DISK';d.size=r
        if sy:d.size_y=sy
    elif kind in ('POINT','SPOT'):d.shadow_soft_size=r
    o=bpy.data.objects.new(d.name,d);o.location=gl(p)
    if t:o.rotation_euler=(Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_euler()
    COL[20].objects.link(o);NIGHT.append((o.name,p,power));return o
def place(it,p,angle=0,scale=1):
    obj=LINKS[it].copy();obj.location=gl(p);obj.rotation_euler[2]=angle
    obj.scale=(scale,)*3 if isinstance(scale,(float,int)) else scale
    next(iter(LINKS[it].users_collection)).objects.link(obj);COUNT['instances']+=1
    return obj
class Batch:
    """A module is editable independently. Objects sharing dies (cars, bikes etc.) reuse mesh data."""
    def __init__(s,col,name,o=(0,0,0),a=0):
        s.col=col;s.name=name;s.o=o;s.a=a;s.v=[];s.f=[];s.m=[];s.mats={};s.uv=[];s.soft=[]
    def world(s,p):return pos(s.o,s.a,p)
    def child(s,col,name,p,a=0):return Batch(col,name,s.world(p),s.a+a)
    def light(s,label,p,t,color,power,r=.5,sy=None,kind='AREA'):
        return light(label,s.world(p),s.world(t) if t else None,color,power,r,sy,kind)
    def done(s,bevel=0,reuse=None):
        if not s.f:return
        mesh=bpy.data.meshes.new('EXT  '+s.name)
        mesh.from_pydata(s.v,[],s.f)
        for m in s.mats:mesh.materials.append(M[m])
        mesh.polygons.foreach_set('material_index',array('i',s.m))
        if s.soft:
            for j in s.soft:mesh.polygons[j].use_smooth=True
        if s.uv:
            uv=mesh.uv_layers.new(name='Letterpress')
            for j,vals in s.uv:
                k=mesh.polygons[j].loop_start
                for n,coord in enumerate(vals):uv.data[k+n].uv=coord
        ob=bpy.data.objects.new(mesh.name,mesh);ob.location=gl(s.o);ob.rotation_euler[2]=s.a
        COL[s.col].objects.link(ob)
        if bevel:
            mod=ob.modifiers.new('Small worn highlights','BEVEL');mod.width=bevel;mod.segments=2;mod.limit_method='ANGLE';mod.angle_limit=.72;mod.harden_normals=True
        if reuse:LINKS[reuse]=ob
        COUNT['modules']+=1;COUNT['mesh faces']+=len(s.f);COUNT['mesh points']+=len(s.v)
        return ob
    def material(s,m,n=1):s.m.extend([s.mats.setdefault(m,len(s.mats))]*n)
    def poly(s,pts,m,key=None,uv=None):
        j=len(s.v);s.v.extend(pts);s.f.append(tuple(range(j,j+len(pts))));s.material(m)
        if key:
            x,y,X,Y=AT[key]
            s.uv.append((len(s.f)-1,[(x+u*(X-x),y+v*(Y-y)) for u,v in (uv or [(0,0),(1,0),(1,1),(0,1)])]))
    def oct(s,pts,m):
        j=len(s.v);s.v.extend(pts);s.f.extend([(j+3,j+2,j+1,j),(j+4,j+5,j+6,j+7),(j,j+1,j+5,j+4),(j+1,j+2,j+6,j+5),(j+2,j+3,j+7,j+6),(j+3,j,j+4,j+7)]);s.material(m,6)
    def box(s,c,dim,m):
        x,y,z=c;a,b,d=dim;a*=.5;b*=.5;d*=.5
        s.oct([(x-a,y-b,z-d),(x+a,y-b,z-d),(x+a,y+b,z-d),(x-a,y+b,z-d),(x-a,y-b,z+d),(x+a,y-b,z+d),(x+a,y+b,z+d),(x-a,y+b,z+d)],m)
    def slab(s,x0,x1,y0,y1,z,th,m):s.box(((x0+x1)*.5,(y0+y1)*.5,z-th*.5),(x1-x0,y1-y0,th),m)
    def tilt(s,c,dim,m,ax=0,ay=0,az=0):
        from mathutils import Euler
        mat=Euler((ax,ay,az),'XYZ').to_matrix();o=Vector(c)
        a,b,h=[k*.5 for k in dim]
        s.oct([tuple(o+mat@Vector((x,y,z))) for z in (-h,h) for x,y in [(-a,-b),(a,-b),(a,b),(-a,b)]],m)
    def sign(s,c,w,h,key,m='print ink',angle=0):
        x,y,z=c;u=w*.5*cos(angle);v=w*.5*sin(angle);h*=.5
        s.poly([(x-u,y-v,z-h),(x+u,y+v,z-h),(x+u,y+v,z+h),(x-u,y-v,z+h)],m,key)
    def frame(s,c,w,h,bar,depth,m):
        x,y,z=c
        for e in (-1,1):
            s.box((x+e*(w-bar)*.5,y,z),(bar,depth,h-2*bar),m)
            s.box((x,y,z+e*(h-bar)*.5),(w,depth,bar),m)
    def beam(s,a,b,w,d,m,roll=0):
        a,b=Vector(a),Vector(b);u,v,t=basis(b-a)
        if roll:u,v=u*cos(roll)+v*sin(roll),v*cos(roll)-u*sin(roll)
        u*=w*.5;v*=d*.5;s.oct([tuple(k+i*u+j*v) for k in (a,b) for i,j in [(-1,-1),(1,-1),(1,1),(-1,1)]],m)
    def rod(s,a,b,r,m,n=9,r2=None,smooth=True):
        a,b=Vector(a),Vector(b);u,v,t=basis(b-a)
        if (b-a).length<1e-6:return
        ov=[u*h+v*k for h,k in circle(n)]
        off=len(s.v);q=len(s.f)
        s.v.extend([tuple(a+p*r) for p in ov]);r2=r if r2 is None else r2
        s.v.extend([tuple(b+p*r2) for p in ov])
        s.f.extend([(off+i,off+(i+1)%n,off+n+(i+1)%n,off+n+i) for i in range(n)])
        s.f.extend([tuple(range(off+n-1,off-1,-1)),tuple(range(off+n,off+2*n))])
        s.material(m,n+2)
        if smooth:s.soft.extend(range(q,q+n))
    def pipe(s,pts,r,m,n=6,closed=False,rend=None,smooth=True):
        ps=[Vector(p) for p in pts];N=len(ps);st=len(s.v);q=len(s.f);last=None
        for i,p in enumerate(ps):
            tangent=(ps[(i+1)%N if closed else min(i+1,N-1)]-ps[(i-1)%N if closed else max(0,i-1)]).normalized()
            if last is None:u,v,_=basis(tangent)
            else:
                u=(last-last.dot(tangent)*tangent).normalized();v=tangent.cross(u)
            last=u;sz=r if rend is None else (r+(rend-r)*i/(N-1))
            s.v.extend([tuple(p+sz*(co*u+si*v)) for co,si in circle(n)])
        for i in range(N if closed else N-1):
            j=st+i*n;k=st+((i+1)%N)*n
            s.f.extend([(j+a,j+(a+1)%n,k+(a+1)%n,k+a) for a in range(n)])
        w=(N if closed else N-1)*n;s.material(m,w)
        if smooth:s.soft.extend(range(q,q+w))
        if not closed:
            s.f.extend([tuple(range(st+n-1,st-1,-1)),tuple(range(st+(N-1)*n,st+N*n))]);s.material(m,2)
    def ring(s,c,axis,r,t,m,n=24,k=6,start=0,end=tau):
        u,v,a=basis(axis);closed=abs(end-start-tau)<1.e-4
        s.pipe([Vector(c)+r*(cos(p)*u+sin(p)*v) for p in spread(start,end,n+1)[:n if closed else n+1]],t,m,k,closed)
    def ell(s,c,scale,m,n=10,b=6,randomize=None):
        st=len(s.v);q=len(s.f);x,y,z=c
        for k in range(1,b):
            th=pi*(k/b-.5);d=cos(th)
            for a,h in circle(n):
                f=randomize.uniform(.83,1.22) if randomize else 1
                s.v.append((x+scale[0]*d*a*f,y+scale[1]*d*h*f,z+scale[2]*sin(th)*f))
        i0=len(s.v);s.v.extend([(x,y,z-scale[2]),(x,y,z+scale[2])])
        for j in range(b-2):
            k=st+j*n
            for i in range(n):s.f.append((k+i,k+(i+1)%n,k+n+(i+1)%n,k+n+i))
        en=st+(b-2)*n
        s.f.extend([(st+(i+1)%n,st+i,i0) for i in range(n)])
        s.f.extend([(en+i,en+(i+1)%n,i0+1) for i in range(n)])
        s.material(m,b*n)
        if not randomize:s.soft.extend(range(q,q+b*n))
    def sweep(s,a,b,r,m,sag=.23,count=13,drift=.03,n=5):
        l=Vector(a);v=Vector(b)-l
        s.pipe([tuple(l+v*q+Vector((drift*sin(q*pi),.25*drift*sin(q*pi),-4*sag*q*(1-q)))) for q in spread(0,1,count)],r,m,n)
