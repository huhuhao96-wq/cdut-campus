from grove import *
def nsp(a,b,n):return np.linspace(a,b,n)
group('01c   校名石与门廊')
# Inscribed standing stone in the landscaped forecourt on the gate's right
x,y=-329.5,14.65
for j in range(3):
    g=roundzone(x,y,6.2-j*.71)
    surface(g,.19+j*.13,[(.29,.384,.21),(.46,.149,.103),(.236,.45,.188)][j],GR)
    around(g,.043+j*.13,.16,grey if j==0 else (.197,.286,.087),ROCK)
for i in range(30):
    a=i*2*pi/30;hedge(x+5.24*cos(a),y+5.24*sin(a),.635)
stone=[(-.86,-1.18),(-.91,1.07),(-.5,1.55),(.87,1.42),(1.07,.81),(.89,-1.18),(.53,-1.41),(-.56,-1.42)]
r0=[(x+a*1.32,y+b*1.2,.36) for a,b in stone]
rock=(.76,.627,.45)
for z,s in [(1.4,1.18),(5.1,1.073),(6.24,1.),(6.45,.8)]:
    r1=[(x+a*s,y+b*s,z+.044*sin(i*9)) for i,(a,b) in enumerate(stone)]
    for i in range(8):quad(r0[i-1],r0[i],r1[i],r1[i-1],rock,ROCK)
    r0=r1
surface(Polygon([(v[0],v[1]) for v in r0]),6.449,rock,ROCK)
X=x-1.31
quad((X,y-.574,5.996),(X,y-.574,.88),(X,y+.574,.88),(X,y+.574,5.996),(1.33,.069,.035),TEXT,1,1,5)
for s in [-1,1]:pool(x-1.7,y+s,3.6,e=1.6)
# Detailed building inventory. Each code refers to one projected polygon from OpenFreeMap.
levels={19:3,21:3,22:2,43:5,45:5,46:5,77:4,83:3,84:6,87:6,94:6,105:4,106:4,107:4,108:4,109:4,110:4,111:6,112:3,113:4,125:2,134:4,155:4,215:5,220:5,694:3,695:5,696:4,697:1,704:2,814:3,780:7,781:7,782:7,790:7,793:2,1204:5}
for k in [795,796,797,798,803,804,1173,1174,1175,1176,1181,1183,1184]:levels[k]=6
for k in [1182]:levels[k]=3
names={191:'东区教学楼东北翼',156:'东区教学楼东南翼',105:'西门北侧综合楼',246:'综合楼塔楼',106:'芙蓉食堂',134:'行政楼',213:'西六教北翼',214:'西六教南翼',245:'西六教主楼',222:'南翼楼',223:'北翼楼',43:'材料学院附近',87:'东区教学楼北组团',111:'东区教学楼东翼',212:'东区教学楼西翼',220:'东区图书馆',173:'传播学院附近圆厅',696:'体育学院',832:'操场东侧连廊',814:'银杏餐厅',793:'珙桐花园餐厅',1182:'香樟餐厅',208:'商学院附近',830:'地灾实验楼',125:'香樟看台'}
for k in [780,781,782,790]:names[k]='银杏园'
for k in [795,796,797,798,803,804]:names[k]='珙桐园'
for k in [1173,1174,1175,1176,1181,1183,1184]:names[k]='香樟园'
for k in [841,842]:names[k]='松林园'
codes=[19,21,22,43,45,46,*range(47,87),87,89,90,92,93,94,105,106,107,108,109,111,112,113,114,124,125,126,127,134,138,139,148,149,154,156,157,160,*range(161,191),191,197,198,200,201,202,204,205,206,207,208,209,210,211,212,213,214,220,222,223,227,228,229,230,231,233,245,246,694,695,696,697,704,780,781,782,785,786,787,789,790,791,792,793,795,796,797,798,803,804,811,813,814,830,832,835,836,837,841,842,*range(866,882),884,887,888,889,890,891,892,*range(1173,1187)]
holes={87:[88],220:[218,219,221],832:[833,834],841:[194],842:[843]}
def zone(k):
    b=db[k]
    sh=poly(k)
    for h in holes.get(k,[]):sh=sh.difference(poly(h))
    if k==832:sh=sh.difference(unary_union([poly(j) for j in [835,836,837,811,813]]))
    if k==105:sh=sh.difference(poly(246))
    if k==111:sh=sh.difference(unary_union([poly(212),poly(191),poly(156)]))
    if k==45:sh=sh.difference(poly(788))
    return sh
