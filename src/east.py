from export import *
group('220 · 东区图书馆')
# southeast elevation wraps the two surveyed central chords
p0,p1,p2=db[220]['r'][:3]
A=p2;U,V=np.subtract(p0,p2)/math.dist(p0,p2);DL=math.dist(p0,p2)
def pos(s,t):return at(A,U,V,s+DL/2,-t)
def Lb(s,t,z,w,l,h,c,m=0):localrect(A,U,V,s+DL/2,-t,z,w,l,h,c,m)
def mglass(a,b,z,h,c):
    wall(pos(a,2.09),pos(b,2.09),z,h,c,METAL)
wall(p0,p1,0,25,iron,ROCK);wall(p1,p2,0,25,iron,ROCK)
Lb(0,1.05,.01,DL+.49,2.05,24.92,(.089,.177,.245),METAL)
for a in [-1,1]:
    Lb(a*16.284,2.18,0,5.67,.46,23.21,(.317,.369,.39),ROCK)
    for j in range(6):
        for k in range(23):
            s=a*(13.844+j*.958)
            Lb(s,2.477,.11+k*1.008,.89,.19,.941,tuple(np.array([.285,.344,.375])*rr(.71,1.15)),ROCK)
            if (j*13+k*7)%5<2:Lb(s,2.593,.32+k*1.008,.425,.065,.434,(.043,.067,.09),METAL)
    Lb(a*19.37,1.518,.02,.75,3.06,25.44,white,ROCK)
    Lb(a*12.21,2.411,.007,2.344,.765,13.434,white,ROCK)
for j in range(8):
    s=(j-3.5)*2.83
    Lb(s,2.489,0,1.285,.975,12.172,white,ROCK)
    Lb(s,2.996,0,.036,.018,11.773,grey)
    pool(*pos(s,3.42),5.9,(1,.831,.64),.556)
for j in range(7):
    s=(j-3)*2.83
    for k in range(7):
        Lb(s,2.152,.373+k*1.491,1.545,.119,1.373,(.133,.291,.38),METAL)
        Lb(s,2.226,.373+k*1.491,1.537,.132,.061,grey,METAL)
    Lb(s,2.259,0,.055,.159,10.824,grey,METAL)
    Lb(s,2.248,9.746,1.573,.14,.304,(.635,.723,.652),EM)
Lb(0,2.439,10.817,26.474,1.045,2.392,white,ROCK)
Lb(0,2.477,13.211,26.718,1.131,.177,grey)
Lb(0,1.667,23.14,39.127,3.133,2.315,white,ROCK)
Lb(0,1.754,25.445,39.918,3.454,.263,grey,ROCK)
Lb(0,3.389,23.269,39.157,.087,.059,(.918,.862,.797),EM)
for i in range(19):
    s=(i-9)*1.46
    Lb(s,2.218,13.311,.071,.267,9.818,(.071,.123,.145),METAL)
    if i<18:
        for j in range(7):
            Lb(s+.732,2.12,13.407+j*1.38,1.37,.075,1.31,tuple(np.array([.112,.279,.392])*rr(.72,1.17)),METAL)
            if j in (1,4) and rr(0,1)<.47:Lb(s+.73,2.18,13.48+j*1.38,1.182,.03,.051,(.709,.67,.529),EM)
for j in range(8):Lb(0,2.185,13.398+j*1.38,26.343,.185,.066,(.139,.213,.267),METAL)
sign(*pos(0,3.009),11.37,4.83,1.15,11,(1.71,1.34,.632),atan2(U,-V)+pi)
for j in range(5):Lb(0,4.105-j*.217,.061+j*.125,27.21-.605*j,2.83-j*.454,.129,grey,ROCK)
for i in [218,219]:
    g=poly(i)
    surface(g,24.421,(.126,.248,.314),METAL)
    around(g,24.35,.923,grey,METAL,.16)
    x1,y1,x2,y2=g.bounds
    for x in np.arange(x1+.81,x2,1.392):
        r=g.intersection(LineString([(x,y1),(x,y2)]))
        if r.geom_type=='LineString' and r.length>.1:bar(r.coords[0],r.coords[-1],24.451,.091,.287,grey,METAL)
for i in range(32):
    xx,yy=1000.09,57.09
    def skypt(k,r,z):return xx+r*cos(pi*k/16),yy+r*sin(pi*k/16),z
    for j in range(6):
        r=10.42-j*1.73;z=25.53+3.22*sin(pi*j/12);z2=25.53+3.22*sin(pi*(j+1)/12)
        a,b,c,e=skypt(i,r,z),skypt(i+1,r,z),skypt(i+1,r-1.73,z2),skypt(i,r-1.73,z2)
        quad(a,b,c,e,(.123,.26,.318),METAL)
        rail(a,e,.06,grey);rail(a,b,.04,grey)
