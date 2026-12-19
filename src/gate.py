from building import *
X=-317.44;Y=-9.74
pearl=(1.54,1.351,1.216); luminous=(2.4,2.14,2.06);greyrock=(.639,.593,.528)
def rail(a,b,w,C=iron):
    x,y,z=a;xx,yy,zz=b
    l=hypot(xx-x,yy-y)
    dx=(yy-y)*w/l;dy=(x-xx)*w/l
    for k in [-1,1]:
        quad((x+dx*k,y+dy*k,z-w),(xx+dx*k,yy+dy*k,zz-w),(xx+dx*k,yy+dy*k,zz+w),(x+dx*k,y+dy*k,z+w),C,METAL)
        quad((x-dx,y-dy,z+k*w),(xx-dx,yy-dy,zz+k*w),(xx+dx,yy+dy,zz+k*w),(x+dx,y+dy,z+k*w),C,METAL)
group('01a   西门双塔 · 石材与灯带')
for s in [-1,1]:
    y=Y+s*10.54
    box(X,y,.0,4.94,5.1,1.87,greyrock,ROCK)
    for row in range(5):
        for j in range(7):
            dy=2.515/3*(j-3)+(.383 if row%2 else -.031)
            b0=max(-2.53,dy-.402);b1=min(2.53,dy+.404)
            if b1>b0:box(X-2.48,y+(b0+b1)/2,.1+row*.314,.139,b1-b0,.302,tuple(rr(.76,1.16)*np.array(greyrock)),ROCK)
    for z,h,l,w,c in [ (1.61,.078,5.33,5.24,white),(1.692,.351,5.22,5.11,greyrock),(2.043,4.53,4.993,4.85,beige),(6.567,.108,5.106,5,white),(6.678,.123,5.22,5.06,grey),(6.801,.231,5.368,5.195,beige),(7.032,.129,5.47,5.35,white),(7.162,.263,5.14,5.06,greyrock),(7.43,1.67,4.96,4.866,beige),(9.10,.132,5.202,5.095,white),(9.232,.126,5.387,5.288,greyrock),(9.36,.102,5.485,5.39,white)]:
        box(X,y,z,w,l,h,c,ROCK)
    for z,w,l in [(1.58,5.255,5.355),(6.56,5.13,5.151),(6.839,5.24,5.39),(7.064,5.366,5.495),(9.086,5.127,5.225)]:
        box(X,y,z,w,l,.027,(.996,.917,.82),EM)
    box(X-2.449,y,2.032,.057,.606,4.048,(.681,.595,.459),ROCK)
    for side in (-1,1):
        box(X-2.526,y+side*.328,2.049,.035,.033,4.021,(1.,.882,.75),EM)
        box(X-2.462,y+side*1.22,2.04,.141,1.742,4.528,(.968,.846,.661),ROCK)
        box(X-2.448,y+side*1.836,7.433,.105,.036,1.7,grey)
        box(X-2.538,y+side*1.219,6.102,.027,1.736,.029,grey)
        pool(X-2.78,y+side*1.63,4.34,(1,.83,.638),.981)
    box(X-2.459,y,6.07,.146,.724,.496,beige,ROCK)
    if s<0:sign(X-2.58,y,7.844,3.18,.833,0,luminous)
    else:
        sign(X-2.58,y,8.26,3.274,.343,1,luminous)
        sign(X-2.58,y,7.819,2.544,.322,2,luminous)
    # yellow concertina barrier stored next to the granite base
    for z in (.186,1.14):box(X-2.947,y,z,.083,3.52,.054,gold,METAL)
    for j in range(7):
        yy=y-1.664+j*.552
        if j<6:
            rail((X-2.93,yy,.205),(X-2.93,yy+.558,1.14),.026,gold)
            rail((X-2.952,yy,1.14),(X-2.952,yy+.558,.205),.023,iron)
        if j%2==0:box(X-2.923,yy,.054,.31,.085,.135,coal)
    box(X-2.945,y,1.19,.064,3.54,.024,(.794,.637,.381),EM)
    # pedestrian passage and curved canopy
    yc=Y+s*15.36
    for j in range(12):
        dy=(j-6)*.386;dy2=dy+.386
        a=4.152-dy*dy*.098;b=4.152-dy2*dy2*.098
        quad((X-3.25,yc+dy,a),(X+5.45,yc+dy,a),(X+5.45,yc+dy2,b),(X-3.25,yc+dy2,b),beige,ROCK)
        quad((X-3.25,yc+dy,a),(X-3.25,yc+dy2,b),(X-3.25,yc+dy2,3.481),(X-3.25,yc+dy,3.481),beige,ROCK)
    for v in [-1,1]:
        for j in range(4):
            box(X-3.05+2.681*j,yc+2.24*v,0,.081,.082,3.62,grey,METAL)
        box(X,yc+v*1.32,3.53,5.12,.071,.035,pearl,EM)
        pool(X,yc+1.59*v,4.15,e=.689)
    for j in range(4):
        yy=yc+(j-1.5)*1.273
        box(X,yy,0,1.32,.271,.923,grey,METAL)
        box(X,yy,.92,1.43,.338,.117,iron,METAL)
        box(X-.423,yy,1.037,.078,.208,.238,(.17,.563,.585),EM)
    y2=Y+24.36*s
    box(X+1,y2,0,7.12,13.416,3.48,beige,ROCK)
    box(X+1,y2,3.48,7.34,13.642,.336,white)
    for j in range(6):box(X-2.57,y2+(j-2.5)*1.964,1.14,.06,.736,1.492,(.103,.169,.22),METAL)
