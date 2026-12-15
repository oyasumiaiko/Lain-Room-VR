"""分镜光色来自可核对的原剧色彩关系；演绎款不用滤镜假装还原。"""
import bpy,math
from mathutils import Vector as V
def _env(ctx,gain,hexcode):
    h=ctx.h;n=ctx.s.world.node_tree.nodes
    bg=n.get('Background')
    bg.inputs['Strength'].default_value=gain
    m=next((u for u in n if u.type=='MIX_RGB' and u.blend_type=='MULTIPLY'),None)
    if m:
        m.inputs[2].default_value=h.linear(hexcode)
    else: bg.inputs[0].default_value=h.linear(hexcode)

def sky_band(ctx,palette,power,name='Optical sky beyond the wires',x=6.65,seed=0):
    """程序生成天空，保持地平线/高光渐变。不是截图或借来的影像。"""
    h=ctx.h
    ctx.use('lighting')
    m=h.mat(ctx.tag+' / '+name,palette[1],.91)
    n=m.node_tree.nodes;l=m.node_tree.links.new;n.clear()
    c=n.new('ShaderNodeTexCoord');c.location=(-820,120)
    split=n.new('ShaderNodeSeparateXYZ');split.location=(-660,180);l(c.outputs['UV'],split.inputs[0])
    noise=n.new('ShaderNodeTexNoise');noise.location=(-640,-100);noise.inputs['Scale'].default_value=3.3+seed*.34
    noise.inputs['Detail'].default_value=4.;noise.inputs['Roughness'].default_value=.57;l(c.outputs['UV'],noise.inputs[0])
    drive=n.new('ShaderNodeMath');drive.operation='MULTIPLY_ADD';drive.location=(-432,-63)
    l(noise.outputs['Fac'],drive.inputs[0]);drive.inputs[1].default_value=.22;drive.inputs[2].default_value=-.11
    fr=n.new('ShaderNodeMath');fr.operation='ADD';fr.location=(-249,120)
    l(split.outputs['Y'],fr.inputs[0]);l(drive.outputs[0],fr.inputs[1])
    ramp=n.new('ShaderNodeValToRGB');ramp.location=(-45,120)
    l(fr.outputs[0],ramp.inputs[0])
    stops=[(.22,palette[0]),(.51,palette[1]),(.68,palette[2])]
    cs=ramp.color_ramp;cs.interpolation='EASE'
    for i,(t,c0) in enumerate(stops):
        e=cs.elements[i] if i==0 else cs.elements.new(t) if i==1 else cs.elements[-1]
        e.position=t;e.color=h.linear(c0)
    em=n.new('ShaderNodeEmission');em.location=(206,100);em.inputs['Strength'].default_value=power;l(ramp.outputs[0],em.inputs['Color'])
    o=n.new('ShaderNodeOutputMaterial');o.location=(433,100);l(em.outputs['Emission'],o.inputs['Surface'])
    p=h.plate(name,(x,1.075,3.12),(58,24),m,'-X')
    p.visible_diffuse=False;p.visible_glossy=False;p.visible_shadow=False;p.visible_camera=True;p.visible_transmission=True
    p.display_type='WIRE'
    p['Optical backdrop']=True
    if hasattr(m.cycles,'emission_sampling'):m.cycles.emission_sampling='NONE'
    return p

def early(ctx):
    h=ctx.h
    ctx.use('lighting')
    _env(ctx,.12,'639bd5')
    # 该格参考卸货时房间的柔和家用光，而窗外仍是钴蓝夜色。
    h.area('Front ceiling panel / warm neutral',(-.34,-.94,2.482),(.16,.21,.48),.84,29.,'fff1dc',.455)
    h.area('Rear ceiling panel / warm neutral',(-.34,.856,2.482),(.35,1.52,.52),.84,38.,'fff1dc',.455)
    h.area('Indirect warm return',(-1.84,-.93,1.86),(.47,1.3,1.07),1.03,6.8,'fff0d2',1.36)
    h.area('Night outside / cobalt road sky',(2.21,-.289,1.916),(.45,-.35,.92),1.90,9.8,'86adff',.91)
    # 同一切换帧的两侧对比来自实际场景照明与玻璃亮度，而非后期覆盖。
    h.area('Monitor / first boot spill',(1.54,1.57,1.119),(.82,1.56,.78),.367,4.6,'73c4ff',.26)
    h.area('Hall just outside the jamb',(-.42,-2.581,.092),(-.31,-2.27,.025),.58,1.2,'ffb977',.041)
    ctx.s.view_settings.exposure=.08
    ctx.note('https://serial-experiments-lain.com/layer/layer_2.php ; Layer 02 setup image 00055 and sill 00051',
             '暖中性家用顶光对深钴窗外；第一台设备只给桌面局部冷光。')