tickring(1000.09,57.09,25,10.49,.233,.529,grey)
group('245 · 西六教主楼')
box(358.109,-37.66,.75,1.4,10.34,39.49,(.189,.267,.337),METAL)
for j in range(9):box(357.31,-37.66+(j-4)*1.201,.69,.224,.118,39.84,grey,METAL)
for j in range(23):box(357.299,-37.66,.65+1.782*j,.227,10.132,.051,grey,METAL)
for s in [-1,1]:
    box(357.661,-37.66+5.12*s,.69,1.347,.762,40.811,beige,ROCK)
    box(357.048,-37.66+5.406*s,.68,.062,.104,40.8,(1.1,.673,.397),EM)
for j in range(6):box(352.768+j*.563,-37.66,.066,1.98,14.997,.14+j*.14,grey,ROCK)
box(355.782,-37.66,4.642,5.75,15.391,1.84,white,ROCK)
sign(352.823,-37.66,4.971,6.761,1.22,4,(1.591,.326,.194))
group('12   东区香樟操场')
x,y,ang=1170,131,.345
u,v=cos(ang),sin(ang)
def field(s,t):return (1170+s*u-t*v,131+s*v+t*u)
def fbox(s,t,z,w,l,h,c,m=0):box(*field(s,t),z,w,l,h,c,m,ang,False)
slab(x,y,.099,115.2,204.8,white,SPORT,ang)
for s in (-1,1):
    fbox(0,52.5*s,2.5,7.41,.093,.099,white)
    for side in (-1,1):
        fbox(side*3.66,52.5*s,.094,.093,.093,2.412,white)
        for j in range(12):fbox(side*3.66,(52.5+.157*j)*s,.094,.012,.018,2.415,white)
    for j in range(40):fbox(-3.626+j*.186,54.22*s,.106,.018,.013,2.427,white)
    for j in range(15):fbox(0,54.226*s,.157+j*.164,7.32,.014,.018,white)
    for q in ([-78,78] if s<0 else [-72,72]):
        x,y=field(51.52*s,q)
        rod((x,y,0),(x,y,21.5),.27,.123,grey,METAL,7)
        fbox(51.52*s,q,20.51,.491,5.41,2.63,iron,METAL)
        for j in range(8):
            for k in range(3):fbox(51.22*s,q+(j-3.5)*.638,20.697+.771*k,.156,.51,.565,flood,EM)
        halo(x,y,21.5,6.4,flood);pool(x,y,36,(.68,.818,1),1.032)
group('13   球场与场边围栏')
def pitch(x,y,ang):
    u,v=cos(ang),sin(ang)
    def pt(s,t):return x+u*s-v*t,y+v*s+u*t
    slab(x,y,.119,28.4,15.21,(.199,.407,.353),0,ang)
    for s in [-1,1]:
        line(pt(14*s,-7.5),pt(14*s,7.5),.131,.08,white)
        line(pt(-14,7.5*s),pt(14,7.5*s),.131,.08,white)
        slab(*pt(s*11.1,0),.127,5.77,4.91,(.584,.192,.124),0,ang)
        rod((*pt(14.61*s,0),.1),(*pt(12.96*s,0),3.28),.109,.077,grey,METAL)
        box(*pt(12.96*s,0),2.98,.111,1.83,1.23,white,0,ang)
    line(pt(0,-7.5),pt(0,7.5),.133,.083,white)
    for xx in [-8.2,0,8.2]:
        pts=[pt(xx+cos(j*pi/10)*1.82,sin(j*pi/10)*1.82) for j in range(20)]
        for a,b,*_ in edges(pts):line(a,b,.136,.075,white)
for k in [932,933,934,936,937,938,939,940,941]:
    g=poly(k);surface(g,.088,(.445,.189,.132),PL)
    x,y=db[k]['c']
    if k>=936:pitch(x,y,.118)
    else:
        for dx in [-16.3,16.3]:
            for dy in ([-32,-16,0,16,32] if k==932 else [-24,-8,8,24]):pitch(x+dx,y+dy,.014)
    around(g,.223,.072,grey,METAL,.072)
    for q in np.arange(0,g.length,22.8):
        a,b=g.exterior.interpolate(q).coords[0]
        light(a,b,6.54)
