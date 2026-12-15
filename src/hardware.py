"""Bench: flared CRT housings, die-cast fans, through-hole boards and storage."""
def lightdot(p,r=.0027,light=ledg,ax='Y'):
    cyl('LED  /  plastic collar',p,r*1.46,.003,black,ax,12)
    pos=V(p)+{'Y':V((0,-.002,0)),'X':V((.002,0,0)),'Z':V((0,0,.002))}[ax]
    cyl('LED  /  lens',pos,r,.0029,light,ax,12,.00045)
def vents(name,p,size,count,m,ax='Y',vertical=False,thick=.0018):
    # Recessed spaces are modelled between individual ribs rather than an applied grille image.
    x,y,z=p;w,h=size
    with group(name,p,{'Y':0,'X':pi/2,'-X':-pi/2,'-Y':pi,'Z':(-pi/2,0,0)}[ax]):
        box('Shadow well',(0,0,0),(w,.0015,h),void,.00045)
        for i in range(count):
            f=(i+.5)/count-.5
            pos=(f*w,-thick*.62,0) if vertical else (0,-thick*.62,f*h)
            d=(.57*w/count,thick,h+.0006) if vertical else (w+.0006,thick,h*.57/count)
            box('Vent fin',pos,d,m,min(.00052,thick*.42),seg=2)
def crt(name,p,w,angle=0,image=0,body=ivory,style=0):
    with group(name,p,angle):
        def pt(a,b,c):return (w*a,w*b,w*c)
        cz=.545*w;h=.833*w
        # Desk foot and tilt bearing. Exact viewable aperture 4:3.
        box('Turntable  /  plinth',pt(0,.329,.033),pt(.719,.576,.066),body,w*.027,seg=5)
        box('Rubber bearing',pt(0,.304,.076),pt(.514,.408,.027),gasket,w*.012)
        cyl('Tilt bearing',pt(0,.325,.098),w*.211,w*.088,ash,n=36,w=w*.012)
        if style==1:box('Tilt clutch',pt(0,.31,.121),pt(.491,.365,.058),slate,w*.019)
        with group('Tube  /  shroud',(0,0,cz)):
            def sh(n,profiles,m):return shell(n,[(a*w,b*w,c*w,d*w,e*w) for a,b,c,d,e in profiles],m)
            sh('Bezel  /  cast frame',[(.037,.788,.603,.072,.027),(.012,.801,.614,.075,.027),(-.009,.82,.638,.077,.027),(-.013,.837,.655,.08,.027),(-.013,.958,.784,.047,.004),(-.009,.983,.815,.039,0),(.002,.995,.829,.038,0),(.024,1,.833,.037,0),(.136,1,.833,.037,0),(.146,.995,.828,.037,0)],body)
            sh('Inner anti-static seal',[(.064,.759,.571,.064,.027),(.034,.764,.579,.065,.027),(.020,.788,.602,.071,.027),(.015,.803,.619,.074,.027)],gasket)
            box('Screen well',pt(0,.068,.027),pt(.801,.022,.624),void,w*.008)
            sh('Separation line',[(.142,.987,.823,.04,0),(.155,.987,.823,.04,0)],rubber)
            sh('Rear casing',[(.153,.998,.828,.041,0),(.156,1,.833,.04,0),(.286,.998,.83,.04,0),(.312,.986,.821,.045,0),(.41,.88,.699,.066,.026),(.62,.699,.548,.083,.046),(.773,.642,.527,.06,.04),(.799,.614,.509,.053,.04),(.81,.565,.48,.042,.04)],body)
            box('CRT  /  rear neck cap',pt(0,.794,.04),pt(.574,.042,.481),body,w*.02)
            def screen(u,v):
                x=2*u-1;z=2*v-1
                return pt(.394*x*(1-.024*z**12),-.013+.026*x*x+.019*z*z,.027+.301*z*(1-.033*x**12))
            grid('Convex phosphor glass',(.0,.0,.0),42,31,screen,phosphor if image<0 else screens[image])
            # Most natural light comes from the phosphor itself; a second area source
            # approximates surplus spill on sleeves, desk and keyboard without clipping the UI.
            if image>=0:
                area('Phosphor  /  local spill',pt(0,-.036,.03),pt(0,-.97,-.094),w*.688,[7.6,4.6,3.7,4.0,4.8][image]*(w/.51)**1.5,['73b5ff','77c4ff','7cdae9','648aff','9ccaff'][image],w*.516)
            for s in (-1,1):
                vents('Side  /  cooling gills',pt(s*.499,.224,.115),pt(.128,.427,0)[:2],17,body,'X' if s==1 else '-X',thick=.0024)
                for z in [-.344,.345]:screw(pt(s*.499,.167,z),w*.0069,'X' if s==1 else '-X',nickel)
            for x in (-.232,0,.232):vents('Top  /  heat slots',pt(x,.218,.417),(.183*w,.114*w),12,body,'Z',True,.0022)
            label(pt(-.297,-.014,-.348),w*.14,[0,8,25,16][style])
            box('Service strip',pt(.159,-.012,-.344),pt(.347,.011,.058),grey,w*.004)
            for i in range(5):
                x=.029+.051*i
                if style%2:
                    cyl('Trim pot',pt(x,-.019,-.344),w*.0135,w*.018,black,'Y',20,.0008)
                    box('Index',pt(x,-.029,-.34),pt(.0027,.002,.011),paper)
                else:box('Tactile switch',pt(x,-.019,-.344),pt(.033,.018,.018),ash,w*.004)
            lightdot(pt(.297,-.021,-.344),w*.0066,ledg if image>=0 else led0)
            cyl('Mains  /  bezel',pt(.391,-.011,-.344),w*.037,w*.02,black,'Y',24,w*.0035)
            cyl('Mains  /  contact',pt(.391,-.018,-.344),w*.029,w*.022,body,'Y',24,w*.005)
            for x in (-.17,.17):
                box('Connector shroud',pt(x,.819,-.105),pt(.146,.016,.077),slate,w*.005)
                box('Mating plug',pt(x,.852,-.105),pt(.093,.065,.054),wire,w*.004)
                cyl('Strain relief',pt(x,.905,-.105),w*.021,w*.055,wire,'Y',12,w*.003)
                sweep('CRT lead',[pt(x,.916,-.105),pt(x,.938,-.157),pt(x,.942,-.315),pt(x*.8,.97,-.483),pt(x*.6,.984,-.547)],w*.011,wire,8,5)
                cyl('CRT  /  cable pass',pt(x*.6,.984,-.543),w*.033,w*.012,black,n=18,w=.0008)
            label(pt(0,.816,.113),w*.336,6,'-Y')
