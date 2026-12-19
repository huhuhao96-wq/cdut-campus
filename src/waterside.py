from base import *
cream=(.828,.766,.63)
sill=(.796,.818,.811)
frame=(.677,.717,.722)
greycap=(.412,.391,.341)
shadow=(.16,.167,.16)
def beam(a,b,r,c,m=METAL):
    a=np.array(a);b=np.array(b);dir=b-a
    if np.linalg.norm(dir)<.0001:return
    unit=dir/np.linalg.norm(dir);n=np.cross(unit,[0,0,1] if abs(unit[2])<.92 else [1,0,0]);n*=r/np.linalg.norm(n)
    h=np.cross(unit,n)
    for w,q in [(n,h),(-n,h),(h,n),(-h,n)]:
        quad(a+w+q,a+w-q,b+w-q,b+w+q,c,m)
def condenser(a,u,v,s,z):
    def rect(w,t,r,h,c=grey,l=.12,shift=0):localrect(a,u,v,s+shift,t,z+r,w,l,h,c,METAL)
    rect(.912,.384,0,.649,(.789,.779,.703),.53)
    rect(.702,.663,.043,.556,(.31,.357,.36),.021,-.087)
    rect(.21,.668,.068,.51,(.839,.797,.697),.022,.342)
    rect(.113,.692,.432,.047,(.22,.363,.536),.017,.33)
    def p(dx,dy,t=.686):return (*at(a,u,v,s+dx-.089,t),z+.322+dy)
    for radius in [.121,.234,.261]:
        for i in range(12):
            ang=i*pi/6;b=ang+pi/6
            beam(p(radius*cos(ang),radius*sin(ang)),p(radius*cos(b),radius*sin(b)),.009,greycap)
    for j in range(9):rect(.625,.708,.087+.061*j,.011,(.65,.664,.62),.018,-.079)
    for j in [-.306,.306]:
        rect(.044,.357,-.07,.079,greycap,.686,j)
    beam((*at(a,u,v,s+.471,.326),z+.18),(*at(a,u,v,s+.652,.102),z+.145),.029,greycap)
