"""Windows with partly closed curtains, sills, aqueducts, tiled details and rooftop condensers."""
section('04  •  Neighbourhood | sashes & rooflines')
outerframe=mat('Weathered aluminum','566679',.47,.42,noise=4)
externalwall=mat('Wet eaves','657586',.55,.21,noise=5)
windowcasing=mat('Door and window reveals','364558',.594,.27)
curtainlit=[mat('Curtain  / '+str(k),t,.8,emit=e) for k,(t,e) in enumerate([('bca27e',.52),('8b97a6',.22),('60718b',.13),('5e7395',.15),('4f5d6c',.079)])]
def env_detail():
    # Read centers rather than indexing the RNG used by the interior. All relief goes on the near (-X) face.
    into=random.Random(760)
    buildings=[o for o in bpy.data.collections['03  •  After the rain | beyond the window'].objects if o.name.startswith('Distant house')]
    windows=[o for o in bpy.data.collections['03  •  After the rain | beyond the window'].objects if o.name.startswith('Window over the street')]
    for o in buildings:
        x,y,z=o.location
        if y<-11 or y>44:continue
        col=0 if x<13 else 1 if x<22 else 2
        w=[6,7,9][col];st=[6.5,7.3,10][col];near=x-w*.5+.105;h=z+4
        trim=outerframe if col<=1 else clouds
        for i in range(4):
            z0=h-i*2.16
            box('Storey break',(near-.037,y,z0-.012),(.134,st-.43,.08),trim)
            box('Brick coping',(near-.072,y,z0+.042),(.215,st-.415,.048),externalwall)
        # Downpipe, wall clips, lead flashing and small external equipment.
        for sign in [-1,1]:
            y0=y+sign*(st*.5-.48)
            cyl('Downpipe',(near-.116,y0,h-3.78),.048,7.523,outerframe,n=10)
            for k in range(4):cyl('Drain clamp',(near-.116,y0,h-.234-2.105*k),.071,.067,slate,n=9)
        for k in range(2):
            y0=y+st*into.uniform(-.296,.306);xx=near+into.uniform(.87,w*.615)
            box('Outdoor unit',(xx,y0,h+.329),(.523,.792,.617),externalwall,.026)
            cyl('Cooling fan',(xx-.269,y0-.057,h+.334),.229,.024,roof,'X',20)
            for r0 in [.072,.119,.178,.222]:torus('Fan guard',(xx-.286,y0-.057,h+.334),r0,.014,outerframe,'X',18,5)
            for s in (-1,1):box('Foot',(xx,y0+s*.298,h+.036),(.61,.064,.084),roof)
            sweep('Condenser line',[(xx,y0+.377,h+.187),(xx,y0+.515,h+.188),(xx,y0+.627,h+.129),(near+.2,y0+.659,h+.11),(near-.037,y0+.663,h+.073),(near-.123,y0+.627,h-.151)],.036,outerframe,6,3)
        if into.random()<.75:
            x1=x-.042;y1=y-st*.288
            for sx in [-1,1]:
                for sy in [-1,1]:box('Water tank  /  stand',(x1+.563*sx,y1+.414*sy,h+.359),(.068,.069,.712),roof)
            box('Water tank',(x1,y1,h+1.027),(1.393,1.081,.948),externalwall,.094)
            for t in (-.422,0,.425):box('Tank seam',(x1-.703,y1+t,h+1.02),(.034,.022,.913),outerframe)
            rod('Vent',(x1+.134,y1+.186,h+1.445),(x1+.134,y1+.186,h+1.74),.047,tarnish)
            cyl('Rain cap',(x1+.134,y1+.186,h+1.752),.079,.03,roof,n=12)
    for o in windows:
        x,y,z=o.location
        if y<-11 or y>44:continue
        st=6.5 if x<13 else 7.3 if x<22 else 10.
        ww=st*.165;idx=windowsout.index(o.data.materials[0])
        for sg in (-1,1):
            box('Jamb',(x-.055,y+sg*ww*.5,z),(.105,.062,1.152),windowcasing)
            box('Head / sill',(x-.078,y,z+.552*sg),(.171,ww+.075,.057),outerframe)
        box('Transom',(x-.057,y,z+.261),(.058,ww,.032),outerframe)
        if into.random()<.42:
            h=into.uniform(.394,1.037)
            for i in range(8):box('Blind slat',(x-.027,y,z+.517-(i+.5)*h/8),(.022,ww-.059,h/8-.024),curtainlit[idx],rot=(0,.14,0))
        else:
            for sg in (-1,1):
                w0=ww*into.uniform(.085,.396)
                box('Drapery',(x-.022,y+sg*(ww/2-w0*.5),z),(.019,w0,1.037),curtainlit[idx])
                for j in range(3):
                    ya=y+sg*(ww/2-w0*(.127+j*.277))
                    box('Curtain pleat',(x-.034,ya,z),(.02,.019,1.037),windowcasing if j==2 and idx>1 else curtainlit[idx])
        if idx in [0,2] and into.random()<.56:
            box('Lamp pool',(x-.042,y+ww*.161,z+.155),(.016,.276,.028),lumen)
env_detail()
