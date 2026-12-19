from gate import *
from shapely import affinity
X,Y=-131.86,-13.37
steel=(.74,.733,.701)
pewter=(.586,.597,.625)
pale=(.842,.782,.689)
oxide=(.563,.035,.052)
red=(.89,.026,.053)
ochre=(.877,.563,.205)
S=.01062
def P(t,y,dep=0):return np.array([X+dep,Y+(t-740)*S,.31+(1452-y)*S])
def sphere(o,rad,c=steel,n=12,m=METAL):
    o=np.asarray(o)
    def vertex(t,i):
        a=2*pi*i/n;b=pi*t/9-pi/2
        return o+np.multiply([cos(b)*cos(a),cos(b)*sin(a),sin(b)],rad)
    for k in range(9):
        for i in range(n):quad(vertex(k,i),vertex(k,i+1),vertex(k+1,i+1),vertex(k+1,i),c,m)
# Cross sections follow the individual figures. Each ring can vary in depth and section.
def cast(points,c=steel,n=9):
    nodes=[P(t,y,d) for t,y,r,d in points]
    rings=[]
    for i,(p,item) in enumerate(zip(nodes,points)):
        v=nodes[min(i+1,len(nodes)-1)]-nodes[max(i-1,0)]
        v/=np.linalg.norm(v)
        left=np.cross(v,[1.,0,0]);left/=max(1e-6,np.linalg.norm(left))
        depth=np.cross(left,v)
        r=item[2]*S
        ring=[]
        for j in range(n):
            a=2*pi*(j+.04*i)/n
            ring.append(p+r*(cos(a)*left+sin(a)*depth*.936))
        rings.append(ring)
    for a,b in zip(rings,rings[1:]):
        for i in range(n):quad(a[i-1],a[i],b[i],b[i-1],c,METAL)
    for r,center in [(rings[0],nodes[0]),(rings[-1][::-1],nodes[-1])]:
        for i in range(n):quad(center,r[i-1],r[i],center,c,METAL)
