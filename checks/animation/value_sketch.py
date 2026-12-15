"""只用于最早的灯色检验；这几个粗块不是交付模型。"""
def apply(c):
    h=c.h;m=c.m
    c.use('Blocking only')
    h.box('Cooler mass',(-.952,1.031,.58),(.96,.82,1.03),m['cream'],.060)
    h.cyl('Latched dark circular silhouette',(-.96,.606,.564),.346,.072,m['hardblack'],'Y',72,.009)
    h.torus('Cream cast lip',(-.96,.559,.564),.317,.042,m['cream_rim'],'Y',64)
    for j in range(7):
        h.box('Graphic line',(-.96,.532,.383+j*.038),(.40+.031*j,.034,.018),m['cream_side'],.003,rot=(.25,0,0))
    h.box('Monitor block',(-.96,.88,1.26),(.406,.394,.31),m['slate'],.025)
    h.box('Painted display',(-.96,.667,1.258),(.314,.028,.215),m['navy'],.027)
    for i in range(8):h.box('Waveform hint',(-1.079+i*.035,.646,1.222+(i%5)*.025),(.024,.006,.017),m['cyan'])
    stk=[(-1.7,1.46,.90),(-1.65,1.53,1.06),(-1.67,1.56,1.21),(-1.73,1.57,1.37),(-1.70,1.58,1.64),
         (.141,1.64,.54),(.12,1.70,.76),(.17,1.82,1.14),(.37,1.96,1.534),(1.31,1.57,.41),(1.36,1.62,.63)]
    for i,p in enumerate(stk):h.box('Stack shape',p,(.52,.52,.20 if i<4 else .39),m['steel_dark' if i%3 else 'slate'],.018,rot=.018*i-.093)
    h.box('Sideways CRT',(1.36,1.64,.97),(.38,.39,.37),m['ink'],.026,rot=-.36)
    h.box('Sideways CRT luminous rectangle',(1.30,1.437,.90),(.23,.019,.196),m['cyan'],.018,rot=-.36)
    h.box('Main field',(.18,1.786,1.14),(.37,.021,.202),m['cyan_dim'],.014)
    h.box('Upper field',(.38,1.687,1.58),(.24,.023,.14),m['cyan_trace'],.017)
    for i in range(10):
        h.box('Left indexing front',(stk[i][0]+.19,stk[i][1]-.268,stk[i][2]),(.011,.007,.013),m['amber_led' if i%2 else 'green_dim'],.004)
    h.sweep('Left canopy with a thick shadow',[(-1.83,-2.04,2.43),(-1.67,-1.61,2.06),(-1.43,-.99,2.14),(-1.38,-.28,2.4),(-1.5,.59,2.35),(-1.65,1.42,1.63)],.095,m['wire2'],14,7)
    h.sweep('Swept west switchback',[(-1.58,-2.00,.05),(-1.41,-1.12,.083),(-1.09,-.46,.039),(-.84,-.35,.039),(-.64,.244,.047),(-.86,.66,.27)],.056,m['wire'],16,7)
    h.sweep('Deep right halo',[ (1.78,-1.63,2.41),(1.67,-.55,2.45),(1.559,.30,2.36),(1.55,1.23,2.23),(1.46,1.89,1.28)],.082,m['ink'],16,8)