def fan(name,p,r,angle=0,m=slate,guard=True,frame=True):
    with group(name,p,angle):
        if frame:
            box('Die-cast body',(0,.011,0),(r*2.24,.026,r*2.24),m,.006)
            for x in (-1,1):
                for z in (-1,1):screw((x*.953*r,-.0025,z*.953*r),r*.047)
        cyl('Fan recess',(0,-.002,0),r,.008,void,'Y',40)
        torus('Fan bore',(0,-.006,0),r*.991,r*.046,m,'Y',48)
        for i in range(7):
            a=i*tau/7
            v=[];f=[]
            for j in range(7):
                t=j/6;rho=(.258+.668*t)*r;phi=a+t*.29
                for k in range(4):
                    u=k/3;th=phi+(u-.5)*(.794-.279*t)
                    v.append((rho*cos(th),-.006-.061*r*(u-.2)-.009*r*sin(pi*t),rho*sin(th)))
                if j:
                    for k in range(3):q=(j-1)*4+k;f.append((q,q+4,q+5,q+1))
            vane=put('Pressed blade',mesh('Vaned rotor',v,f,black if m==slate else brushed,smooth=True),(0,0,0))
            so=vane.modifiers.new('Pressed steel','SOLIDIFY');so.thickness=r*.012
        cyl('Fan hub',(0,-.009,0),r*.303,r*.156,black,'Y',28,w=r*.024)
        cyl('Fan label',(0,-.010-r*.079,0),r*.237,.0007,ash,'Y',32)
        label((0,-.0108-r*.079,0),r*.32,11)
        if guard:
            for i in range(5):torus('Concentric wire guard',(0,-.011-.101*r,0),(.267+i*.149)*r,max(.0008,.013*r),nickel,'Y',44,6)
            for i in range(4):
                a=tau*(i+.5)/4
                sweep('Guard strut',[(r*z*cos(a),-.012-r*y,r*z*sin(a)) for z,y in [(.236,.111),(.72,.111),(.864,.1),(.989,.045),(1.02,0)]],max(.001,.018*r),nickel,7,3)