group('01b   西门岗亭 · 隔离栏')
box(X+.304,Y,.04,6.621,1.834,.191,grey)
box(X,Y,.239,3.03,1.527,.99,greyrock,METAL)
box(X,Y,1.227,3.034,1.504,1.251,(.133,.161,.185),METAL)
for x in [-1.515,0,1.515]:
    for side in [-1,1]:
        box(X+x,Y+side*.745,1.19,.065,.07,1.318,grey,METAL)
for z in [1.2,1.533,2.38]:box(X,Y,z,3.151,1.629,.045,grey,METAL)
box(X,Y,2.482,3.61,2.03,.122,white,METAL)
box(X,Y,2.47,3.42,1.966,.023,(.721,.787,.904),EM)
pool(X-2,Y,4,(.753,.826,1),1.016)
for s in [-1,1]:
    for y in [Y+s*1.18,Y+s*4.53,Y+s*7.68]:
        box(X-2.788,y,.07,.446,.285,1.08,iron,METAL)
        box(X-3.032,y,.282,.049,.07,.781,(.633,.691,.787),EM)
        pool(X-3,y,3,(.602,.644,.807),.89)
    for i in range(4):
        y=Y+s*(6.21+.443*i)
        box(X-3.22,y,.07,.142,.142,.84,grey,METAL)
        box(X-3.22,y,.78,.15,.148,.118,(.746,.098,.053),EM)
    for i in range(6):
        y=Y+s*(4.7+i*.552)
        rail((X-2.74,y,.25),(X-2.74,y+s*.55,1.23),.019,grey)
        rail((X-2.77,y,1.23),(X-2.77,y+s*.55,.25),.022,iron)
    for z in [.24,1.142,1.22]:box(X-2.723,Y+s*6.3,z,.082,3.45,.038,grey,METAL)
for i in range(10):
    xx=-326.5-i*3.46;y=-1.827-.065*i
    box(xx,y,.044,.361,.313,.117,coal,METAL)
    box(xx,y,.148,.158,.148,.589,(.108,.151,.229),METAL)
    box(xx,y,.433,.168,.161,.102,gold,METAL)
    if i!=9:
        for z in [.313,.616]:
            box(xx-1.73,y-.0325,z,3.465,.044,.052,grey,METAL,.0188)
            box(xx-1.73,y-.0325,z+.043,3.465,.045,.012,(.563,.521,.492),EM,.032)
for a in [-21.81,7.53]:
    x=-323
    rod((x,a,0),(x,a,6.41),.062,.026,iron,METAL,8)
    rail((x,a,5.21),(x,a+1.1,5.956),.022,iron)
    rail((x,a+1.1,5.956),(x,a+1.48,5.956),.023,iron)
    box(x,a+1.44,5.543,.208,.244,.405,iron,METAL)
group('01d   70周年校庆门架 · 可隐藏')
red=(.512,.099,.071);amber=(.87,.585,.294)
xx=-307.445
for s in [-1,1]:
    box(xx+.46,Y+s*7.82,.0,1.53,1.875,6.137,amber,ROCK)
    box(xx-.367,Y+s*7.511,.0,1.077,1.413,6.573,red)
    box(xx-1.056,Y+s*8.712,.0,.819,1.457,4.062,red)
    box(xx-1.49,Y+s*8.712,.78,.112,.212,2.905,(.945,.468,.183),METAL)
    pool(xx-1.6,Y+s*8.712,5,(1,.28,.094),1.14)
    box(xx+2.68,Y+s*6.955,0,.198,.206,4.71,red)
box(xx+.41,Y,4.1,1.635,16.64,1.835,amber)
box(xx-.603,Y,4.57,1.234,15.978,1.931,red)
box(xx+2.5,Y,3.89,.59,14.168,.583,(.53,.053,.059))
sign(xx-1.254,Y-.19,5.284,11.81,.84,8,(1.942,1.8,1.79))
sign(xx-1.254,Y-.19,4.891,11.801,.262,9,luminous)
sign(xx+2.136,Y,3.971,5.839,.325,10,(.708,.436,.341))
group('01e   成功大道 · 花箱与路侧车位')
for x in range(-290,-174,22):
    box(x,-12,.04,2.32,.951,.671,(.667,.279,.149),WOOD)
    for z in (.108,.681):box(x,-12,z,2.39,1.014,.046,beige)
    for ss in (-.72,0,.72):
        for a in (0,2,4):
            dx=.643*cos(a);dy=.643*sin(a)
            wall((x+ss-dx,-12-dy),(x+ss+dx,-12+dy),.582,.655,(.218,.452,.161),LEAF)
for x in range(-280,-166,11):
    s=pick([-1,1]);y=-12+5.41*s
    for a in (-1,1):slab(x+a*2.831,y,.074,.067,2.05,beige)
    color=pick([iron,grey,white,(.42,.232,.21),(.75,.765,.738)])
    box(x,y,.33,4.26,1.789,.661,color,METAL)
    box(x-.21,y,.968,2.398,1.687,.504,(.085,.149,.197),METAL)
    box(x-.21,y,1.464,2.289,1.693,.08,color,METAL)
    for a in [-1,1]:
        box(x-.21+a*1.169,y,1.003,.093,1.68,.488,color)
        for v in [-1,1]:
            box(x+1.406*a,y+.813*v,.072,.573,.243,.499,coal)
            box(x+2.142*a,y+.608*v,.646,.031,.369,.13,(.815,.124,.064) if a<0 else grey,EM)
