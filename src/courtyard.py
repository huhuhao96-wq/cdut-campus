from plaza import *
from waterside import beam
wine=(.587,.116,.126);oat=(.885,.804,.693);mint=(.126,.341,.195);sand=(.68,.627,.541)
stone=(.557,.301,.214);redwall=(.734,.334,.208);charcoal=(.077,.087,.105)
window=(.16,.277,.368);creamlight=(1.38,1.209,.94);porcelain=(.913,.902,.832)
def leaf(o,u,v,h,w,c):
    a=np.asarray(o);b=a+np.array([u,v,h])
    q=np.array([-v,u,0.]);q/=max(.001,np.linalg.norm(q));q*=w
    m=.433*a+.567*b+np.array([0.,0.,w*.31])
    quad(a,m-q,b,m+q,c)
def lowplant(x,y,z,r):
    for j in range(16):
        a=2.41*j;r0=rr(.411,1.05)*r
        leaf((x,y,z),r0*cos(a),r0*sin(a),rr(.367,1.198)*r,.129*r,pick([(.216,.435,.142),(.19,.325,.19),(.286,.422,.184)]))
def ball(x,y,z,w,h):
    for j in range(6):
        a=j*1.744
        wall((x-w*cos(a),y-w*sin(a)),(x+w*cos(a),y+w*sin(a)),z-h*.544,h,pick([(.294,.482,.118),(.144,.326,.176),(.281,.439,.158)]),LEAF)
def pot(x,y,r=.492):
    box(x,y,.112,1.17*r,1.17*r,.582,wine,METAL)
    box(x,y,.68,1.25*r,1.25*r,.055,(.691,.204,.171),METAL)
    lowplant(x,y,.71,r)
def umbrella(x,y,r,base,two=False):
    rod((x,y,.111),(x,y,2.907),.047,.028,(.387,.222,.116),METAL,9)
    box(x,y,.132,.416,.418,.101,iron,METAL)
    def canopy(rad,z,drop,colors):
        for j in range(12):
            def ring(t,k):
                a=t*pi/6
                return (x+rad*k*cos(a),y+rad*k*sin(a),z-drop*k**.825)
            p=(x,y,z)
            for k in range(len(colors)):
                a=(k+.015)/len(colors) if not k else k/len(colors);b=(k+1)/len(colors)
                quad(ring(j,a),ring(j+1,a),ring(j+1,b),ring(j,b),colors[k])
            beam((x,y,z-.15),ring(j,.969),.011,greycap)
            end=ring(j+1,1);start=ring(j,1)
            wall(start[:2],end[:2],z-drop-.047,.051,colors[-1])
    greycap=(.324,.259,.183)
    canopy(r,2.788,.51,[base] if not two else [wine,porcelain]*5)
    canopy(r*.273,2.887,.139,[base])
    rod((x,y,2.861),(x,y,2.989),.042,.026,iron,METAL,6)
    pool(x,y,3.237,(1,.74,.467),.46)
def table(x,y,r,c,persons=3):
    rod((x,y,.108),(x,y,.856),.058,.042,charcoal,METAL)
    chairR=.928
    for i in range(16):
        a=i*pi/8;b=a+pi/8
        p=x+r*cos(a),y+r*sin(a);q=x+r*cos(b),y+r*sin(b)
        quad((x,y,.917),(*p,.917),(*q,.917),(x,y,.917),c,METAL)
        wall(p,q,.851,.066,c,METAL)
    for j in range(persons):
        angle=2*pi*j/persons+.53
        def at0(s,t,z):return (x+(s+chairR)*cos(angle)-t*sin(angle),y+(s+chairR)*sin(angle)+t*cos(angle),z)
        box(*at0(0,0,.562),.442,.454,.066,c,METAL,angle)
        for t in [-.176,.176]:
            for s in [-.169,.169]:beam(at0(s,t,.587),at0(s*1.24,t*1.22,.112),.018,c)
        for v in range(-3,4):
            beam(at0(.174,v*.062,.578),at0(.274,v*.065,1.024-.009*v*v),.014,c)
        beam(at0(.277,-.222,.974),at0(.277,.222,.974),.029,c)
        beam(at0(.242,-.222,.823),at0(.242,.222,.823),.016,c)
