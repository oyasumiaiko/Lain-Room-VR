"""Layer 09: ink-weight mechanical manifolds. No image inputs.

A small number of continuously routed silhouettes do the framing. Each tube
has a transport frame, separate hard fittings and selectively authored rim
ribbons; the viewer can walk around the geometry rather than through cards.
"""
import math
from bisect import bisect_right
from mathutils import Vector as V
from mathutils.bvhtree import BVHTree
from math import sin,cos,pi,tau,sqrt,atan2

ROOT_LIMITS=(-2.06,2.06,-2.44,2.44,2.54)
WALK_WIDTH=.44

def _interpolate(a,b,t):
    return a+(b-a)*t

def _profile(values,t):
    for (p,a),(q,b) in zip(values,values[1:]):
        if t<=q:
            s=max(0.,min(1.,(t-p)/(q-p)));s=s*s*(3-2*s)
            return _interpolate(a,b,s)
    return values[-1][1]

def _arc(h,points,n,radii,ribs=None,floor=False):
    raw=h.catmull(points,24)
    arc=[0.]
    for a,b in zip(raw,raw[1:]):arc.append(arc[-1]+(b-a).length)
    ps=[];rf=[];L=arc[-1]
    for i in range(n+1):
        t=i/n;s=min(L,t*L);j=min(len(arc)-2,max(0,bisect_right(arc,s)-1))
        p=raw[j].lerp(raw[j+1],(s-arc[j])/max(1e-9,arc[j+1]-arc[j]))
        r=_profile(radii,t)
        if ribs and ribs[0]<t<ribs[1]:
            k=(t-ribs[0])/(ribs[1]-ribs[0]);e=min(1,12*k,12*(1-k))
            r*=1+e*ribs[3]*(.62*cos(tau*k*ribs[2])+.38*cos(2*tau*k*ribs[2]))
        if floor:p.z=max(p.z,r+.00146)
        ps.append(p);rf.append(r)
    frames=[];u=None
    for i,p in enumerate(ps):
        s=max(0,i-1);e=min(i+1,len(ps)-1)
        v=(ps[e]-ps[s]).normalized()
        if u is None:u=v.orthogonal().normalized()
        else:u=(u-v*u.dot(v)).normalized()
        w=v.cross(u).normalized()
        frames.append((p,u,w,v,rf[i]))
    return frames,L

def _strip(h,name,frames,mat,angular=24,oval=1.,cap=True):
    ver=[];faces=[];uv=[]
    for i,(p,u,w,t,r) in enumerate(frames):
        for k in range(angular):
            a=tau*k/angular
            ver.append(p+r*(cos(a)*u+oval*sin(a)*w))
            uv.append((k/angular,i/max(1,len(frames)-1)))
    for i in range(len(frames)-1):
        for k in range(angular):
            a=i*angular+k;b=i*angular+(k+1)%angular
            faces.append((a,b,b+angular,a+angular))
    if cap:faces.extend([tuple(range(angular-1,-1,-1)),tuple(range(len(ver)-angular,len(ver)))])
    g=h.mesh(name,ver,faces,mat,uv,smooth=True)
    if cap:
        g.polygons[-1].use_smooth=False;g.polygons[-2].use_smooth=False
    return h.put(name,g,(0,0,0))

def _rim(h,name,frames,sections,material,offset=0.):
    """Short authored paint marks lie on the curved skin, not in view space."""
    view=V((-.27,-2.16,1.55))
    out=[];faces=[]
    for lo,hi,width,spin in sections:
        base=len(out);count=0
        for j in range(round(lo*(len(frames)-1)),round(hi*(len(frames)-1))+1):
            p,u,w,t,r=frames[j]
            k=max(0,min(1,(j/(len(frames)-1)-lo)/max(.001,hi-lo)))
            f=max(.04,sin(pi*k)**.56)
            v=(view-p).normalized()
            a=atan2(v.dot(w),v.dot(u))+spin+.075*sin(4*k)
            r0=r+.00125+offset
            for side in (-1,1):
                b=a+side*width*f
                out.append(p+r0*(cos(b)*u+sin(b)*w))
            if count:
                a0=base+2*(count-1)
                faces.append((a0,a0+1,a0+3,a0+2))
            count+=1
    if out:return h.put(name,h.mesh(name,out,faces,material,smooth=True),(0,0,0))

