from east import *
letters={
'C':['011110','110011','110000','110000','110000','110000','110000','110011','011110'],
'D':['111110','110011','110011','110011','110011','110011','110011','110011','111110'],
'U':['110011','110011','110011','110011','110011','110011','110011','110011','011110'],
'T':['111111','111111','001100','001100','001100','001100','001100','001100','001100'],
'1':['000110','001110','011110','000110','000110','000110','000110','000110','000110'],
'9':['011110','110011','110011','110011','011111','000011','000011','000011','011110'],
'5':['111111','110000','110000','110000','111110','000011','000011','000011','111110'],
'6':['011110','110000','110000','110000','111110','110011','110011','110011','011110']}
def F(s,t,z):return (*field(s,t),z)
def strip(s,t,a,b,z,c,mt=0):
    quad(F(s,t,z),F(a,t,z),F(a,b,z),F(s,b,z),c,mt)
def stadium():
    group('125 · 香樟看台')
    stone=(.614,.639,.652);roof=(.688,.713,.73)
    steel=(.415,.45,.485)
    fbox(-60.98,0,.013,.629,145.6,6.02,stone,ROCK)
    fbox(-59.42,0,5.913,3.287,145.7,.248,stone)
    # central terrace is exposed masonry
    for j in range(13):
        x=-48.164-j*.865
        z=.898+.399*j
        fbox(x,0,.031,.87,145.386,z-.03,(.624,.655,.674),ROCK)
        fbox(x+.396,0,z-.081,.095,145.39,.078,white)
    for t in (-72.62,72.62,-9.39,9.39):
        rail(F(-47.67,t,1.617),F(-59.21,t,6.94),.058,steel)
        for j in range(13):
            fbox(-48.16-j*.865,t,.9+.399*j,.045,.072,.999,grey,METAL)
    for t in (-72.91,72.91):
        for j in range(13):fbox(-48.16-j*.865,t,.1,.895,.633,1.072+.396*j,grey)
    for i in [-1,1]:
        fbox(-47.513,i*40.6,.08,.274,63.621,1.196,(.591,.601,.623),ROCK)
        for z in [1.418,1.655,1.864]:
            fbox(-47.513,i*40.6,z,.06,63.621,.049,white,METAL)
        for j in range(39):fbox(-47.5,i*(9.32+1.647*j),1.211,.058,.063,.711,grey,METAL)
    # seating rows. Looking from the east straight, left on screen is positive t.
    for k,label in enumerate('CDUT1956'):
        center=[64.36,48.68,33.0,17.32,-17.32,-33.,-48.68,-64.36][k]
        group('12a   座椅拼字  '+str(k+1)+'  '+label)
        for r in range(11):
            x=-49.028-.865*r
            z=1.309+r*.399
            for col in range(27):
                y=center+(13-col)*.527
                xcol=col-13
                on=False
                if 1<=r<=9:
                    if label=='C':on=(abs(xcol)<=6 and r in [9,1]) or (-10<=xcol<=-7 and 2<=r<=8) or (7<=xcol<=9 and r in [2,8])
                    if label=='D':on=(-10<=xcol<=-7 or (r in [1,9] and -10<=xcol<=5) or (r in [2,8] and 5<=xcol<=8) or (3<=r<=7 and 7<=xcol<=10))
                    if label=='U':on=(7<=abs(xcol)<=10 and r>1) or (r==1 and abs(xcol)<=6)
                    if label=='T':on=(r==9 and abs(xcol)<=10) or (-2<=xcol<=1)
                    if label=='1':on=(-1<=xcol<=2) or (-6<=xcol<=-2 and r==8)
                    if label=='9':on=(6<=xcol<=9 and 2<=r<=8) or (-9<=xcol<=-6 and r in (6,7,8)) or (abs(xcol)<=6 and r in [1,5,9])
                    if label=='5':on=(-9<=xcol<=-6 and r>=5) or (6<=xcol<=9 and r in [2,3,4]) or (-9<=xcol<=6 and r in [1,5]) or (r==9 and abs(xcol)<=9)
                    if label=='6':on=(-9<=xcol<=-6 and 2<=r<=8) or (6<=xcol<=9 and r in [2,3,4]) or (abs(xcol)<=6 and r in [1,5,9])
                cc=tuple(np.array((.98,.961,.837) if on else (.055,.221,.476))*rr(.894,1.066))
                back=tuple(v*.83 for v in cc)
                # a folded shell, seat pan, lip and backrest, all with real depth
                def row(dx,half,h):return [F(x+dx,y-half,z+h),F(x+dx,y+half,z+h)]
                rows=[row(.231,.233,.167),row(.23,.241,.239),row(-.115,.235,.205),row(-.173,.237,.24),row(-.229,.225,.552),row(-.24,.18,.593),row(-.288,.18,.59),row(-.218,.23,.184)]
                for j,(a,b) in enumerate(zip(rows,rows[1:])):
                    quad(a[0],a[1],b[1],b[0],cc if j<6 else back)
                for j in [0,1]:
                    quad(rows[0][j],rows[1][j],rows[2][j],rows[7][j],back)
                    quad(rows[3][j],rows[5][j],rows[6][j],rows[7][j],back)
            fbox(x-.012,center,z,.244,14.12,.184,(.113,.134,.172),METAL)
        for t in [center-7.517,center+7.517]:
            for j in range(13):
                fbox(-47.81-j*.865,t,.89+j*.399,.454,.679,.196,white)
    group('12b   连续弧形雨棚 · 钢桁架')
    def curve(t):return 14.35-5.87*(t/74.3)**2
    for i in range(104):
        t0=(i-52)*1.435;t1=t0+1.435
        a,b=curve(t0),curve(t1)
        for x,dh,color in [(-45.93,0,roof),(-62.83,-.882,steel)]:
            quad(F(x,t0,a+dh),F(x,t1,b+dh),F(x,t1,b+dh-1.023),F(x,t0,a+dh-1.023),color,METAL)
        for h,c in [(0,roof),(-.982,(.46,.473,.495))]:
            quad(F(-45.93,t0,a+h),F(-45.93,t1,b+h),F(-62.83,t1,b+h-.882),F(-62.83,t0,a+h-.882),c,METAL)
        rail(F(-45.91,t0,a),F(-62.88,t0,a-.882),.045,white)
        rail(F(-45.9,t0,a),F(-45.9,t1,b),.051,white)
        rail(F(-45.891,t0,a-1),F(-45.891,t1,b-1),.054,grey)
        fbox(-45.91,t0,a-1.003,.038,.038,1.003,grey)
        if i%4==0:
            rail(F(-45.92,t0,a-1.01),F(-62.81,t0,a-1.892),.09,steel)
            fbox(-47.5,t0,a-1.272,.59,.494,.115,iron)
            fbox(-47.5,t0,a-1.322,.52,.461,.059,(1.49,1.565,1.581),EM)
            pool(*field(-49.369,t0),8.167,(.8,.877,1),.49)
    for t in [-74.62,74.62]:
        a=curve(t)
        quad(F(-45.923,t,a),F(-45.923,t,a-1.013),F(-62.856,t,a-1.89),F(-62.856,t,a-.883),roof)
    for t in [-72,-56.52,-40.84,-25.16,-9.52,9.52,25.16,40.84,56.52,72]:
        h=curve(t)-1.26
        for x in (-60.88,-53.998):
            fbox(x,t,1.21,.268,.342,h-1.21-.32,white,METAL)
            rail(F(x,t,h-1.51),F(x+1.94,t,h-.407),.089,grey)
        rail(F(-59.81,t,h-1.51),F(-46,t,h+.15),.109,grey)
    # main stair and media platform
    for t in [-8.5,8.5]:
        for j in range(22):fbox(-47.86-.45*j,t,.107,.452,1.28,.989+.209*j,stone)
    for t in [-5.65,5.65]:
        fbox(-47.578,t,.083,.265,1.267,1.927,grey,METAL)
        fbox(-47.406,t,1.055,.153,.651,.85,(.094,.151,.196),METAL)
    for t in [-1,1]:
        textID=16 if t>0 else 17
        sign(*field(-59.32,t*39.188),6.521,46.22,2.347,textID,(.717,.096,.075),pi+.345)
        fbox(-59.79,t*39.188,6.211,.225,49.904,.18,iron)
        for j in range(7):fbox(-59.741,t*39.188+(j-3)*7.08,6.312,.164,.136,1.414,grey)
    # slim goal posts and practice nets on side
    for t in [-26.8,27.39]:
        for k in [-1,1]:
            fbox(-46.77,t+3.68*k,.132,.104,.104,2.484,white)
            rail(F(-46.77,t+3.68*k,2.612),F(-47.639,t+3.68*k,.156),.038,grey)
        fbox(-46.77,t,2.564,.104,7.456,.112,white)
        for j in range(38):
            rail(F(-46.773,t-3.632+j*.195,2.546),F(-47.629,t-3.632+j*.195,.138),.007,grey)
    group('12c   场边活动')
    for i in range(30):
        s,t=[(-26,33),(-37,40),(-23,-43),(-14,39),(-42,-29),(-39,-27),(-37,29),(-17,44)][i%8]
        s+=rr(-2.44,2.44);t+=rr(-4.673,4.673)
        shirt=pick([white,grey,iron,(.195,.407,.678),(.731,.329,.148)])
        h=rr(.921,1.043)
        stride=rr(-.319,.339)
        for a in [-1,1]:
            rod(F(s,t+a*.1,.991*h),F(s+stride*a,t+a*.128,.172),.088,.052,coal)
            fbox(s+stride*a,t+a*.128,.117,.234,.127,.094,white)
            rod(F(s,t+.163*a,1.441*h),F(s-stride*a,t+.267*a,.948*h),.059,.042,shirt)
        rod(F(s,t,.868*h),F(s,t,1.544*h),.171,.209,shirt)
        rod(F(s,t,1.526*h),F(s,t,1.771*h),.115,.134,(.693,.524,.425))
        rod(F(s,t,1.722*h),F(s,t,1.831*h),.143,.092,coal)
        strip(s-.43,t-.142,s+.36,t+.12,.109,(.138,.255,.158))