def library():
    for n,layer in enumerate(d['library']):
        z=3.74+3.527*n
        p=Polygon(conv(layer[0]),[conv(r) for r in layer[1:]]).buffer(0)
        group('02c   水图 · 第'+str(n+1)+'层退台和窗带')
        surface(p,z+3.516,(.424,.427,.412),ROOF)
        if not n:surface(p,z,(.185,.203,.185),ROOF)
        for g in parts(p):
            for ri,ring in enumerate(rings(g)):
                for a,b,l,u,v in edges(ring):
                    ext=ri==0
                    # Real tile cladding above the water and a recessed continuous glass ribbon.
                    if l<1.7:
                        wall(a,b,z,3.525,cream,ROCK,l,3.525)
                        continue
                    height=1.655 if n==0 else 1.594
                    bottom=z+1.624
                    wall(a,b,z,1.628,cream,ROCK,l,1.63)
                    wall(at(a,u,v,0,-.058),at(a,u,v,l,-.058),bottom,height,(.38,.476,.457),GLS,max(1,round(l/3.38)),1)
                    wall(a,b,bottom+height,3.528-height-1.622,cream,ROCK,l,.3)
                    if not ext:continue
                    lip(a,u,v,0,l,-.018,bottom-.077,.329,.089,sill,METAL)
                    lip(a,u,v,0,l,.001,bottom+height-.04,.194,.071,frame,METAL)
                    lip(a,u,v,0,l,.021,bottom+height*.713,.105,.042,sill,METAL)
                    jmax=max(1,round(l/.784))
                    for j in range(jmax+1):
                        s=l*j/jmax
                        localrect(a,u,v,s,.002,bottom,.066 if not j%4 else .036,.114,height,white,METAL)
                        if j%5==3:
                            localrect(a,u,v,s+.066,.051,bottom+.745,.043,.091,.129,greycap,METAL)
                    # narrow projecting rain ledges with repeated triangular supports
                    wing=max(1,round(l/3.16))
                    lip(a,u,v,0,l,.287,bottom+height+.038,.726,.062,(.174,.202,.195),METAL)
                    lip(a,u,v,0,l,.65,bottom+height+.037,.056,.077,(.471,.499,.443),METAL)
                    for j in range(wing+1):
                        s=l*j/wing
                        beam((*at(a,u,v,s,.652),bottom+height+.108),(*at(a,u,v,s,.006),bottom+height+.314),.033,iron)
                        localrect(a,u,v,s,.021,bottom+height+.116,.071,.081,.22,iron,METAL)
                    if n==3:
                        lip(a,u,v,0,l,-.148,z+3.5,.352,.826,cream,ROCK)
                        lip(a,u,v,0,l,-.148,z+4.317,.416,.056,greycap)
                        lip(a,u,v,0,l,.018,z+3.235,.149,.076,iron)
                    if n==0:
                        # inset columns, darkened footing line and beam return
                        lip(a,u,v,0,l,-.454,3.383,.574,.36,greycap,ROCK)
                        bays=max(1,round(l/6.574))
                        for j in range(bays):
                            s=.449+j*(l-.446)/bays
                            localrect(a,u,v,s,-.52,-.233,.839,.91,3.986,(.791,.774,.673),ROCK)
                            localrect(a,u,v,s,-.52,.005,.907,.977,.383,(.279,.321,.262),ROCK)
                            localrect(a,u,v,s,-.52,1.973,.857,.94,.056,(.473,.465,.439),METAL)
                            localrect(a,u,v,s,-.52,3.518,.947,1.023,.192,cream,ROCK)
                            if max(a[0],b[0])>45:pool(*at(a,u,v,s,.677),4.03,(1,.814,.568),.52)
                    if n==3 and l>18 and max(a[0],b[0])>48:
                        if abs(v)>.94:
                            for k in range(5):
                                for off in [-.535,.535]:condenser(a,u,v,l*(.19+.156*k)+off,z+.366)
                        else:
                            for t in (.244,.638,.786):condenser(a,u,v,t*l,z+.483)
                        for t in (.05,.892):localrect(a,u,v,l*t,.146,z,.076,.089,3.49,(.512,.482,.402),METAL)
    group('02d   水图 · 架空柱廊和临水平台')
    for y in (-25.77,1.88):
        box(71.16,y,.39,19.16,4.717,.371,greycap,ROCK)
        for j in range(6):
            box(62.19+j*3.186,y,0,.552,.518,3.664,brick,ROCK)
        for k in range(16):
            box(65+k*.419,y,.713+k*.184,.426,2.255,.217,grey,ROCK)
        for side in [-1,1]:
            beam((64.9,y+side*1.11,1.84),(71.53,y+side*1.11,4.672),.045,grey)
        for j in range(8):box(63+j*2.23,y+1.95,.752,.242,.242,.753,greycap,ROCK)
        box(70.81,y+1.95,1.51,16.07,.31,.168,greycap,ROCK)
    for y in [-27,-19,-11,-3]:
        for x in [58,67,77]:
            box(x,y,-.215,.643,.667,3.911,(.531,.514,.468),ROCK)
    for t in range(15):
        y=-28.07+2.19*t
        box(84.19,y,-.17,.447,.527,.733,(.363,.383,.314),ROCK)
        box(84.19,y,.498,.777,.746,.11,greycap,ROCK)
    box(88.16,-11.2,.214,7.452,13.623,.421,(.448,.451,.379),ROCK)
    for x in (85.67,90.77):
        box(x,-11.2,2.233,.214,12.151,.25,(.336,.332,.272),ROCK)
        for j in range(6):
            y=-17.055+j*2.34
            box(x,y,.615,.341,.341,1.638,(.598,.579,.493),ROCK)
            box(x,y,.527,.389,.389,.441,(.268,.281,.233),ROCK)
            if x<90:box(88.2,y,2.243,5.227,.228,.247,greycap,ROCK)
    for y in (-15.597,-12.73,-9.86):
        box(89.34,y,.636,.677,1.883,.42,(.474,.465,.412),ROCK)
    for y in [-29.3,-22.12]:
        box(82.495,y,.444,4.79,2.83,.203,(.534,.508,.454),ROCK)
        box(82.751,y,.646,1.013,2.05,2.421,brick,ROCK)
    # open air external stair and bridge at the northern end
    group('02e   水图 · 北侧开敞外廊与楼梯')
    for i in range(3):
        h=.304+i*3.527
        box(44.77,-44.69,h,13.68,4.59,.243,greycap,ROCK)
        for x in [38.67,44.84,50.676]:
            box(x,-46.221,h,.864,1.25,3.534,cream,ROCK)
        box(44.75,-46.92,h+.232,13.78,.246,1.141,cream,ROCK)
        box(44.75,-46.92,h+1.364,13.78,.302,.073,greycap,METAL)
        for side in (-1,1):
            for j in range(18):
                x=38.441-.343*j
                box(x,-44.62+side*1.206,h+.196*(17-j),.375,2.388,.257,grey,ROCK)
            beam((38.424,-44.62+side*2.238,h+4.368),(32.454,-44.62+side*2.238,h+1.06),.102,greycap)
    box(44.77,-44.69,10.866,13.88,4.86,.264,greycap,ROCK)
    for y in [-46.929,-42.443]:box(44.77,y,11.116,13.88,.224,1.019,cream,ROCK)
    for x in [46.3,49.12]:box(x,-42.66,.236,.77,2.726,10.501,cream,ROCK)
    group('02f   砚湖 · 岸边石栏与垂柳')
    for a,b in [((57.11,30.01),(149.79,27.08)),((55.53,-57.26),(169.62,-59.1))]:
        l=math.dist(a,b);u,v=np.subtract(b,a)/l
        lip(a,u,v,0,l,1.794 if a[1]<0 else -1.794,-.054,3.51,.396,(.662,.611,.547),WALK)
        lip(a,u,v,0,l,.0,.907,.297,.135,(.715,.678,.567),ROCK)
        lip(a,u,v,0,l,.0,.317,.268,.157,(.672,.619,.523),ROCK)
        for k in np.arange(0,l,.901):
            localrect(a,u,v,k,.0,.412,.196,.253,.511,(.676,.659,.585),ROCK)
            localrect(a,u,v,k,.0,1.039,.006,.302,.004,(.49,.475,.399),ROCK)
