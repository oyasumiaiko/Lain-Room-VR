"""Hand-assembled terry plush toys with seams, pads and a fine outer nap."""
section('32  •  Sill | the night shift')
def toy(name,position,angle,scale,kind,furid,pose=0,bow=False):
    with group(name,position,angle) as plush:
        plush.scale=(scale,)*3
        coat=furs[furid];limb=furs[3] if kind=='panda' else coat
        pad=furs[4] if kind=='rabbit' else furs[2]
        def velour(n,loc,rad,m,rot=(0,0,0),density=.75):
            o=sphere(n,loc,rad,m,rot,n=36,st=22,warp=.037,seed=pose+1)
            a,b,c=rad;verts=[];faces=[]
            # Small paired facets at the silhouette, not a particle dependency.
            for _ in range(round(175000*(a*b+b*c+a*c)*density)):
                z=rr(-1,1);p=rr(0,tau);s=sqrt(max(0,1-z*z));x=cos(p)*s;y=sin(p)*s
                nrm=V((x/a,y/b,z/c)).normalized();base=V((x*a,y*b,z*c))-.00087*nrm
                ort=nrm.orthogonal().normalized();q=rr(0,2*pi);u=ort*cos(q)+nrm.cross(ort)*sin(q)
                w=rr(.00014,.00038);tip=base+nrm*rr(.0012,.0033)+V((rr(-.00041,.0004),-.0004,-.00072))
                k=len(verts);verts.extend((base-u*w,base+u*w,tip));faces.append((k,k+1,k+2))
            put(n+'  /  nap',mesh(n+'  /  tufts',verts,faces,m),loc,rot)
            return o
        velour('Terry  /  torso',(0,.002,.111),(.086,.076,.105),coat,(deg(-6),0,0))
        if kind!='panda':sphere('Appliqué  /  tummy',(0,-.063,.112),(.053,.017,.063),pad,n=26,st=16,warp=.02)
        for s in (-1,1):
            velour('Terry  /  haunch',(s*.074,-.057,.047),(.047,.072,.044),limb,(deg(9),s*.13,s*.281),.63)
            sphere('Felt  /  sole',(s*.084,-.117,.055),(.032,.013,.031),pad,(deg(-14),s*.15,s*.23),n=22,st=14)
            for k in range(3):
                sphere('Toe',(s*.084+(k-1)*.013,-.128,.064+.004*(k==1)),(.004,.0025,.0046),limb,n=12,st=7)
            velour('Terry  /  foreleg',(s*.081,-.028,.129),(.031,.039,.066),limb,(deg(-26+pose*s*4),-s*.278,s*.12),.63)
        sweep('Embroidery  /  side seam',[(.088*cos(t),.076*sin(t),.107+.002*sin(5*t)) for t in [j*tau/36 for j in range(37)]],.00091,thread,5,0)
        with group('Head',(0,-.005,.232),(deg(4+pose),deg(6*pose),deg(-6*pose))):
            velour('Terry  /  head',(0,0,0),(.100,.084,.09),coat,density=1.18)
            for s in (-1,1):
                if kind=='rabbit':
                    with group('Velveteen ear',(s*.042,.002,.129),(deg(-14+4*s*pose),s*.246,0)):
                        velour('Long ear',(0,0,0),(.027,.023,.088),coat,density=.66)
                        sphere('Ear  /  lining',(0,-.016,.003),(.015,.0084,.067),furs[4],n=27)
                else:
                    velour('Round ear',(s*.074,.002,.064),(.039,.025,.04),limb,(0,s*.2,s*.25),.7)
                    sphere('Ear  /  lining',(s*.077,-.018,.065),(.021,.011,.023),pad,(0,s*.2,s*.21),n=18,st=12)
                if kind=='panda':sphere('Eye  /  mask',(s*.046,-.069,.007),(.026,.014,.037),limb,(deg(2),s*.59,s*.26))
                sphere('Glass bead  /  eye',(s*.043,-.077,.01),(.0082,.0084,.0087),eyemat,n=20,st=14)
                sphere('Glass bead  /  pinpoint',(s*.043+.002,-.0846,.013),.00145,ivory,n=9,st=6)
            sphere('Soft muzzle',(0,-.076,-.022),(.045,.028,.032),pad,n=32,st=16,warp=.027)
            sphere('Velvet nose',(0,-.103,-.011),(.013,.0065,.0081),thread,n=20)
            for s in [-1,1]:sweep('Embroidered smile',[(0,-.104,-.016),(0,-.104,-.028),(s*.012,-.102,-.032),(s*.019,-.099,-.026)],.00117,thread,6,4)
            sweep('Forehead seam',[(.002*sin(j*.7),-.0846*cos(j*.074),.0904*sin(j*.074)) for j in range(3,33)],.00074,limb,5,0)
        if bow:
            torus('Ribbon  /  collar',(0,0,.169),.074,.005,ribbon,n=28)
            for s in (-1,1):
                sphere('Ribbon  /  bow',(s*.022,-.079,.166),(.027,.012,.017),ribbon,(s*.241,-s*.268,.01))
                box('Ribbon  /  tail',(s*.014,-.081,.144),(.014,.004,.049),ribbon,.0016,rot=(.24,-s*.35,.10))
            sphere('Ribbon  /  knot',(0,-.089,.167),(.011,.01,.013),ribbon,n=16)
        box('Tag',(.09,.006,.061),(.027,.024,.002),paper,.0006,rot=(.12,.17,.09))
# Front faces into the room, bodies rest on the sill rather than hovering over it.
for name,y,angle,scale,kind,idx,pose,bow in [
('01  •  Taro',.137,-1.191,.882,'bear',5,-2,True),
('02  •  Little bear',.448,-1.552,.669,'bear',1,1,False),
('03  •  Mugi',.863,-1.287,1.059,'rabbit',2,1,True),
('04  •  Panda',1.172,-.948,.865,'panda',2,-2,False),
('05  •  Cinnamon',1.649,-1.474,1.121,'bear',0,1,True)]:
    toy(name,(1.98+.023*sin(y*9.11),y,1.0377),angle,scale,kind,idx,pose,bow)
# A small piece of scattered sky light under the casement, facing the dark sides of the toys.
area('Sill  /  blue bounce',(1.458,.541,1.594),(1.977,1.027,1.173),.87,1.47,'abc3e4',.302)