def drive(p,w=.16,m=cream,style=0):
    with group('Drive  /  '+str(style),p):
        h=w*.249
        box('Bay seam',(0,0,0),(w+.002,.013,h+.0017),void,.0016)
        box('Drive face',(0,-.006,0),(w-.002,.012,h-.001),m,.0019)
        if style==0:
            box('CD tray',(0,-.012,h*.114),(w*.904,.003,h*.445),gasket,.0011)
            box('Tray lip',(0,-.0135,h*.114),(w*.88,.003,h*.38),m,.001)
            label((-.022,-.01525,h*.122),w*.222,10)
            cyl('Headphone jack',(-w*.39,-.013,-h*.249),.003,.003,void,'Y',16)
            box('Eject',(w*.35,-.014,-h*.25),(.018,.004,.0065),ash,.0012)
            lightdot((w*.144,-.013,-h*.233),.00135,leda if odds()<.29 else led0)
        elif style==1:
            box('3½ inch shutter',(0,-.012,h*.097),(w*.71,.0025,h*.224),void,.0009)
            box('Shutter lip',(0,-.013,h*.145),(w*.665,.002,h*.052),grey,.00035)
            box('Eject',(w*.285,-.015,-h*.24),(.021,.007,.007),m,.0009)
            box('Status',(-w*.349,-.013,-h*.24),(.009,.003,.003),ledg,.0005)
        else:
            vents('Cooling slots',(0,-.012,.0),(w*.827,h*.633),4,m,thick=.0012)
def tower(name,p,rot=0,w=.226,h=.561,d=.44,m=casing,style=0):
    with group(name,p,rot):
        for a in [-1,1]:
            for s in [-1,1]:cyl('Foot',(a*w*.378,d*(.5+s*.368),.008),.015,.016,rubber,n=12)
        box('Case',(0,d*.5+.011,h*.5+.008),(w,d-.025,h-.016),m,.007,seg=4)
        box('Front seam',(0,.023,h*.5+.008),(w*.978,.009,h-.027),void,.003)
        box('Front molding',(0,.01,h*.5+.008),(w+.002,.024,h-.02),ivory if style%2==0 else m,.008,seg=4)
        hw=h-.054;bw=min(.153,w*.812)
        for j in range(3 if h<.53 else 4):
            drive((0,-.002,hw-(bw*.255+.003)*j),bw,[m,ivory,cream,ash][(style+j)%4],[0,1,2,2][j])
        x=(-.21 if style%2 else .2)*w
        label((x,-.0028,h*.51),.076,style%4)
        cyl('Standby  /  recess',(-x,-.004,h*.498),.021,.008,slate,'Y',24,.002)
        cyl('Standby  /  push',(-x,-.009,h*.498),.016,.008,ash,'Y',24,.002)
        for j in range(3):lightdot((x-.018+j*.018,-.004,h*.438),.0028,[ledg,leda,led0][j])
        if style%3==0:fan('Intake',(0,-.007,h*.228),.315*w,0,grey,True,False)
        else:
            for i in range(2):vents('Intake',((i-.5)*w*.398,-.002,h*.236),(.348*w,h*.219),10,m,thick=.0026)
        for sg in [-1,1]:
            ax='X' if sg==1 else '-X'
            vents('Side vents',(sg*(w*.5+.0004),d*.655,h*.715),(d*.389,h*.19),16,m,ax,True)
            box('Case parting seam',(sg*(w*.5+.0006),d*.939,h*.51),(.0018,.002,h*.901),slate)
            for z in [.051,h-.057]:screw((sg*w*.5,d*.955,z),.0046,ax,nickel)
        for a in [-1,1]:
            for z in [.038,h-.039]:screw((a*(w*.5-.018),-.0022,z),.0042,'Y')