def figures():
    group('03b   西门群雕 · 三人及飘带')
    # Left figure, legs, flared dress and hair
    cast([(619,1218,13,-.29),(635,1180,15,-.295),(683,1117,18,-.28),(696,1028,21,-.289)])
    cast([(671,1220,18,-.39),(674,1171,11,-.383),(682,1108,13,-.37),(685,1026,19,-.367)])
    cast([(687,1039,32,-.35),(685,982,30,-.348),(696,941,16,-.31),(706,903,16,-.283),(688,874,39,-.27),(680,843,39,-.243),(658,827,14,-.274),(644,799,14,-.33)],pale,11)
    sphere(P(639,798,-.32),(.21,.23,.269))
    cast([(653,788,12,-.183),(629,785,18,-.164),(622,808,16,-.17),(620,873,13,-.17),(616,949,14,-.123),(630,969,3,-.11)],pewter)
    for k in [629,636,642]:cast([(k,837,4,.045),(k-2,1059,4,.042)],steel,6)
    cast([(654,852,16,-.437),(676,843,18,-.462),(703,818,14,-.446),(731,767,10,-.39),(747,750,9,-.37),(749,725,8,-.28),(760,704,6,-.231)],pale)
    cast([(691,855,13,-.185),(735,800,16,-.125),(735,747,12,-.145),(725,671,8,-.143),(720,632,8,-.203),(723,619,12,-.212)])
    # Right athlete is seated with one leg folded
    cast([(874,1071,29,-.145),(896,1102,34,-.158),(914,1142,26,-.168),(945,1201,13,-.149),(939,1220,18,-.13)],pale,12)
    cast([(894,1085,23,-.108),(958,1081,21,-.04),(971,1096,13,.012),(969,1154,10,.002),(954,1209,8,-.026)],pewter)
    cast([(876,1083,33,-.03),(876,1056,23,-.018),(880,1024,28,-.051),(871,991,47,-.078),(871,970,41,-.101),(872,956,15,-.14),(879,933,13,-.14)],steel,12)
    sphere(P(878,933,-.143),(.195,.187,.264))
    cast([(900,978,13,-.152),(922,985,14,-.162),(916,1032,9,-.11),(913,1072,9,-.126),(904,1086,7,-.173)],pewter)
    cast([(856,1002,16,-.12),(833,984,16,-.162),(786,946,10,-.223),(779,936,9,-.24),(794,937,10,-.268),(842,940,8,-.278),(860,934,10,-.291)],pale)
    # Centre figure and arched negative space under the torso
    cast([(709,1218,20,.214),(722,1114,22,.228),(752,1015,20,.227),(777,979,18,.212),(788,969,18,.193),(822,1003,14,.172),(845,1111,14,.158),(861,1209,19,.169)],pewter)
    cast([(746,974,11,.266),(741,909,11,.293),(745,876,24,.29),(741,840,22,.287),(742,816,10,.19)],steel)
    cast([(808,979,12,.215),(820,900,13,.229),(831,860,17,.252),(835,796,12,.173),(849,750,10,.136),(832,749,14,.103),(785,747,9,.073),(746,746,10,.011),(685,722,9,.01),(651,705,8,.006),(624,703,10,-.008)])
    cast([(728,850,15,.203),(753,844,24,.241),(792,844,23,.245),(817,846,22,.236),(838,826,9,.212)],pale)
    sphere(P(775,792,.226),(.18,.181,.282))
    cast([(773,821,15,.214),(772,799,12,.181)])
    cast([(753,886,6,.221),(769,866,8,.236),(801,865,7,.231),(814,889,5,.222)],pewter)
    for i in range(7):rail(P(783,934,.163),P(751+10*i,875+2*abs(i-3),.174),.006,pewter)
    cast([(720,755,9,-.08),(722,654,10,-.08),(724,605,5,-.062),(724,540,1.41,-.063)],pewter)
    cast([(724,548,3,-.058),(724,531,4,-.06)])
    cast([(617,705,5,-.011),(604,686,6,.035),(597,658,9,.081),(603,636,14,.135)],pale)
    cast([(622,707,4,-.007),(600,702,6,.07),(579,684,8,.168)],steel)
    cast([(742,727,7,-.21),(769,714,11,-.182),(799,701,2,-.15)])
    sphere(P(768,696,-.181),(.113,.11,.113),pale)
    cast([(761,694,1.5,-.162),(743,672,1.5,-.169),(750,667,1.5,-.178),(784,677,1.5,-.18),(800,667,1.5,-.179),(793,650,1.5,-.187),(774,644,1.5,-.189),(753,650,1.5,-.19)],steel,6)
    for a,b in [((767,635),(767,663)),((753,649),(781,649))]:rail(P(*a,-.177),P(*b,-.178),.018,steel)
    cast([(715,1104,2,.056),(737,1087,15,.05),(783,1072,18,.049),(810,1086,13,.05),(833,1104,2,.04)],steel)
    sphere(P(809,1117,-.423),(.191,.191,.191),pewter)
    group('03a   群雕 · 勒石与旗杆')
    box(X,Y,.15,2.05,6.24,2.628,(.238,.217,.185),ROCK)
    for j in range(10):
        for i in range(4):
            a=rr(.27,.351)
            box(X-1.071,Y+.615*(j-4.5),.183+i*.652,.139,.611,.647,(a,a*.918,a*.784),ROCK)
    box(X,Y,2.764,2.13,6.328,.13,(.284,.253,.221),ROCK)
    sign(X-1.166,Y,1.588,5.32,.582,15,(1.672,1.16,.31))
    x=X+9.33
    box(x,Y,0,1.41,2.12,.441,grey,ROCK)
    rod((x,Y,.451),(x,Y,15.4),.082,.046,steel,METAL,13)
    sphere((x,Y,15.47),(.096,)*3,pale)
    for j in (-1,1):
        pool(X-2.37,Y+2.22*j,6.2,(1,.802,.631),.841)
        box(X-2.69,Y+2.37*j,.239,.395,.434,.211,iron)
        box(X-2.69,Y+2.37*j,.451,.312,.31,.055,(1.357,1.23,1.06),EM)
