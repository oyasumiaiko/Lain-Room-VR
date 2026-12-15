import bpy,sys
from mathutils import Vector as V
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'/'refine'))
import coolant as c
for n,r,p,_,a in c.ROUTES:
    line=c.rail(bpy.data.objects[n],32); k=5; rec=[]
    for i in range(k,len(line)-k):
        A,B,C=line[i-k],line[i],line[i+k]; d1=B-A; d2=C-B; d3=C-A
        rho=d1.length*d2.length*d3.length/max(2.*d1.cross(d2).length,1e-12)
        rec.append((round(rho,4),i,tuple(round(v,3) for v in B)))
    print(n, "radius",r, "minimum sampled bend radii", sorted(rec)[:6])