def _annulus(h,name,p,axis,profile,mat,N=24):
    axis=V(axis).normalized();p=V(p)
    u=axis.orthogonal().normalized();w=axis.cross(u).normalized()
    n=len(profile);verts=[];faces=[]
    for z,r in profile:
        verts.extend(p+z*axis+r*(cos(tau*k/N)*u+sin(tau*k/N)*w) for k in range(N))
    for row in range(n):
        nxt=(row+1)%n
        for k in range(N):
            a=(k+1)%N
            faces.append((row*N+k,row*N+a,nxt*N+a,nxt*N+k))
    return h.put(name,h.mesh(name,verts,faces,mat,smooth=False),(0,0,0))

def apply(c):
    h=c.h
    c.use("Cable silhouettes | pressure trunk and ink edges")
    # Materials are provided centrally with independent light-/shadow-plane families.
    m=lambda name: c.mat(name)
    ink=m('ink'); graphite=m('steel_dark'); navy=m('navy')
    metal=m('steel'); silver=m('steel_hi'); soot=m('hardblack')
    rubber=m('rubber'); oxide=m('rust')
    accent=c.paint('broken edge on heavy rubber',('142b41','315775','7491a9','c0d5da'),paper=.11,shift=.24)
    orange=m('amber_led'); red=m('red_led')
    all_routes=[]
    def mouth(name,p,d,r,host=metal):
        axis=V(d).normalized()
        _annulus(h,name+" | bolted shoulder",p,d,
            [(-.006,r*.77),(-.006,r*1.18),(.012,r*1.24),(.026,r*1.15),(.028,r*.77)],host,12)
        _annulus(h,name+" | dark compressed gasket",p,d,
            [(.024,r*.71),(.024,r*1.01),(.034,r*1.01),(.04,r*.89),(.04,r*.71)],soot,20)
        _annulus(h,name+" | split sleeve",p,d,
            [(.034,r*.73),(.034,r*1.031),(.048,r*1.08),(.061,r*1.04),(.061,r*.73)],navy,16)
        u=axis.orthogonal().normalized();w=axis.cross(u).normalized();p=V(p)
        for k in range(4):
            a=pi/4+k*pi/2
            q=p+.015*axis+r*1.115*(cos(a)*u+sin(a)*w)
            h.rod(name+" | saddle bolt",q,q+.006*axis,min(.009,r*.102),silver,6,.0007)
    def tube(name,points,profile,mat,n=188,angular=24,ribs=None,bands=(),rims=(),floor=False):
        frames,L=_arc(h,points,n,profile,ribs,floor)
        ob=_strip(h,name,frames,mat,angular)
        # Named junction zones use real raised hoop geometry, not a tiled whole hose.
        for i,t in enumerate(bands):
            p,u,w,a,r=frames[min(n,max(1,round(n*t)))]
            d=.016+.036*r
            thickness=.004+min(.010,r*.07)
            _annulus(h,name+" | join %02d"%(i+1),p,a,
                [(-d/2,r-.002),(-d/2,r+thickness*.74),(-d*.12,r+thickness),
                 (d*.38,r+thickness),(d/2,r+thickness*.70),(d/2,r-.002)],metal if i%3==0 else soot,20)
        if rims:_rim(h,name+" | broken blue paint edge",frames,rims,accent)
        all_routes.append((ob,frames,L))
        return ob

    # From doorway this is a single broad projecting C, sliced by two pale strokes.
    a0=(-.503,-.437,2.537); a1=(-1.994,-1.270,1.128)
    mouth('A | ceiling cast inlet',a0,(0,0,-1),.098)
    mouth('A | copper wall return',a1,(1,0,0),.082)
    tube('A • massive west sweep',
        [a0,(-.503,-.437,2.397),(-.554,-.458,2.225),(-.684,-.504,2.019),
         (-.875,-.591,1.801),(-1.112,-.711,1.567),(-1.385,-.901,1.342),
         (-1.647,-1.106,1.189),(-1.822,-1.251,1.138),(-1.902,-1.270,1.128),a1],
        [(0,.093),(.2,.111),(.47,.1205),(.70,.109),(1,.077)],navy,
        n=198,bands=(.106,.356,.529,.722,.919),
        rims=((.23,.397,.082,-.5),(.425,.525,.068,-.54),(.54,.594,.042,-.63)))
    # Two thread-thin witness runs, deliberately separated rather than tangled
    # across the silhouette of the cooler's aperture.
    tube('A.1 • sewn control line up west wall',
       [(-1.994,-1.496,.52),(-1.914,-1.496,.52),(-1.880,-1.514,.81),
         (-1.89,-1.491,1.175),(-1.85,-1.320,1.481),(-1.768,-.942,1.686),(-1.662,-.792,1.946),
         (-1.622,-.685,2.28),(-1.602,-.633,2.43),(-1.602,-.633,2.537)],
        [(0,.014),(.45,.0093),(1,.0145)],ink,n=163,angular=12)
    mouth('A.1 | narrow cap in west plate',(-1.994,-1.496,.52),(1,0,0),.020,graphite)
    mouth('A.1 | independent overhead lock',(-1.602,-.633,2.537),(0,0,-1),.018,graphite)

    # Far-side S, curved in three dimensions, crosses behind rather than directly
    # over the standing view. Right lower seal coordinates are agreed with machinery.
    b0=(1.250,.044,2.537); b1=(1.680,1.770,.655)
    mouth('B | cable saddle overhead',b0,(0,0,-1),.086)
    mouth('B | sideways rack upper deck',b1,(0,0,1),.063)
    tube('B • rear S / ribbed lower return',
       [b0,(1.25,.044,2.410),(1.244,.108,2.265),(1.181,.310,2.084),
        (1.158,.597,1.943),(1.256,.880,1.813),(1.485,1.185,1.665),
        (1.703,1.499,1.436),(1.728,1.708,1.218),(1.682,1.764,1.019),
        (1.680,1.770,.814),b1],
       [(0,.078),(.25,.093),(.51,.085),(.75,.073),(1,.060)],graphite,n=256,
       ribs=(.32,.52,13,.077),bands=(.091,.345,.505,.689,.895),
       rims=((.252,.329,.061,-.42),(.518,.592,.058,-.38)))

    p0=(-.66,1.36,1.05); p1=(-1.046,1.715,2.538)
    mouth('C | H-02 top locator',p0,(0,0,1),.070)
    mouth('C | H-02 overhead transfer',p1,(0,0,-1),.077)
    tube('C • cooler riser / banded pressure jacket',
        [p0,(-.66,1.36,1.21),(-.658,1.381,1.422),(-.652,1.432,1.661),
         (-.743,1.532,1.889),(-.957,1.651,2.076),(-1.049,1.711,2.249),
         (-1.046,1.715,2.396),p1],
        [(0,.066),(.28,.064),(.63,.080),(1,.073)],navy,n=240,ribs=(.12,.285,9,.11),
        bands=(.142,.369,.578,.875),rims=((.31,.44,.047,-.47),(.62,.681,.062,-.55)))

    # Opposite bay cable, heavier in the foreground and physically sleeved.
    d0=(1.056,-.598,2.537);d1=(2.053,-.278,.889)
    mouth('D | iris of close hanging duct',d0,(0,0,-1),.119)
    mouth('D | east panel coupling',d1,(-1,0,0),.098)
    tube('D • foreground east / swollen sleeve',
        [d0,(1.056,-.598,2.416),(1.035,-.583,2.208),(1.035,-.555,1.993),
         (1.057,-.497,1.781),(1.149,-.407,1.496),(1.285,-.340,1.270),
         (1.436,-.300,1.081),(1.601,-.278,.946),(1.777,-.278,.902),
         (1.923,-.278,.892),(2.000,-.278,.889),d1],
        [(0,.111),(.30,.130),(.56,.126),(.76,.112),(1,.091)],navy,n=218,
        ribs=(.07,.29,7,.039),bands=(.145,.332,.541,.728,.925),
        rims=((.318,.444,.061,.60),(.452,.503,.068,.61),(.557,.589,.034,.56)))
    # Sparse high wires soften the negative space without drawing a cage over it.
    for i in range(3):
        s=i*.061
        a=(-1.792,1.581+s,2.539);b=(.731+s,1.498+s,2.539)
        mouth('Back bay | overhead strain boss',a,(0,0,-1),.0205,graphite)
        mouth('Back bay | small ceiling eye',b,(0,0,-1),.017,graphite)
        tube('Back bay • separate thin drape %d'%(i+1),
            [a,(a[0],a[1],2.449),(-1.490,1.447+s,2.317),(-.931,1.245+s,2.253+i*.013),
             (-.382,1.229+s,2.207+i*.017),(.217,1.280+s,2.267),(.595+s,1.416+s,2.397),
             (b[0],b[1],2.464),b],
             [(0,.015),(.65,.0093),(1,.012)],navy if i==0 else ink,n=123,angular=10)

    # Low distribution is a cast stool, based on #28's branching puck shape.
    c.use("Floor distribution | fan-out plate and routed leads")
    hx,hy=-.854,-.531
    with h.group('FP-9 | floor signal distributor',(hx,hy,0)):
        h.box('Floor unit | rubber quiet pads',(0,0,.012),(.282,.172,.024),rubber,.007)
        h.cyl('Floor unit | low cast pan',(0,0,.050),.163,.073,graphite,n=10,w=.009)
        h.cyl('Floor unit | terraced dark cap',(0,0,.099),.155,.028,ink,n=10,w=.004)
        h.box('Floor unit | blue enamel wedge',(-.017,-.009,.116),(.176,.125,.017),navy,.004)
        h.box('Floor unit | inset voice glass',(.007,-.045,.127),(.093,.036,.006),soot,.002)
        h.box('Floor unit | single amber line',(-.013,-.045,.131),(.046,.008,.0035),orange,.0017)
        h.cyl('Floor unit | state red',(.044,-.047,.133),.0051,.0029,red,n=10,w=.0008)
        for j in range(4):
            a=tau*j/4+pi/4
            h.cyl('Floor unit | rivet',(.124*cos(a),.124*sin(a),.115),.0043,.006,metal,n=8,w=.001)
        # The straight jack bars are recessed against the lozenge housing.
        h.box('Floor unit | machined north side',(0,.143,.059),(.175,.032,.061),metal,.005)
        h.box('Floor unit | black south jack strip',(0,-.142,.058),(.197,.030,.055),graphite,.004)

    A=(-1.230,.650,.185);B=(hx-.009,hy+.159,.061)
    mouth('P | H-02 front lower keyed gland',A,(0,-1,0),.042)
    mouth('P | floor distributor north socket',B,(0,1,0),.037)
    tube('P • low service run to floor divider',
        [A,(-1.230,.520,.185),(-1.228,.410,.153),(-1.189,.303,.112),(-1.074,.218,.071),
         (-.979,.130,.039),(-.907,.025,.036),(-.865,-.091,.034),(-.860,-.201,.039),
         (B[0],B[1]+.080,.057),B],
        [(0,.039),(.56,.0305),(1,.033)],navy,n=151,angular=18,bands=(.20,.673),
        rims=((.46,.62,.065,-.45),),floor=True)

    branches=[
       ('South thick rubber conduit',.035,-.058,(-2.045,-1.740,.215),(1,0,0),
          [(-.963,-.899,.049),(-1.102,-1.028,.036),(-1.341,-1.035,.037),
          (-1.570,-1.139,.041),(-1.700,-1.409,.073),(-1.819,-1.652,.164),(-1.949,-1.740,.215)],navy),
       ('Side medium test lead',.018,.025,(-1.994,-1.478,.305),(1,0,0),
          [(-.839,-.850,.022),(-.910,-1.043,.020),(-1.116,-1.163,.020),
           (-1.338,-1.196,.037),(-1.484,-1.221,.092),(-1.671,-1.253,.153),(-1.830,-1.393,.239),(-1.918,-1.478,.305)],graphite),
       ('Grounded reserve / dull red',.0095,.071,(-.737,-1.383,.012),(0,1,0),
          [(-.772,-.820,.018),(-.754,-.952,.012),(-.729,-1.080,.012),
           (-.714,-1.186,.012),(-.733,-1.295,.012),(-.737,-1.351,.012)],oxide)]
    for i,(name,r,xx,dest,axis,mid,material) in enumerate(branches):
        st=(hx+xx,hy-.158,.059)
        mouth('Divider | outgoing station %d'%(i+1),st,(0,-1,0),r*1.085,graphite)
        if i<2:mouth('West skirt | actual bulkhead %d'%(i+1),dest,axis,r*1.19,graphite)
        else:
            v=V(dest);t=V((0,-1,0))
            h.rod('Service plug | detached body resting on floor',v,v+.042*t,.0112,graphite,12,.002)
            h.rod('Service plug | expose knurled locking bead',v+.041*t,v+.056*t,.0097,metal,12,.0012)
        lead=[st,(st[0],st[1]-.064,.059),*mid,dest]
        tube(name,lead,[(0,r),(1,r)],material,n=184,angular=14 if i==0 else 10,
             bands=(.742,) if i==0 else (),floor=True)

    # Raised wall box if the viewer looks away from the composed frame.
    h.box('West intake | vertical painted channel',(-2.027,-1.425,1.090),(.066,.452,1.747),graphite,.010)
    h.box('West intake | stepped top face',(-1.979,-1.400,1.142),(.052,.325,.139),navy,.006)
    for z in (.47,1.37,1.73):
        h.box('West intake | ground anchor cuff',(-2.024,-1.425,z),(.076,.48,.036),ink,.004)
    # Anchors under the oldest optical front clip, physically on the wall rather than a chart.
    for y in (-1.285,-1.416,-1.547):
        h.cyl('West return • narrow watch diode',(-1.952,y,1.172),.0074,.0039,orange,'X',14,.0006)

    # Painted floor bounce is deliberately interrupted by the joints and
    # low foreground machinery. The strips are flat pigment on world-space
    # boards, never light-emitting overlays facing the camera.
    c.use("Floor ink | broken reflections")
    stain=c.paint('varnish strokes at phosphor pools',('101b30','24364d','415975','6f8395'),paper=.135,shift=.14,brush=(5.,.66,.56))
    muted=c.paint('varnish strokes around the pressure distributor',('0d1c2d','29374a','44596a','697784'),paper=.15,shift=.23,brush=(4.,.68,.68))
    for i,(x,y,l,w,a) in enumerate([(-.449,-.522,.24,.027,.11),(-.463,-.690,.101,.014,.03),
        (-.887,-.322,.173,.010,.20),(-.741,-.671,.214,.024,-.088),
        (.372,.579,.318,.042,.031),(.407,.770,.106,.017,.014),
        (.449,.734,.189,.018,-.018),(.934,.339,.256,.026,-.147),
        (.947,.493,.133,.013,-.155),(-.396,1.079,.191,.019,.08)]):
        t=V((sin(a),cos(a),0));v=V((cos(a),-sin(a),0))
        p=V((x,y,.00257+i*.00001))
        outline=[(0.,-.5),(.15,-1),(.64,-.90),(1.,-.21),(.77,.24),(.36,1),(.09,.51)]
        vs=[p+t*(u*l)+v*(vv*w*.5) for u,vv in outline]
        h.put('Painted light / broken floorboard trace',h.mesh('Bevel-free varnish stroke',vs,[tuple(reversed(range(len(vs))))],stain if i in (0,4,5,6,7) else muted),(0,0,0))

    # Proof guard for the four pipes which define the walk band. Junction mounts
    # at the actual walls/ceiling are deliberately fused a few millimetres.
    closest=20.;bad=[]
    for obj,seq,L in all_routes:
        for p,_,_,t,r in seq:
            ratio=max(0.,min(1.,(p.y+2.15)/2.75));mid=-.27+.55*ratio
            if -2.15<=p.y<=.60 and p.z+r>.09 and p.z-r<2.0:
                s=abs(p.x-mid)-r-WALK_WIDTH/2
                closest=min(closest,s)
                if s<-.006:bad.append((obj.name,round(s,4),tuple(p)))
    assert not bad,bad[:5]
    c.note('https://lainarchive.com/books/inside-restore/pages/0165.jpg and original TV Layer 09 frame 00013',
           '用四条不同轮廓的显眼弯管组织视线；分线盒落地，和墙及机壳上的可见接口对接。保留 44 厘米过道，地面由几笔断开的反射提示涂层，不铺满高光。',
           '接口和尺寸是实物化解释，非原稿标注。')
    print('Animation loom:',len(all_routes),'continuous routes, minimum head/side separation',round(closest,4),flush=True)

