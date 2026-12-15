"""原画式的小面积投影与断续地面反光；前景仍由实体模型承担。"""
import bpy, math
import numpy as np
from mathutils import Quaternion,Vector as V
from atelier import transform
def mask(c,variant):
    # Graphics are procedural drawings, not samples of the episode images.
    y,x=np.mgrid[-1.:1.:264j,-1.:1.:376j].astype(np.float32)
    a=np.zeros(x.shape,np.float32)
    r=np.hypot(x*1.25,y)
    bands=(.54+.14*x,.512-.08*x,.32+.18*y)
    fg=np.zeros(x.shape,np.float32)
    if variant==0:
        yy=y+.065;xx=x*1.23+.19
        radius=np.hypot(xx,yy);angle=np.arctan2(yy,xx)
        for k,i in enumerate((.22,.36,.48,.58)):
            a+=np.maximum(0,1-np.abs(radius-i)*(68+k*3))*(.3+.42*(np.sin(angle*3+i)>-.32))
        a+=.48*np.exp(-((x+.152)**2+(y+.09)**2)/.016)
        z=(np.abs(y-.025)*87)<1
        a+=.29*z*(x>-.7)*(x<.62)
        a+=.81*(np.cos(23*angle)>.96)*(radius>.60)*(radius<.65)
        fg+=.43*np.exp(-((x+.16)**2+(y-.02)**2)/.32)
    elif variant==1:
        for ox,oy,rr in ((-.54,.22,.19),(.25,-.13,.39),(.56,.48,.13),(-.41,-.43,.11)):
            rx=np.hypot((x-ox)*1.29,y-oy)
            a+=.43*np.exp(-np.abs(rx-rr)*86)
            a+=.13*np.exp(-np.abs(rx-rr*.83)*82)
            a+=.32*np.exp(-(rx*rx)/(.048 if rr>.25 else .011))
            fg+=.53*np.exp(-(rx*rx)/(.03 if rr>.2 else .020))
        a+=.29*np.exp(-np.abs(y-.24*x-.27)*124)*(x>-.49)*(x<.67)
        a+=.24*np.exp(-np.abs(y+.21*x+.07)*122)*(x>-.44)*(x<.72)
    else:
        for l,span in enumerate((.48,.54,.41,.59,.65,.22,.62)):
            a+=.34*np.exp(-np.abs(y-.46+l*.128)*208)*(x>-.54)*(x<-.54+span)
        gy=y-.18;gx=x-.48
        q=np.maximum(abs(gx),abs(gy)*.71)
        a+=.42*np.exp(-np.abs(q-.24)*135)
        a+=.25*np.exp(-np.abs(q-.16)*100)
        fg+=.31*np.exp(-(gx*gx+gy*gy)*8)
        a+=.26*np.exp(-np.abs(y+.105*np.sin(7.7*x)+.54)*134)*(x<.69)
    border=np.maximum(abs(x),abs(y))
    corners=np.minimum(abs(x),abs(y))
    ed=np.exp(-np.abs(border-.917)*134)
    fade=np.exp(-((x*.86)**2+(y*.94)**2)*1.26)
    a=a*(.86+.095*np.cos(np.arange(264)[:,None]*math.pi*.71))
    alpha=np.clip(a*.66 + (.13+.12*(corners>.67))*ed + .038*fade,0,.91)*(border<.991)
    navy=np.array([.012,.054,.531],dtype=np.float32)
    cyan=np.array([.108,.655,.651],dtype=np.float32)
    w=np.clip(fg,0,1)[:,:,None]
    rgb=(navy[None,None,:]*(1-w)+cyan[None,None,:]*w)*(.77 if variant==2 else 1)
    rgba=np.dstack([rgb,alpha]).astype(np.float32)
    img=bpy.data.images.new('Original phosphor drawing '+str(variant+1),376,264,alpha=True,float_buffer=True)
    img.pixels.foreach_set(rgba.ravel());img.pack()
    m=bpy.data.materials.new('Wired / layered phosphor '+str(variant+1));m.use_nodes=True
    m.diffuse_color=transform('304d91')
    if hasattr(m,'surface_render_method'):m.surface_render_method='DITHERED'
    n=m.node_tree.nodes;l=m.node_tree.links.new;n.clear()
    im=n.new('ShaderNodeTexImage');im.image=img;im.location=(-440,117);im.extension='CLIP'
    tr=n.new('ShaderNodeBsdfTransparent');tr.location=(-177,-55)
    e=n.new('ShaderNodeEmission');e.location=(-164,174);e.inputs['Strength'].default_value=(.94,1.28,.73)[variant]
    l(im.outputs[0],e.inputs[0])
    sm=n.new('ShaderNodeMixShader');sm.location=(68,85);l(im.outputs['Alpha'],sm.inputs[0]);l(tr.outputs[0],sm.inputs[1]);l(e.outputs[0],sm.inputs[2])
    out=n.new('ShaderNodeOutputMaterial');out.location=(305,92);l(sm.outputs[0],out.inputs['Surface'])
    return m