from detailed_scooter import scooter
def opening():
    group('16a   珙桐花园餐厅 · 花池与立体字')
    # Central long planter faces the north approach.
    x=681.73;y=321.29
    box(x,y,.073,10.413,1.493,.88,(.595,.551,.477),ROCK)
    for i in range(10):
        for j in (0,1):
            box(x+(i-4.5)*1.038,y-.76,.086+j*.428,1.029,.052,.418,(.719,.674,.617),ROCK)
    box(x,y,.936,10.53,1.614,.084,(.84,.79,.716),ROCK)
    for j in range(33):
        ball(x-5.012+j*.311,y+.014,1.132,.493,rr(.421,.704))
    for k in (-1,1):
        for j in [3.42,4.46,4.73]:lowplant(x+j*k,y-.175,1.02,rr(.49,.769))
        ball(x+3.77*k,y+.22,1.409,.579,.921)
    box(x,y-.573,1.006,5.713,.255,.107,(.223,.369,.162),METAL)
    # Twin offset contours give the pale letters their dark reveals.
    for dx,z,w,h,idx in [(1.585,1.121,1.903,.637,33),(-.778,1.293,2.85,.521,32),(-.77,1.102,2.841,.181,34)]:
        for a,b in [(-.018,0),(.018,0),(0,-.021),(0,.021)]:
            sign(x+dx+a,y-.658,z+b,w,h,idx,(.037,.084,.093),pi/2)
        sign(x+dx,y-.678,z,w,h,idx,(1.261,1.498,1.698),pi/2)
    for dx in np.arange(-2,2.48,.411):box(x+dx,y-.519,1.08,.029,.047,.441,iron,METAL)
    # Davidia flower and leaves
    def emblem(s,t):return x-2.422-s,y-.692,1.132+t
    beam(emblem(0,0),emblem(.116,.899),.014,mint)
    for s,t,l,h in [(.052,.273,-.331,.346),(.071,.392,.273,.353),(.094,.682,-.183,.419),(.077,.125,.278,.306)]:
        for side in (-1,1):
            tint=(.547,.69,.433) if side<0 else (.907,.907,.741)
            for i in range(9):
                def f(u,side):return emblem(s+l*u+side*.097*sin(pi*u),t+h*u)
                a=i/9;b=(i+1)/9
                quad(f(a,0),f(a,side),f(b,side),f(b,0),tint)
                beam(f(a,side),f(b,side),.009,mint)
            beam(emblem(s,t),emblem(s+l,t+h),.009,mint)
    for dx in [-4,-1.7,.72,3.4]:pool(x+dx,y-.941,3.01,(.841,.821,.763),.678)
