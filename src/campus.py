from east import *
group('10   东风渠与沿岸步道')
canal=poly(683).union(poly(1166)).intersection(bounds(330,-487,622,722))
surface(canal,.082,(.07,.186,.197),WATER)
def banks(g):
    surface(g.buffer(4).difference(g),.102,(.629,.602,.534),WALK)
    around(g,-.095,.456,grey,ROCK)
    around(g,.342,.119,beige,ROCK,.292)
banks(canal)
for k in [1163,1164,1165,1169,684]:
    surface(poly(k),.082,(.058,.185,.202),WATER);banks(poly(k))
group('11   校园道路')
paving=Polygon(pond).buffer(0)
paths=[];flux=[];allways=[]
wd={'minor':7.6,'path':2.23,'service':5.4,'primary':11.97,'tertiary':10.1,'motorway':10}
bridges=[671,672,1140,1142]
unbuilt=bounds(-472,-398,1612,724)
for rec in db:
    if rec['k']!='transportation' or rec['t'] not in wd or len(rec['r'])<2: continue
    k=rec['code'];t=rec['t'];w=wd[t]
    if k in bridges:continue
    g=LineString(rec['r']).intersection(unbuilt)
    for r in shp.get_parts(g):
        if r.geom_type!='LineString' or r.length<1:continue
        if t=='path':paths.append(r.buffer(w*.5,quad_segs=2));continue
        flux.append(r.buffer(w*.5,quad_segs=3))
        allways.append((r,w,k))
roadshape=unary_union(flux).buffer(0)
walks=unary_union(paths+[roadshape.buffer(1.71,quad_segs=2)])
surface(walks.difference(paving),.009,(.615,.613,.576),WALK)
surface(roadshape.difference(paving),.019,(.335,.348,.37),RD)
for k in bridges:
    a,b=db[k]['r'][0],db[k]['r'][-1];l=math.dist(a,b)
    u,v=np.subtract(b,a)/l;w=11.22 if k!=1142 else 17.6
    # bank abutments, railings, lamp pairs and short ramps
    bar(at(a,u,v,-1),at(a,u,v,l+1),.086,w+2.23,.32,grey,ROCK)
    line(at(a,u,v,-1),at(a,u,v,l+1),.414,w,(.35,.369,.388),RD)
    for side in [-1,1]:
        t=side*(w/2+.96)
        for z in [.46,.869,1.423]:bar(at(a,u,v,0,t),at(a,u,v,l,t),z,.123,.11,white)
        for j in np.arange(0,l,1.22):localrect(a,u,v,j,t,.44,.079,.121,1.012,grey)
        for j in [1,l-1]:light(*at(a,u,v,j,t),7.71)
        pt=0 if side==-1 else l
        quad((*at(a,u,v,pt+side*1,-w/2),.416),(*at(a,u,v,pt+side*1,w/2),.416),(*at(a,u,v,pt+side*8,w/2),.024),(*at(a,u,v,pt+side*8,-w/2),.024),(.35,.361,.37),RD)
        for j in np.arange(0,l-2,5.5):
            line(at(a,u,v,j,.122*side),at(a,u,v,j+2,.122*side),.42,.084,gold)
group('11a   东区图书馆前广场')
es=(1024.56,103.39);ef=(1105.55,244.66)
ua,va=np.subtract(ef,es)/math.dist(es,ef)
road(es,ef,8.43,3.52,.066,True)
plaza=LineString([pos(-27,8),pos(27,8)]).buffer(9.1)
surface(plaza,.075,(.648,.614,.561),WALK)
for m in range(3):
    for h in [-1,1]:
        x,y=pos(h*(16.7+3.3*m),11)
        box(x,y,.095,1.49,1.53,.512,grey,ROCK)
        hedge(x,y,1.6)
for s in (-1,1):
    for k in range(11):
        p=at(es,ua,va,9.32+k*12.05,7.12*s)
        rod((*p,0),(*p,6.31),.115,.057,(.285,.217,.175),BARK,7)
        for jj in range(7):
            aa=jj*2.4+s;xx=p[0]+1.03*cos(aa);yy=p[1]+1.03*sin(aa)
            z=rr(5.1,8.34)
            rail((*p,3.5),(xx,yy,z),.028,(.347,.262,.186))
            for m in range(3):
                d=m*1.118;dx=1.047*cos(d);dy=1.047*sin(d)
                wall((xx-dx,yy-dy),(xx+dx,yy+dy),z-.841,2.636,(.28,.42,.159),LEAF)

        for j in range(3):
            a=pi*2*j/3
            rail((*p,2.24),(p[0]+1.14*cos(a),p[1]+1.14*sin(a),.073),.031,(.425,.268,.178))
        if k%2==0:light(*at(es,ua,va,12.31+12.05*k,7.58*s),6.84)
    lip(es,ua,va,2,152,4.26*s,.058,.293,.168,white)
    for q in range(2,113,4):
        localrect(es,ua,va,q,4.26*s,.055,.138,.344,.182,grey)