def avunit(name,p,w,d,h,rot=0,m=enamel,style=1):
    with group(name,p,rot):
        for s in [-1,1]:
            for t in [-1,1]:cyl('Elastomer foot',(s*(w*.5-.039),d*(.5+.36*t),.005),.012,.01,rubber,n=14)
        box('Shield',(0,d*.5,h*.5+.005),(w,d,h-.01),m,.0045)
        box('Face plate',(0,.002,h*.51),(w-.004,.011,h-.011),m,.003)
        for s in [-1,1]:
            for z in [.021,h-.018]:screw((s*(w*.5-.016),-.0038,z),.0031)
        label((-w*.319,-.004,h*.523),w*.19,[6,17,18,3,2,5][style%6])
        if style%2==1:
            box('SCSI drawer',(.021,-.004,h*.515),(w*.417,.003,.42*h),void,.001)
            box('Latching tray',(.021,-.006,h*.515),(w*.399,.003,.359*h),ash if m!=ash else grey,.001)
            box('Finger recess',(.021,-.008,h*.527),(w*.186,.002,.09*h),slate,.0008)
        else:vents('Power conditioner  /  grille',(0,-.005,h*.523),(.354*w,.56*h),14,m,vertical=True)
        for i in range(4):lightdot((w*.308,-.004,h*(.307+i*.148)),min(.0027,h*.031),pick([led0,led0,ledg,leda]))
        cyl('Input selector',(w*.398,-.011,h*.511),h*.168,.02,nickel,'Y',24,.0015)
        box('Index',(w*.398,-.0214,h*.582),(.002,.0013,h*.092),black,.0003)
        for sg in [-1,1]:vents('Vent  / side',(sg*w*.5,d*.52,h*.534),(d*.56,h*.49),15,m,'X' if sg==1 else '-X',True)
def board(name,p,w=.224,h=.3,rot=None,dense=True):
    # Model in local X/Z, components toward -Y; orient the assembled tray once.
    with group(name,p,rot):
        box('Phenolic laminate',(0,0,0),(w,.0026,h),pcb,.00055)
        for sx in [-1,1]:
            for sz in [-1,1]:
                q=(sx*(w/2-.009),-.00155,sz*(h/2-.009))
                cyl('Annular pad',q,.0046,.0006,brass,'Y',16);screw(q,.0033)
        traces=[];tracks=[]
        def path2(points,th=.00048):
            for a,b in zip(points,points[1:]):
                ax,az=a;bx,bz=b;dx=bx-ax;dz=bz-az;s=th/(2*max(sqrt(dx*dx+dz*dz),1e-8));nx=-dz*s;nz=dx*s
                k=len(traces);traces.extend([(ax+nx,-.00148,az+nz),(ax-nx,-.00148,az-nz),(bx-nx,-.00148,bz-nz),(bx+nx,-.00148,bz+nz)]);tracks.append((k,k+1,k+2,k+3))
        for j in range(10 if dense else 5):
            x=rr(-.42,.32)*w;y=rr(-.41,.22)*h
            for i in range(5):
                z=y+.0014*i
                path2([(x,z),(x+.041*w,z),(x+.108*w,z+.067*w),(x+.23*w,z+.067*w)])
        put('Copper  /  signal tracks',mesh('Traces',traces,tracks,etch),(0,0,0))
        for c in range(3 if dense else 2):
            for j in range(3):
                x=-w*.31+c*w*.242;z=(-.238+j*.256)*h
                b=w*.153;d=h*.148
                box('DIP socket',(x,-.0041,z),(b+.004,.0044,d+.004),black,.001)
                box('IC',(x,-.0077,z),(b,.0058,d),chip,.0011)
                label((x,-.0108,z),b*.84,28)
                for sg in [-1,1]:
                    for k in range(6 if dense else 3):
                        zp=z+((k+.5)/(6 if dense else 3)-.5)*d*.87
                        box('Tinned leg',(x+sg*(b*.5+.0015),-.0044,zp),(.0042,.0047,.0015),nickel)
        for k in range(6 if dense else 3):
            x=w*.373;z=(-.337+k*.137)*h;r=min(.0076,w*.036)
            cyl('Electrolytic sleeve',(x,-.012,z),r,.02,shellblue,'Y',14,.0005)
            cyl('Pressure relief',(x,-.0223,z),r*.83,.0011,brushed,'Y',14)
            box('Score',(x,-.023,z),(r*.91,.001,.0006),slate)
        for i in range(2):
            z=h*(-.442+i*.043);box('Edge connector',(0,-.005,z),(w*.62,.008,h*.037),ivory,.001)
            for k in range(14):box('Pin',((k-6.5)*w*.041,-.0094,z),(w*.015,.0014,h*.023),brass)
        box('Bus header',(0,-.0061,.428*h),(w*.761,.011,h*.048),cream,.0014)
        box('Plug recess',(0,-.0119,.428*h),(w*.691,.0008,h*.019),void)