def decor():
    group('03c   70周年纪念钟 · 1956–2026')
    xx=X-2.14;yy=Y+.282;zz=1.91
    def point(r,a,d=0):return xx+d,yy+r*sin(a),zz+r*cos(a)
    def arc(r,R,a,b,dep,h,c,m=PL,steps=80):
        n=max(3,int(steps*(b-a)/360))
        for i in range(n):
            u=math.radians(a+i*(b-a)/n);v=math.radians(a+(i+1)*(b-a)/n)
            a0,b0,c0,d0=point(r,u,dep),point(R,u,dep),point(R,v,dep),point(r,v,dep)
            a1,b1,c1,d1=point(r,u,dep+h),point(R,u,dep+h),point(R,v,dep+h),point(r,v,dep+h)
            quad(a0,b0,c0,d0,c,m);quad(b0,b1,c1,c0,c,m);quad(a0,d0,d1,a1,c,m)
            quad(a1,d1,c1,b1,c,m)
            if i==0:quad(a0,a1,b1,b0,c,m)
            if i==n-1:quad(c0,c1,d1,d0,c,m)
    arc(.004,1.472,0,360,0,.181,red)
    arc(1.44,1.527,0,360,-.068,.173,ochre,METAL)
    arc(1.48,1.865,-52,48,-.043,.146,red)
    arc(1.523,2.118,-11,56,-.115,.159,ochre)
    arc(1.66,2.263,44,145,-.159,.137,oxide)
    arc(1.828,2.593,63,123,-.131,.151,red)
    arc(1.61,2.145,183,271,-.052,.129,ochre)
    for r in (2.406,2.548):arc(r,r+.027,64,117,-.166,.05,white)
    for a in np.arange(64,117,4.71):
        rail(point(2.419,math.radians(a),-.181),point(2.568,math.radians(a),-.18),.015,white)
    for i in range(12):
        a=i*pi/6;r=1.307
        w=.124*len(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI'][i]);h=.242
        def corner(dx,dh):return xx-.089,yy+r*sin(a)+dx*cos(a)+dh*sin(a),zz+r*cos(a)+dh*cos(a)-dx*sin(a)
        quad(corner(-w/2,-h/2),corner(w/2,-h/2),corner(w/2,h/2),corner(-w/2,h/2),(.161,.072,.05) if i in (5,6,7,8,9) else (1.55,1.22,.661),TEXT,1,1,20+i)
    def face(y,z,w,h,idx,color):
        sign(xx-.194,yy+y,z,w,h,idx,color)
    face(.482,3.56,1.274,.234,12,(1.041,.153,.136))
    face(-.041,2.572,1.292,.27,0,(2.12,1.884,1.66))
    face(-.477,1.758,.915,.744,13,(2.173,1.493,.542))
    face(.529,2.073,1.007,.18,19,(2.0,1.81,1.59))
    face(.453,1.758,.994,.218,14,(1.997,1.471,.795))
    face(.21,1.376,1.283,.131,7,(1.708,1.088,.747))
    for i in range(4):
        z=[.88,.642,.445,.529][i]
        box(xx-.174,yy-3.26+i*.362,.09,.194,.351,z,[red,oxide,brick,red][i])
        for k in range(1,round(z/.073)):
            box(xx-.279,yy-3.26+i*.362,.12+.071*k,.015,.29,.008,ochre)
    for j in (-1,0,1):
        rail((xx-.332,yy-1.524,1.683),(xx-.335,yy-1.518+j*.52,.31),.033,ochre)
    box(xx-.33,yy-1.51,1.582,.109,.344,.753,oxide)
    box(xx-.335,yy-1.51,2.163,.131,.577,.184,ochre,METAL)
    sphere((xx-.419,yy-1.51,2.069),(.093,.127,.127),oxide)
    pool(xx-.24,yy,3.7,(1,.332,.156),.588)
    # stone medallion, tilted towards the road
    group('03d   校徽石刻')
    center=np.array([X-5.685,Y+1.004,1.168])
    right=np.array([0.,1.,0.]);up=np.array([.718,0.,.696]);normal=np.cross(up,right)
    def seal(x,y,d):return center+x*right+y*up+d*normal
    for i in range(80):
        a=i*pi/40;b=(i+1)*pi/40
        def D(r,angle,h):return seal(r*sin(angle),r*cos(angle),h)
        quad(center,D(1.29,a,0),D(1.29,b,0),center,(.847,.822,.714),ROCK)
        quad(D(1.29,a,0),D(1.29,b,0),D(1.29,b,-.473),D(1.29,a,-.473),(.607,.581,.51),ROCK)
        for r in (.658,1.096,1.206):
            quad(D(r,a,.012),D(r+.025,a,.012),D(r+.025,b,.012),D(r,b,.012),(.452,.431,.39),METAL)
        quad(seal(0,-.034,-.473),D(1.29,b,-.473),D(1.29,a,-.473),seal(0,-.034,-.473),beige)
    for yy0,w,h,idx in [(.84,1.12,.178,0),(-.799,1.38,.102,7),(-.963,.298,.107,18)]:
        quad(seal(-w/2,yy0-h/2,.027),seal(w/2,yy0-h/2,.027),seal(w/2,yy0+h/2,.027),seal(-w/2,yy0+h/2,.027),(.664,.587,.452),TEXT,1,1,idx)
    for i in range(20):
        a=i/20;b=(i+1)/20
        for j in [1,-1]:
            def Q(t):return seal(1.2*t-.6,.185*sin(t*1.9*pi)+j*.04,.031)
            rail(Q(a),Q(b),.016,(.41,.391,.332))
    box(X-5.685,Y+1.004,.137,1.42,1.6,.146,grey,ROCK)
def landscaping():
    group('03e   成功大道岔路 · 花坛与苏铁')
    garden=poly(253).buffer(1.75).buffer(-1.383)
    surface(garden,.182,(.191,.371,.132),GR);around(garden,.015,.195,grey,ROCK,.22)
    for x,y in [(-154,-13.1)]:
        slab(x,y,.075,7.8,6.58,(.324,.341,.369),RD)
    for i in range(6):
        h=.456+.044*sin(i)
        r=8.86-i*.713
        tint=[(.73,.751,.178),(.482,.685,.126),(.212,.519,.093),(.19,.473,.136),(.646,.158,.076),(.31,.562,.207)][i]
        # elliptical beds interrupted around the sculptural groups
        for j in range(92):
            a=j*pi/46;xx=X+.1-r*cos(a);yy=Y+r*.882*sin(a)
            if xx<X-4.036 and abs(yy-Y-1.004)<1.53 and xx>X-6.73:continue
            if xx>X+2.28 and abs(yy-Y)<3.56:continue
            if not garden.contains(Point(xx,yy)):continue
            for t in [0,1.54,2.49]:
                u=.867*cos(a+t);v=.86*sin(a+t)
                wall((xx-u,yy-v),(xx+u,yy+v),.03,h+rr(.187,.442),tint,LEAF)
    for s in (-1,1):
        px=X-.61;py=Y+s*4.78
        rod((px,py,.137),(px,py,1.29),.22,.167,(.339,.236,.117),BARK,8)
        for j in range(36):
            a=j*pi*.129;l=rr(.73,1.755);h=rr(.62,1.21)
            def palm(t,v):
                r=l*t;w=.119*sin(t*pi)*v
                return px+r*cos(a)+w*sin(a),py+r*sin(a)-w*cos(a),1.227+h*t*(2.1-t*1.4)-abs(w)*.426
            tint=pick([(.24,.45,.097),(.146,.353,.126),(.25,.361,.086)])
            for k in range(6):
                for side in (-1,1):
                    quad(palm(k/6,0),palm(k/6,side),palm((k+1)/6,side),palm((k+1)/6,0),tint)
        pool(px-3,py,6.13,(.971,.885,.613),1.006)
        for j in range(6):
            x=X+8.54+j*4.713;y=Y+s*(12.82+j*2.12)
            tree(x,y,rr(8.6,13.6),False,True)
    tree(-118.1,-29.52,14.23,True)
    tree(-123.2,4.72,15.44)
    pool(X-7.24,Y,5.18,(1,.831,.572),.713)
    surface(poly(682),.085,(.06,.19,.2),WATER)
    around(poly(682),.024,.249,beige,ROCK,.243)
def monument():
    figures();decor();landscaping()