def inspect_contacts(scene,against_set=True):
    """Report actual evaluated face overlaps; a seated endpoint is intentional."""
    import bpy
    from itertools import combinations
    dg=bpy.context.evaluated_depsgraph_get()
    loom_names=('Cable silhouettes','Floor distribution','Floor ink')
    ignores=(' | join ',' | broken blue paint edge')
    tubes=[o for o in scene.objects if o.type=='MESH' and o.name.startswith(
           ('A •','A.1 •','B •','C •','D •','Back bay •','P •','South thick','Side medium','Grounded reserve'))
           and not any(x in o.name for x in ignores)]
    def bounds(o):
        p=[o.matrix_world@V(x) for x in o.bound_box]
        return [(min(v[i] for v in p),max(v[i] for v in p)) for i in range(3)]
    def filt(a,b):
        return not any(hi<lo2 or hi2<lo for (lo,hi),(lo2,hi2) in zip(a,b))
    def evaluated(o):
        q=o.evaluated_get(dg);m=q.data
        ps=[q.matrix_world@p.co for p in m.vertices]
        return BVHTree.FromPolygons(ps,[v.vertices[:] for v in m.polygons]),m,q.matrix_world
    bs={o:bounds(o) for o in tubes}
    data={o:evaluated(o) for o in tubes}
    rr=[]
    set_obstacles=[o for o in scene.objects if o.type=='MESH' and
             all(not any(col.name.startswith(n) for n in loom_names) for col in o.users_collection)] if against_set else []
    for a,b in [*combinations(tubes,2),*((a,b) for a in tubes for b in set_obstacles)]:
        if b not in bs:bs[b]=bounds(b)
        if not filt(bs[a],bs[b]):continue
        if b not in data:data[b]=evaluated(b)
        ae,ma,mw=data[a];be,_,_=data[b]
        hit=ae.overlap(be)
        if hit:
            p=mw@ma.polygons[hit[len(hit)//2][0]].center
            rr.append((a.name,b.name,len(hit),tuple(round(x,3) for x in p)))
    return sorted(rr,key=lambda a:(a[0],-a[2],a[1]))