def windowshop(x,a,b,top,bot,m1,m2):
    y=(a+b)/2;l=b-a
    # dark folding frames, glazed doors, transoms and interior light sources
    for z,h in [(.28,2.795),(4.49,2.201)]:
        num=max(3,round(l/1.21))
        for k in range(num):
            yy=a+(k+.5)*l/num
            box(x-.084,yy,z,.253,l/num-.048,h,window,METAL)
            box(x+.099,yy-l/(2*num),z,.117,.093,h,iron,METAL)
            if k%4 in (1,2):box(x+.081,yy,z+h*.769,.03,.686,.031,(1.006,.853,.637),EM)
            if z<1 and k in [num//2-1,num//2]:
                box(x+.121,yy+.42*(1 if k==num//2-1 else -1),1.09,.077,.047,.691,grey,METAL)
        for t in (0,.82,1):
            box(x+.051,y,z+t*h,.109,l,.078,iron,METAL)
        for i in (-1,1):box(x+.06,y+i*l*.487,z-.11,.181,.21,h+.211,redwall,ROCK)
    for z,w,h,slot,c in [(3.236,l-.132,1.011,bot,m1),(6.934,l-.225,1.204,top,m2)]:
        if slot<0:continue
        box(x+.113,y,z,.218,w,h,c,PL)
        box(x+.248,y,z+h-.069,.102,w+.08,.063,grey,METAL)
        if slot==37:
            box(x+.375,y,z+.05,.107,3.071,.881,(.882,.91,.917))
            sign(x+.447,y,z+.391,2.632,.512,37,(.168,.181,.218),pi)
            sign(x+.447,y+.781,z+.148,.873,.247,45,(.124,.133,.154),pi)
        elif slot==36:
            sign(x+.269,y+.551,z+.179,w*.723,.739,slot,(1.649,1.596,1.495),pi)
            sign(x+.269,y-w*.39,z+.376,w*.168,.311,44,(1.52,1.417,1.309),pi)
        else:
            sign(x+.269,y,z+.161,w*.782,h*.684,slot,(1.645,1.501,1.167),pi)
        if slot==38:
            for q in [-1,1]:
                box(x+.289,y+l*.472*q,z,.079,.067,h,(1.88,1.052,.262),EM)
                box(x+.287,y,z+h/2+q*h*.452,.078,w,.065,(1.79,.992,.309),EM)
    box(x+.105,y,3.132,.491,l,.046,(.909,.703,.441),EM)
    for k in range(3):
        yc=y+(k-1)*1.845
        box(x+.103,yc,.861,.045,1.716,.046,(.458,.464,.434),METAL)
        box(x+.112,yc,2.743,.068,1.541,.061,grey,METAL)
    if bot in (36,37,38,40,43):
        # Glazed menu panels on the shopfront
        for off in [-2.31,2.31]:
            bg=[wine,charcoal,(.638,.56,.374)][int(abs(y))%3]
            box(x+.135,y+off,1.075,.048,.829,1.404,bg)
            box(x+.168,y+off,1.46,.032,.609,.517,(.843,.643,.473))
            for d in range(4):
                box(x+.172,y+off,1.143+d*.071,.035,.618-(d%2)*.16,.029,porcelain)
            sign(x+.193,y+off,2.124,.71,.163,bot,(1.321,1.262,1.131),pi)
    pool(x+1.3,y,6.345,(1,.644,.414),.517)
def street():
    group('793 · 珙桐花园餐厅')
    # Two-storey court with a lower fruit shop and northern entry.
    for x,y,w,l,h in [(654.21,339.42,29.3,37.16,8.41),(681.66,362.87,83.891,10.422,8.39),(711.625,341.385,23.425,32.65,7.861),(705.34,324.235,34.33,6.981,4.71)]:
        box(x,y,.04,w,l,h,redwall,ROCK)
        box(x,y,h+.038,w+.263,l+.259,.195,(.441,.448,.419),ROOF)
        for signY in [-1,1]:
            box(x,y+signY*l/2,h+.214,w,.162,.209,stone,ROCK)
    for k in range(6):
        box(649+11*k,363.54,8.628,2.25,3.216,.786,grey,METAL)
        box(649+11*k,363.54,9.411,2.344,3.318,.119,iron,METAL)
    for x,y,w in [(654,320.783,27),(705.34,320.686,31)]:
        wall((x-w/2,y),(x+w/2,y),.369,2.973,(.556,.352,.303),WIN,max(3,round(w/3)),1)
        box(x,y-.044,3.334,w+.088,.353,.589,porcelain)
    sign(705.39,320.471,3.362,6.38,.536,39,(.322,.522,.132),pi*.5)
    group('16b   红砖店面 · 门窗与招牌')
    for k,(t,b,c1,c2) in enumerate([(-1,42,wine,redwall),(-1,37,porcelain,redwall),(-1,36,charcoal,redwall),(38,40,(.188,.298,.181),(.889,.512,.118)),(39,43,(.451,.103,.068),(.657,.133,.161)),(-1,35,charcoal,charcoal)]):
        windowshop(668.951,321.09+k*6.074,327.164+k*6.074,t,b,c1,c2)
    for k in range(9):
        y=327.052+k*.668
        box(669.23,y,3.219,.071,.651,.986,wine if k%2==0 else porcelain)
    for j in range(6):
        y=324.61+5.91*j
        rod((669.19,y,.14),(669.19,y,8.39),.051,.05,(.823,.809,.754),METAL,7)
    sign(669.073,341.26,8.574,11.89,1.637,32,(1.312,1.409,1.48),pi)
    for j in range(6):
        y=336.3+j*1.942
        box(668.835,y,8.61,.062,.067,1.219,iron,METAL)
        beam((668.882,y,9.65),(667.826,y,8.595),.034,grey)
    # hanging red takeaway cup on facade
    rod((669.58,332.625,3.25),(669.58,332.625,4.745),.371,.469,wine,METAL,18)
    rod((669.58,332.625,4.745),(669.58,332.625,4.875),.502,.481,charcoal,METAL,18)
    sign(670.06,332.625,3.602,.739,.186,42,(1.665,1.502,1.398),pi)
    for i in range(13):
        x=670.695+i*2.221
        for z in [.267,4.53]:
            box(x,357.582,z,2.063,.282,2.931,window,METAL)
            for dx in [-1,0,1]:box(x+dx,357.429,z,.063,.091,2.911,iron)
            box(x,357.4,z+2.233,2.176,.076,.047,grey)
        if i%2==0:pool(x,355.945,5.89,e=.71)
    for i in range(12):
        y=328.62+2.399*i
        box(699.82,y,.227,.236,2.309,2.943,window,METAL)
        box(699.82,y,4.37,.236,2.309,2.49,window,METAL)
        box(699.614,y,3.396,.346,2.395,.77,porcelain)
    box(691.74,326.79,2.981,7.479,1.132,.162,porcelain)
    for y in [324.81,326.901]:
        for j in range(5):
            box(689.51+j*2.212,y,.2,2.128,.275,2.681,window,METAL)
    sign(688.035,323.642,3.341,4.526,.849,46,(.141,.106,.073),pi)
    for i in range(7):
        box(688.375,321.43+i*.882,.611,.128,.82,2.37,window,METAL)
    sign(682.72,357.351,3.341,4.164,.731,43,(1.369,1.259,.942),pi/2)
def kiosk():
    group('16c   庭院 · 咖啡亭和花木')
    box(683.21,340.63,.096,7.045,5.777,3.581,porcelain,ROCK)
    box(683.21,340.63,3.634,7.517,6.221,.234,porcelain)
    box(683.21,337.411,3.889,7.041,.105,.983,charcoal,PL)
    sign(683.14,337.332,4.089,5.861,.61,35,(1.711,1.661,1.531),pi*.5)
    for i in range(5):
        x=680.628+i*1.278
        box(x,337.716,1.086,1.235,.163,2.103,window,METAL)
        box(x-.613,337.614,1.149,.058,.111,2.012,porcelain)
        box(x,337.584,2.714,1.222,.073,.054,grey)
    box(683.21,337.382,.998,6.843,.827,.109,(.807,.727,.562),WOOD)
    for j in [0,1,2]:box(679.673,338.926+j*1.661,.418,.116,1.563,2.581,window,METAL)
    for x,y,h in [(685.47,325.67,10.56),(691.38,337.63,11.172),(670.737,323.42,8.764),(673.17,355,8.928),(690.61,348.414,10.65),(697.44,329.281,9.44)]:
        if y==325.67:
            rod((x,y,.14),(x,y,5.74),.25,.12,(.277,.186,.114),BARK,9)
            for j in range(7):
                a=j*2.416
                end=(x+2.176*cos(a),y+1.964*sin(a),5.76+.751*sin(j))
                rod((x,y,3.162),end,.122,.035,(.253,.195,.147),BARK,5)
                ball(end[0],end[1],end[2]+1.267,2.341,3.847)
            ball(x,y,8.447,3.285,5.379)
        else:tree(x,y,h,False,x<673)
        pool(x-.71,y,6.716,(1,.786,.531),.58)
        for j in range(9):ball(x+.791*cos(j*.698),y+.791*sin(j*.698),.436,.494,.671)
    for x,y in [(681.06,326.12),(686.61,330.93),(692.06,340.12)]:
        rod((x,y,.019),(x,y,2.519),.132,.079,(.34,.268,.175),BARK)
        ball(x,y,2.218,1.153,1.673)
        ball(x,y,1.394,.789,1.097)
        lowplant(x,y,.151,.823)
def restaurant():
    group('16d   餐厅 · 铺地和外摆平台')
    slab(681.83,337.748,.086,84.39,48.46,(.56,.537,.508),WALK)
    slab(671.47,339.46,.112,5.156,36.514,(.631,.315,.253),WALK)
    slab(692.1,341.661,.112,14.226,31.922,(.527,.472,.374),WALK)
    opening();street();kiosk()
    group('16e   商铺外摆 · 遮阳伞桌椅')
    for x,y,r,c,striped in [(687.3,324.5,1.82,oat,False),(684.25,327.51,2.19,oat,False),(691.8,331.46,2.31,oat,False),(687.54,332.48,1.89,oat,False),(671.86,339.47,2.123,wine,True),(671.9,344.48,2.306,(.072,.144,.332),False),(672.03,349.331,1.932,oat,False),(672.71,353.796,2.071,white,False),(681.95,348.922,2.334,wine,True),(688.61,345.55,2.361,oat,False)]:
        umbrella(x,y,r,c,striped)
        table(x,y,.571,wine if x<675 else white,4)
    for y in (325.18,327.84,331.496,334.61,337.544):
        table(670.793,y,.458,(.564,.252,.217),3)
    for y in [327.34,330.54,334.71,342.26,346.56,351.45]:
        pot(673.284,y,.647)
    for i in range(8):pot(691.55+i*.874,327.403,.714)
    group('16f   餐厅 · 立牌和电动车')
    for y in [338.217,345.732,351.399]:
        for q in [-1,1]:
            beam((674.676,y+q*.374,.125),(674.468,y,1.34),.035,iron)
            beam((673.992,y+q*.374,.125),(673.817,y,1.34),.035,iron)
        box(674.301,y-.17,.482,.821,.123,.873,porcelain)
        for j in range(5):box(674.32,y-.239,.628+j*.129,.602,.047,.044,wine)
    scooter(674.53,333.542,1);scooter(675.945,350.462,-1);scooter(691.219,323.942,1)
    for x,y in [(671.7,346.15),(672.463,343.213),(680.05,351.4),(691.71,342.21),(688.04,328.61),(686.38,325.663),(683.12,334.61)]:
        for s in [-1,1]:
            rod((x,y+.085*s,.931),(x+.105*s,y+.093*s,.14),.091,.056,coal)
            rod((x,y+.211*s,1.465),(x+.071,y+.257*s,1.014),.06,.048,white)
        rod((x,y,.909),(x,y,1.571),.194,.229,pick([white,iron,wine]))
        sphere((x,y,1.726),(.139,.131,.179),(.718,.517,.389),8,PL)
        sphere((x,y,1.809),(.152,.137,.116),coal,8,PL)