def projection(c):
    c.use('Night  |  overlapping Wired traces')
    h=c.h
    for j,(p,d,roll,yaw,tilt) in enumerate([
      ((.216,1.906,1.766),(.366,.246),19,-17,18),
      ((.564,1.828,2.024),(.521,.319),-26,8,-14),
      ((.876,1.925,1.874),(.306,.220),26,20,13),
    ]):
        q=Quaternion((1,0,0),math.pi/2 + math.radians(tilt))@Quaternion((0,0,1),math.radians(roll))@Quaternion((0,1,0),math.radians(yaw))
        h.plate('Wired projection / frozen spatial trace '+str(j+1),p,d,mask(c,j),rot=q)
    c.note('Layer 09 frame 00013 and licensed Layer09-C101',
           'Original layered spectral drawings use skew planes and uneasy blue-green shapes over the far wall; kept as a local projection effect and omitted in the direct backlight variant.',
           'These are procedural abstract graphics, not captured episode frames. Their suspended display is intentional.')

def louver_grouping(c):
    # 后方不是整面同亮度的百叶网格。中央与右架后的几列留住数条暗纹，
    # 让柜体看成连续的深色块；结构与所有真实木板仍然可编辑。
    m=[c.paint('Deep ash shutter • paint '+str(j),colors,edge=1.17,paper=.065,shift=.33)
       for j,colors in enumerate([('0a1326','162039','293651','526978'),
                                  ('0b1427','17233a','293751','526978'),
                                  ('091224','152038','26334b','4e6477'),
                                  ('081122','142036','223048','48586f')])]
    for o in c.s.objects:
        if not o.name.startswith(('Shutter blade','Shutter / painted stile','Shutter / flush cross rail')) or not o.parent:continue
        x=o.parent.location.x
        if -.43<x<1.45:
            for i,slot in enumerate(o.material_slots):
                slot.link='OBJECT';slot.material=m[3] if o.name.startswith('Shutter blade') and .14<x<1.29 else m[min(i,2)]
    c.note('A8/A9 shutter construction, lit interpretation from L09',
           'Louver relief stays in geometry, but near-colour slots cluster behind the rear terminal to stop a full-wall line pattern consuming the composition.')

def reflection(c):
    c.use('23  |  drawn light on the floor finish')
    h=c.h
    mats=[
     c.paint('Floor paint • very thin blue scrape',('080f1e','121c2f','253a51','546b82'),edge=.57,paper=.14,shift=.30),
     c.paint('Floor reflection • cold slate undercoat',('091222','132438','2c3e53','53697d'),edge=.51,paper=.19,shift=.39),
     c.paint('Floor paint • divided violet wax',('0b1223','161d34','303952','504c6f'),edge=.52,paper=.147,shift=.27),
    ]
    # Broken taper overlapping floor finish visually, not a checkerboard of plastic decals.
    broad=[
      (-.646,.157,.107,.202,.08,1),(-.629,.341,.090,.118,-.035,0),
      (-.715,.545,.096,.104,-.096,1),(-.617,.731,.043,.056,-.01,2),
      (.832,.537,.080,.104,-.058,2),(.863,.498,.047,.032,-.038,1),
      (-.687,-.661,.112,.161,.04,1),(-.624,-.433,.065,.112,-.041,2),
      (-.577,-1.064,.095,.166,.067,2),(-.612,-1.312,.125,.148,.081,0),
    ]
    for i,(x,y,w,d,tw,k) in enumerate(broad):
        v=[]
        for u,vv in [(-.48,-.48),(-.56,-.14),(-.43,.09),(-.48,.19),(-.26,.49),(.44,.46),(.53,.19),(.50,-.02),(.43,-.39),(.24,-.5)]:
            v.append((x+w*u+tw*vv,y+d*vv+.015*math.sin(7*u+4*vv+i),.00134+.000021*i))
        n='Brushed floor / broken reflection %02d'%i
        o=h.put(n,h.mesh(n,v,[tuple(reversed(range(len(v))))],mats[k]),(0,0,0))
        o.visible_shadow=False