def floppy(p,rot=0,k=0):
    with group('3½ inch  /  diskette',p,rot):
        box('Injection case',(0,0,.00185),(.091,.094,.0037),[black,shellblue,grey][k%3],.001)
        box('Sliding shutter',(0,.027,.00406),(.05,.036,.0007),brushed,.00026)
        box('Shutter window',(.011,.028,.00449),(.011,.027,.00024),black)
        box('Paper label',(0,-.021,.00394),(.072,.041,.00044),paper,.0002)
        label((0,-.017,.00418),.061,12+k%2,'Z')
        for s in [-1,1]:box('Write protect',(s*.036,-.039,.00413),(.007,.006,.00041),void,.0002)
def keyset(p,angle=0):
    keys=json.loads((P/'keymap.json').read_text(encoding='utf8'))
    with group('Japanese JIS  /  keyboard',p,angle):
        box('Keyboard  /  lower tub',(0,0,.009),(.467,.161,.018),ash,.007,seg=4)
        with group('Keyboard  /  keywell',(0,0,.026),(deg(5),0,0)):
            box('Keyboard  /  apron',(0,0,-.006),(.469,.162,.015),ivory,.007,seg=4)
            box('Keywell',(0,-.002,.001),(.449,.135,.003),gasket,.0012)
            pitch=.0189
            for i,row in enumerate(keys):
                x=-.220
                y=[.055,.027,.008,-.011,-.030,-.049][i]
                for j,k in enumerate(row):
                    if i==0 and j in [1,5,9,13]:x+=[.013,.008,.009,.014][[1,5,9,13].index(j)]
                    if (i in (1,2) and j==14) or (i==5 and j==8):x=.0845
                    if (i in (1,2) and j==17) or (i==3 and j==13) or (i==4 and j==13) or (i==5 and j==11):x=.151
                    if i==4 and j==12:x=.1034
                    units={'Tab':1.56,'BS':2.02,'Caps':1.82,'Enter':2.19,'Shift':2.38,'Ctrl':1.4,'Alt':1.34,'無変換':1.51,'かな':1.45,'変換':1.42,'':5.52}.get(k,1)
                    if i==5 and j==11:units=2
                    if i==4 and j==11:units=2.54
                    if i==5 and j==7:units=1.29
                    ww=units*pitch-.00152;hh=pitch-.00158;xx=x+units*pitch*.5;x+=units*pitch
                    if k in ['+','Ent'] and j>=16:hh=pitch*2-.00158
                    yy=y-(pitch*.5 if hh>.022 else 0)
                    color=oxred if k=='Esc' else (ash if len(k)>1 and ' ' not in k else cream)
                    box('Key  /  '+(k or 'space'),(xx,yy,.0088),(ww,hh,.0134),color,.0024,seg=3)
                    u=j/22;v=1-i/6;plate('Legend',(xx,yy,.01566),(ww-.0041,hh-.0041),keyprint,'Z',(u+.001,v-1/6+.003,u+1/22-.001,v-.003))
            label((.172,.056,.003),.048,0,'Z')
            for j in range(3):lightdot((.176+.014*j,.043,.0026),.00185,[ledg,led0,led0][j],'Z')
        sweep('Keyboard  /  coiled tail',[(.001,.072,.024),(.001,.087,.025),(.012,.122,.016),(.079,.143,.008),(.167,.19,.006),(.269,.234,.005),(.278,.319,.003)],.0039,wire3,8,6)