def psyche(ctx):
    h=ctx.h; ctx.use('lighting')
    _env(ctx,.10,'7590b4')
    h.area('Repair / front ceiling panel',(-.34,-.94,2.482),(-.36,.61,.38),.84,32.,'ffecd6',.455)
    h.area('Repair / rear ceiling panel',(-.34,.856,2.482),(-.317,.785,.40),.84,43.,'ffecd6',.455)
    h.area('Warm living area return',(-1.61,-1.278,1.77),(-.30,1.39,.38),.92,11.8,'fff1d9',.74)
    h.area('Night still in the sill',(2.18,1.155,1.825),(.164,1.14,.842),1.81,7.3,'879fff',.82)
    h.area('Wood desk receives soft ceiling bounce',(.452,1.87,2.126),(.490,1.73,.611),.57,3.25,'ffdfbb',.40)
    ctx.s.view_settings.exposure=.12
    ctx.note('https://serial-experiments-lain.com/assets/images/layer/3/8.jpg ; visual experiments lain pp.16–17',
             '修机的顶光和浅蜂蜜色地板是画面大面积亮面；窗外仍是夜色，主机拆开没有用蓝屏把整个房间染蓝。')

def middle(ctx):
    h=ctx.h
    ctx.use('lighting')
    _env(ctx,.030,'8d97ae')
    sky_band(ctx,('c8b274','ded096','e9d697'),1.83,'Layer 09 • ochre skylight over wires')
    ctx.use('lighting')
    h.area('Wide facing window / amber-yellow fill',(2.165,1.042,1.755),(-.480,.87,.576),1.85,24.0,'efdc91',.924)
    h.area('Window sky grazing at head height',(2.249,.995,2.065),(-.302,.745,1.015),1.20,11.2,'fff0ba',.29)
    if not any(o.name.startswith('L09 practical') for o in ctx.s.objects):
        h.area('Cool practical / low left CRT',(-.87,1.23,1.06),(.32,.63,.44),.265,5.3,'8bcaff',.232)
    h.area('Floor near curtain of tubing',(-.132,-1.551,1.55),(-.25,.798,.45),.63,1.38,'687fa2',.57)
    ctx.s.view_settings.exposure=-.11
    ctx.note('Layer 09 frame shots 00004 / 00006 / 00009; Anique cut C27 (face-light cue only)',
             '黄赭外窗让电线和玩偶成剪影，蓝色只由偏左的 CRT 补光；保留机器之间近黑的层次。')

def late(ctx):
    h=ctx.h
    ctx.use('lighting')
    _env(ctx,.024,'687890')
    sky_band(ctx,('bb9e5d','f2dfa0','f7ebbb'),2.01,'Layer 12 • pale gold window',x=6.30,seed=2)
    ctx.use('lighting')
    h.area('Layer 12 / pale gold backlight',(2.214,1.105,1.86),(.2,.24,.545),1.62,14.4,'fae9ac',.88)
    h.area('Slot / edges of the vessel',(2.03,1.902,2.173),(1.63,.76,.74),.72,6.4,'f9edc9',.20)
    h.area('Indigo-violet return in the cable drift',(1.007,-1.523,1.606),(1.397,-.138,.642),.49,2.55,'979cd3',.322)
    h.area('Condensers barely return the skylight',(1.48,1.131,2.31),(-.65,-.62,.71),.64,1.3,'91a1d3',.39)
    h.area('Doorway / phosphor spill, isolated',(-1.459,-1.067,.98),(-.39,-1.98,1.12),.149,2.05,'83d989',.111)
    h.area('Weak cool glints around low loops',(-1.106,-.703,1.412),(1.135,-.106,.38),.402,1.05,'8288c5',.254)
    # 机器依然通电，但本镜头不是用密集的蓝屏照亮整个工作间。
    for glass in [o for o in ctx.s.objects if 'Convex phosphor glass' in o.name and o.type=='MESH']:
        if not glass.material_slots:continue
        material=glass.material_slots[0].material
        if not material or not material.node_tree:continue
        bs=material.node_tree.nodes.get('Principled BSDF')
        if not bs or bs.inputs['Emission Strength'].default_value<.6:continue
        virtual=ctx.clone(glass,descendants=False) if ctx.base.objects.get(glass.name)==glass else glass
        c=material.copy(); c.name='03 / reduced CRT phosphor • '+material.name
        node=c.node_tree.nodes.get('Principled BSDF')
        node.inputs['Emission Strength'].default_value*=.44
        ctx.local_material(virtual,c)
    ctx.s.view_settings.exposure=-.08
    ctx.note('Japanese episode gallery frame 7 and Konaka 2018-07-04 original sequence',
             '苍金窗上看得见线束的剪影，寝具近黑，只有门口有非常少的绿偏光。没有把整个房间染橙。')