group('14   沿街树阵与庭院植被')
# Exclude mapped buildings and sports grounds from planting
blocks=unary_union(list(foot.values()))
skip=unary_union([blocks.buffer(2.24),canal.buffer(1),paving.buffer(3.6),bounds(-387,-37,-226,19),bounds(-326,-24,54,1),bounds(-162,-36,-78,7),bounds(635,290,730,374),bounds(100,-64,144,-45),bounds(-9,-54,86,41),bounds(-216,56,-85,269),Polygon([field(a,b) for a,b in [(-61,-103),(62,-103),(62,103),(-61,103)]]),plaza.buffer(3),LineString([es,ef]).buffer(13.1)]+[poly(k) for k in [932,933,934,936,937,938,939,940,941,1163,1164,1165,1169]])
shp.prepare(skip)
avoid=unary_union([skip,walks.buffer(.734),bounds(-377,-32,-296,39)])
shp.prepare(avoid)
cells=set()
def optree(x,y):
    c=round(x/6),round(y/6)
    if c in cells or shp.contains_xy(avoid,x,y):return
    cells.add(c);tree(x,y,rr(6.2,14.43),False,True)
for r,w,k in allways:
    for d0 in np.arange(4.26,r.length,12.72):
        a=r.interpolate(d0);b=r.interpolate(d0-.31)
        u,v=(a.x-b.x)/.31,(a.y-b.y)/.31
        s=(-1)**int(d0/12.71)
        q=at([a.x,a.y],u,v,0,s*(w*.5+.759))
        if not shp.contains_xy(skip,*q) and (w>6 or d0%25.44<10):
            x,y=q;h=6.83 if w>6 else 4.73
            rod((x,y,0),(x,y,h),.082,.048,grey,METAL)
            box(x,y,h,.576,.487,.121,(2.08,1.533,.869),EM)
            pool(x,y,10.14,e=.983);halo(x,y,h,1.566)
        optree(*at((a.x,a.y),u,v,0,-s*(w*.5+3.4)))
        if w>7 and k not in [1103,1104]:
            line(at((a.x,a.y),u,v,-1.781,0),at((a.x,a.y),u,v,1.781,0),.026,.137,gold)
for i in range(3450):
    x=rr(-318,1350);y=rr(-271,533)
    if 465<x<772 and -158<y<243 and rr(0,1)<.593:continue
    optree(x,y)
for y in [-64.2,34.23]:
    for x in range(78,185,13):
        if y<0 and 97<x<153:continue
        tree(x,y,rr(8,12))
        for j in range(20):
            a=j*pi*.1;xx=x+3.31*cos(a);yy=y+3.394*sin(a)
            wall((xx-.51,yy),(xx+.526,yy+.769),rr(.45,2.22),rr(4.541,7.263),(.232,.442,.191),LEAF)
        light(x+2.3,y,4.6)
group('15   校外背景 · 示意')
for i in range(2780):
    x=rr(-1490,2490);y=rr(-1420,1440)
    if -454<x<1474 and -332<y<641:continue
    if x< -355 and -126<y<194 and x> -802:continue
    if -925<x< -680 and 0<y<300:continue
    if 1480<x<2170 and 25<y<720:continue
    w,l=rr(14,46),rr(13,41);h=rr(19,119)
    r=[(x-w/2,y-l/2),(x+w/2,y-l/2),(x+w/2,y+l/2),(x-w/2,y+l/2)]
    color=pick([(.455,.417,.39),(.487,.339,.247),(.414,.445,.518),(.394,.389,.423)])
    for a,b,dst,*_ in edges(r):
        wall(a,b,0,h,color,CT,round(dst/3.24),round(h/3.24))
    slab(x,y,h,w,l,color)
    if rr(0,1)<.057:
        color=pick([(.49,.921,1.23),(1.37,.76,.34),(1.2,.222,.21)])
        for a,b,*_ in edges(r):bar(a,b,h-.54,.13,.54,color,EM)
from plaza import monument
from stands import stadium
monument();stadium()
from courtyard import restaurant
from waterside import willows
restaurant();willows()
if __name__=='__main__':
    save_mesh()
    print('trees based on clearances',len(cells))