codes.remove(231)
codes.append(883)
codes.remove(233);codes.append(882)
codes=sorted(set(codes))
foot={k:zone(k) for k in codes if db[k]['area']>60}
heights={};notes=[]
def facade(bid,shape,h,N,style):
    deep=bid in [222,223,245,213,214,87,111,212,191,156,220,105,246,696,134,43,112,106,832,835,836,837,208,173]
    dorm=style==4
    color=[(.797,.722,.598),(.842,.639,.369),(.62,.294,.196),(.784,.771,.726),(.816,.574,.443),(.889,.889,.846)][style]
    isEast=bid in (87,111,191,156,212,220)
    for g in parts(shape):
        surface(g,h,(.36,.411,.449),ROOF)
        for ri,ring in enumerate(rings(g)):
            for a,b,l,u,v in edges(ring):
                repeat=max(1,round(l/(3.61 if not dorm else 3.28)))
                mainlib=(bid==220 and ri==0)
                if mainlib and min(a[0],b[0])>990 and max(a[0],b[0])<1042 and min(a[1],b[1])>68:continue
                if l<2.9 or bid in [811,813,697,125]:
                    wall(a,b,.0,h,color,ROCK,l,h)
                else:
                    wall(a,b,-.036,h+.036,color,WIN,repeat,N)
                bar(a,b,h-.197,.426,.508,white,ROCK)
                if ri>0:continue
                bar(a,b,.042,.36,.752 if deep else .45,(.382,.388,.391),ROCK)
                if l>3 and (deep or dorm and l>22 or isEast):
                    lampflat(a,b,h+.25,.077 if deep else .053,(1.305,.85,.467) if not dorm else (.906,.692,.517))
                if l<4:continue
                if bid==220:
                    # Full-height pale stone piers, recessed windows and intermediate ledges
                    for j in range(repeat+1):
                        localrect(a,u,v,j*l/repeat,.135,0,1.57,.928,h-.06,white,ROCK)
                    for z in (4.95,9.83,14.8,19.54,24.38):
                        lip(a,u,v,0,l,.18,z,.63,1.2 if z>24 else .43,white,ROCK)
                    continue
                if (deep or isEast) and l>4:
                    for j in range(1,N):
                        lip(a,u,v,0,l,.103,j*h/N-.06,.369,.165,white)
                        lip(a,u,v,0,l,.113,j*h/N-.19,.32,.058,grey)
                    for j in range(0,repeat+1,2 if not isEast else 1):
                        localrect(a,u,v,j*l/repeat,.09,.25,.29 if not isEast else .691,.49,h-.27,white,ROCK)
                    if l>11:
                        for j in range(0,repeat,2):
                            if bid not in [222,223,213,214,245,43,106,835,836,837]:continue
                            s=(j+.16)*l/repeat
                            localrect(a,u,v,s,.263,0,.111,.134,h+.28,grey,METAL)
                            for j2 in range(1,N,2):
                                z=(j2+.125)*h/N
                                localrect(a,u,v,s+.817,.313,z,.91,.46,.563,(.874,.832,.72),METAL)
                                localrect(a,u,v,s+.716,.558,z+.049,.583,.063,.459,(.378,.44,.464),METAL)
                    for j in np.arange(2.5,l,12):pool(*at(a,u,v,j,1.2),5.05,e=.596)
                elif dorm and l>15:
                    for j in range(1,N):
                        z=j*h/N
                        lip(a,u,v,0,l,.26,z,.796,.107,beige)
                        lip(a,u,v,0,l,.627,z+.847,.067,.092,grey,METAL)
                    for j in range(0,repeat+1,2):localrect(a,u,v,j*l/repeat,.313,0,.195,.757,h,beige)
                elif l>11:
                    lip(a,u,v,0,l,.11,3.64,.47,.227,beige)
                    for j in np.arange(3,l,13.5):localrect(a,u,v,j,.107,0,.26,.35,h,white)
            if ri>0:continue
            a,b,l,u,v=max(edges(ring),key=lambda a:a[2])
            if l>16 and bid not in (220,87,125,212,111,191,156,105,246):
                w=4.62 if dorm else 6.32
                for j in range(4):localrect(a,u,v,l/2,1.92-j*.39,.023,w+.55-j*.17,1.27,.117*(j+1),grey)
                localrect(a,u,v,l/2,.27,.45,w,.59,2.91,iron,METAL)
                for k in range(1,7):localrect(a,u,v,l/2+w*(k/7-.5),.577,.43,.072,.089,2.798,beige,METAL)
                localrect(a,u,v,l/2,1.17,3.39,w+.6,2.63,.23,white,ROCK)
                localrect(a,u,v,l/2,2.371,3.32,w+.6,.19,.074,(1.47,.9,.397),EM)
                pool(*at(a,u,v,l/2,3.1),6,e=.863)
            if l>24 and bid!=220:
                x,y=at(a,u,v,l*.5,-4.4)
                if g.contains(Point(x,y)):
                    localrect(a,u,v,l/2,-4.42,h,6.14,4.36,1.992,(.577,.592,.585),ROCK)
                    localrect(a,u,v,l/2,-4.42,h+1.992,6.437,4.703,.21,grey)
                    for j in [-1,1]:
                        localrect(a,u,v,l/2+j*2.129,-4.42,h+2.2,1.34,1.363,.549,iron,METAL)
            if bid in [134,112] and l>20:
                # red tiled roof of the north bank building
                pts=np.array(g.minimum_rotated_rectangle.exterior.coords)[:4]
                if np.linalg.norm(pts[0]-pts[1])<np.linalg.norm(pts[1]-pts[2]):pts=np.roll(pts,1,axis=0)
                x,y,z,t=pts;mid=(x+t)/2;end=(y+z)/2
                for A,B in [(x,y),(t,z)]:quad((*A,h+.33),(*B,h+.33),(*end,h+3.05),(*mid,h+3.05),(.651,.242,.151),ROOF)
                bar(mid,end,h+3.02,.28,.24,brick)
for k,sh in foot.items():
    if sh.area<.08: continue
    b=db[k];h=b['h']
    if k in levels:
        h=round(levels[k]*3.57+.82,2) if h<=8 else h
    if k==125:h=14.35
    if k==793:h=8.41
    if k in [1177,1178,1179,1180]:h=13.5
    if k in [109,107,108]:h=14.4
    if k in (191,212,156):h=22.24
    N=levels.get(k,max(1,round(h/3.55)))
    name=names.get(k,'东区' if b['c'][0]>466 else '西区')
    group(('%03d'%k)+' · '+name)
    typ=5 if k in [87,111,191,156,212,220] else 1 if k in (213,214,245) else 2 if k in [134,112,106,696,107,109] else 3 if k in [222,223,173,246,105] else 4 if k in (780,781,782,790,795,796,797,798,803,804,841,842,1173,1174,1175,1176,1181,1183,1184) or 866<=k<=892 else 0
    heights[k]=h
    if k not in (125,793):facade(k,sh,h,N,typ)
    notes.append((k,name,b['c'][0],b['c'][1],round(sh.area,1),h,N,'街区模型估高' if h==b['h'] else '层数与外观推算'))
print('building footprint records',len(notes))