def night(ctx):
    h=ctx.h
    ctx.use('lighting')
    _env(ctx,.023,'4e7cab')
    sky_band(ctx,('152132','1a344c','17243a'),.29,'Protocol • unlit midnight glazing',seed=1)
    ctx.use('lighting')
    h.area('Sparse blue screen reflections',(-.8,.98,1.00),(-.12,-.06,.57),.26,4.3,'75a9ff',.19)
    h.area('A small green diagnostic bay',(1.24,1.264,.92),(.38,1.19,.69),.214,3.35,'6fc075',.142)
    h.area('CRT return in the center',(.352,1.696,1.12),(.40,.71,.50),.34,5.3,'7ea7ff',.26)
    h.area('Ceiling and protective loom catchlight',(1.90,.68,2.19),(-.51,-.53,1.69),.94,2.65,'6c8dbd',.417)
    h.area('Floor near the service lamp',(-.628,-.884,.51),(-.281,.39,.015),.19,.78,'8ac5ff',.24)
    ctx.s.view_settings.exposure=.06
    ctx.note('Official layer_9.php image 8 and fan-hosted episode frame 00013',
             '共用 L09 的黑色器材；独立夜景用多块小蓝屏、离散的绿灯和暗底。不是青绿色全景滤镜。')

def bright(ctx):
    h=ctx.h
    ctx.use('lighting')
    _env(ctx,.61,'e5ebf4')
    sky_band(ctx,('aebec8','d5e4ea','e3f1f2'),1.05,'Silver overcast, no visible lighting card',x=12.3,seed=3)
    ctx.use('lighting')
    h.area('Soft pearly light from the real sash',(2.21,1.09,1.75),(-.6,.58,.71),2.04,124.,'e7f1fe',1.12)
    h.area('Bright sky reflected off the window sill',(2.17,1.122,1.139),(.396,.67,1.215),1.97,15.6,'fff3d6',.184)
    h.area('Neutral wall bounce',(-1.507,-.826,2.203),(.49,1.19,.672),1.48,10.5,'ede9da',1.06)
    h.area('Hall distant ambient',(-.44,-2.55,.16),(-.31,-1.46,.21),.57,.60,'fff5e1',.071)
    ctx.s.view_settings.exposure=.20
    ctx.note('Interpretive palette; matched refined geometry',
             '银灰晨光与乳白天空把木纹、凸起窗轨和床布放在第一层；无虚构的动画出处。')

def amber(ctx):
    h=ctx.h
    ctx.use('lighting')
    _env(ctx,.093,'5b7cca')
    sky_band(ctx,('162842','2e4470','3d5574'),.36,'Blue hour beyond glass',x=8.81,seed=4)
    ctx.use('lighting')
    h.area('Indigo sky seen through rain',(2.19,.91,1.831),(-1.14,.61,.73),1.94,8.6,'819af4',.84)
    h.area('Hall spill under the door',(-.295,-2.655,.093),(-.295,-2.135,.046),.682,4.86,'ffac5f',.028)
    h.area('Phosphor / aged blue across keys',(.29,1.675,1.019),(.339,1.141,.752),.324,5.4,'79baff',.223)
    h.area('Late monitoring / dim emerald edge',(-.792,.737,1.14),(-.616,.232,.409),.22,1.98,'a4c998',.143)
    # 原精修版的和纸灯罩有低发光，复制真实灯丝与下照的光，不移动实物。
    for o in ctx.lights('Amber  /  filament','Bedside  /  downwash'):
        o.data.energy*=1.88
    h.area('Amber reflection on the floor and oak',(.722,-1.851,.71),(-.407,-.29,.030),.169,8.3,'ffd08f',.231)
    ctx.s.view_settings.exposure=.08
    ctx.note('Interpretive palette; matched refined geometry',
             '墙和木板上来自和纸灯的橙金回光，CRT 和窗外仍偏蓝；光源位置真实分开。')

DEFS={'01':early,'01B':psyche,'02':middle,'03':late,'04':night,'05':bright,'06':amber}