def willows():
    group('02f   砚湖 · 岸边石栏与垂柳')
    for x,y,size in [(126.74,-61.49,1.117),(117.78,-61.05,1.123),(99.84,-60.42,1.18),(86,-60.86,1.11),(99.6,32,1.08)]:
        signY=1 if y<0 else -1
        base=(x,y,.08);mid=(x-.97*size,y+1.19*signY,4.52*size)
        rod(base,mid,.47,.281,(.247,.218,.176),BARK,9)
        for j in range(10):
            a=rr(.167,2.97)
            dx=rr(4.74,8.32)*cos(a);dy=signY*rr(4.19,9.98)*sin(a)
            top=(x+dx*.471,y+dy*.39,rr(6.689,8.12)*size)
            end=(x+dx,y+dy,rr(6.72,9.557)*size)
            rod(mid,top,.158,.099,(.239,.19,.146),BARK,6)
            rod(top,end,.093,.025,(.263,.212,.147),BARK,5)
            for k in range(13):
                q=np.array(end)+[rr(-1.53,1.36),rr(-.99,.762),rr(-.412,.336)]
                ln=rr(1.691,4.677);r=q+[rr(-.42,.01),rr(-.113,.291),-ln]
                beam(q,r,.007,(.202,.263,.113))
                for z in np.arange(.1,ln,.27):
                    p=q+(r-q)*z/ln
                    v=pick([-1,1]);c=pick([(.229,.408,.13),(.332,.491,.136),(.185,.32,.158)])
                    q0=p+np.array([-.035,.029*v,-.091]);q1=p+[.014,.099*v,-.231]
                    quad(p,q0,q1,p+[.023,.059*v,-.108],c)
            for m in range(4):
                q=np.array(top)+[rr(-1,1),rr(-1,1),rr(-.3,.7)]
                dx,dy=cos(m)*2.23,sin(m)*2.23
                wall((q[0]-dx,q[1]-dy),(q[0]+dx,q[1]+dy),q[2]-.41,2.813,(.213,.373,.11),LEAF)
        pool(x,y,6.76,(.79,.829,.513),.47)
