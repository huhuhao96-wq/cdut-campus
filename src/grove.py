from anchors import *
group('06   Planting')
def tree(x,y,h=11,conifer=False,sparse=False):
    brown=(.27,.223,.163);r=h*.402
    rod((x,y,0),(x,y,h*.82),h*.018,h*.005,brown,BARK)
    if not sparse:rod((x,y,0),(x,y,1.17),h*.0184,h*.016,white)
    C=pick([(.18,.43,.217),(.34,.483,.196),(.107,.31,.242),(.26,.415,.183)])
    for j in range(3 if sparse else (9 if conifer else 6)):
        a=2.4*j+x
        k=rr(.32,.72)*r if j>0 else 0
        p,q,z=x+k*cos(a),y+k*sin(a),h*(.88 if j==0 else rr(.53,.79))
        if conifer:p,q,z,k=x,y,h*(.29+j*.086),r*(.9-j*.079)
        elif not sparse:rod((x,y,.32*h),(p,q,z),h*.009,.032,brown,BARK,4)
        for i in range(3 if sparse else 4):
            angle=i*2.21+a
            l=(k*1.31 if conifer else r*(1.35 if sparse else .98))*rr(.83,1.08);w=l*cos(angle);v=l*sin(angle);t=(.36*r if conifer else .852*l)
            quad((p-w,q-v,z-t),(p+w,q+v,z-t),(p+w*.76,q+v*.76,z+t),(p-w*.76,q-v*.76,z+t),C,LEAF)
def hedge(x,y,h=1):
    for a in (0,2,4):
        dx,dy=1.21*h*cos(a+y),1.21*h*sin(a+y)
        wall((x-dx,y-dy),(x+dx,y+dy),-.48*h,1.83*h,(.24,.405,.161),LEAF)
for s in [-1,1]:
    for x in range(-299,-161,16):
        y=-12+s*8.57
        light(x,y,5.82)
        box(x,y-1.45*s,5.33,.066,2.96,.082,iron,METAL)
        box(x,y-2.86*s,5.29,.49,.71,.132,iron,METAL)
        box(x,y-2.86*s,5.19,.454,.59,.11,warm,EM)
        halo(x,y-2.86*s,5.18,1.62,warm)
        pool(x,y-2.86*s,6.34,e=.46)
        for t in [-1,1]:
            tree(x+t*4.61,y+s*(4.8 if x==-299 else 2.7),rr(8.72,11) if x==-299 else rr(9.72,14))
            for k in range(4):hedge(x+t*(1.7+1.74*k),y+s*.95,.89)
        box(x+6,y-.34*s,.0,2.82,.63,.51,(.43,.264,.15),WOOD)
        box(x+6,y-.06*s,.5,2.82,.15,.465,(.49,.289,.144),WOOD)
    for x in [-10,-2,7]:tree(x,-12+s*16.3,15,True)
for x,y in [(151,-11),(158,-15),(146,-24),(159,-21),(143,-13),(151,-8)]:
    tree(x,y,rr(7,11),True)
    pool(x,y,6,e=.96)
for x in (198,215,229,255,283,305):
    for y in (-50,22):
        tree(x,y,rr(8,13));light(x-3,y)
group('07   Walking students')
# pedestrian silhouettes and street furniture
for j in range(26):
    x=rr(-299,-177);y=-12+pick([-1,1])*rr(6.71,7.53)
    c=pick([brick,grey,beige,iron,(.34,.44,.55)]);h=rr(.93,1.09)
    start=len(groups.get(('07   Walking students',0),[]))
    for s in [-1,1]:
        rod((x+.17*s,y+.122*s,.08),(x,y+.094*s,.94*h),.061,.083,coal)
        rod((x-.108*s,y+.251*s,.92*h),(x,y+.196*s,1.41*h),.054,.073,c)
    rod((x,y,.87*h),(x,y,1.466*h),.181,.219,c)
    rod((x,y,1.461*h),(x,y,1.734*h),.11,.141,(.74,.513,.323))
    rod((x,y,1.634*h),(x,y,1.816*h),.155,.093,coal)
    slab(x,y,.079,.92,1.09,(.113,.106,.132))
    buf=groups['07   Walking students',0]
    for jj in range(start,len(buf)):
        k=jj-start
        part=[1,2,3,4,5,5,5,6][min(7,k//5)] if k<35 else 6
        buf[jj]=buf[jj][:-1]+(100+10*j+part,)
group('07   Avenue details')
for x in [-301,-269,-237,-205,-173]:
    for s in [-1,1]:
        y=-12+8.55*s
        wall((x,y-.06),(x,y+1.1*s),2.62,2.61,(.48,.039,.028))
        box(x,y+.54*s,5.19,.05,1.18,.055,gold)
        for j in range(2):
            box(x,y+.52*s,2.77+j*.045,.056,1.09,.022,(1.09,.62,.26),EM)
        for j in range(10):
            a,b=j*pi/5,(j+1)*pi/5
            wall((x-.016,y+s*.52+.245*cos(a)),(x-.016,y+s*.52+.245*cos(b)),4.226+.245*sin(a),.053,(1.13,.796,.37),EM)
for i in range(16):
    for j in range(6):
        y=121+j*17
        box(-196.79-.78*i,y,.611+i*.39,.111,15,.397,[(.23,.36,.62),(.63,.73,.75)][(j+i//4)%2])
for k in range(4):
    x,s=[(-298,1),(-270,-1),(-235,1),(-199,-1)][k]
    y=-12+9.31*s
    for a in range(7):
        u=x+a*.64
        for v in [-.545,.545]:
            rod((u,y+v,.06),(u,y+v,.74),.12,.113,coal,METAL,6)
        box(u,y,.57,.403,1.38,.343,pick([grey,brick,beige,iron]),METAL)
        box(u,y,.93,.419,.769,.119,coal)
