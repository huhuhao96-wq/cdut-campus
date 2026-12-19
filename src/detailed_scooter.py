from plaza import *
from waterside import beam


def scooter(x, y, s):
    """Parked step-through electric scooter. Local +v points at the basket."""
    paint = (.674, .059, .077)
    edge = (.885, .17, .133)
    dark = (.165, .127, .129)
    seat = (.18, .161, .152)
    rubber = (.098, .092, .087)
    rim = (.652, .661, .628)
    gunmetal = (.244, .236, .234)
    amber = (.936, .473, .09)

    def pt(u, v, z):
        return x + s * u, y + s * v, z

    def tube(a, b, r=.012, c=gunmetal):
        beam(pt(*a), pt(*b), r, c)

    def skin(rings, colors, m=METAL, close=True):
        for i, (a, b) in enumerate(zip(rings, rings[1:])):
            for j in range(0 if close else 1, len(a)):
                quad(a[j-1], a[j], b[j], b[j-1], colors[min(i, len(colors)-1)], m)

    def shell(rows, colors, axis=2, n=12, exponent=.73, m=METAL):
        # Superellipse cross-sections. Each row contains the center and two radii.
        def curve(f):
            return math.copysign(abs(f)**exponent, f)
        rings = []
        for u, v, h, w, l in rows:
            ring = []
            for j in range(n):
                a = j * 2*pi/n
                dx, dy = w * curve(cos(a)), l * curve(sin(a))
                if axis == 2:
                    ring.append(pt(u + dx, v + dy, h))
                elif axis == 1:
                    ring.append(pt(u + dx, v, h + dy))
                else:
                    ring.append(pt(u, v + dx, h + dy))
            rings.append(ring)
        skin(rings, colors, m)

    for d in [-1, 1]:
        v = .576*d
        def axle(u, r, a):
            return pt(u, v+r*sin(a), .367+r*cos(a))
        # Continuous curved rubber profile, machined rim and dark inner wheel.
        profile = [(-.035,.175),(-.059,.202),(-.055,.239),(-.031,.262),
                   (0,.267),(.031,.262),(.055,.239),(.059,.202),(.035,.175),
                   (.042,.152),(-.042,.152),(-.035,.175)]
        skin([[axle(u,r,j*pi/10) for j in range(20)] for u,r in profile],
             [rubber,rubber,rubber,dark,dark,rubber,rubber,rubber,rim,gunmetal,rim])
        for j in range(6):
            a = j*pi/3
            beam(axle(0,.039,a),axle(0,.162,a+.23),.016,rim)
        radius = .102 if d < 0 else .073
        shell([(u,v,.367,r,r) for u,r in [(-.069,.001),(-.067,radius),
               (.067,radius),(.069,.001)]],[gunmetal,iron,gunmetal],0,12,1)
        # Wheel arch, separate from the rubber and tucked under the tail.
        skin([[axle(u,r,-1.28+j*.245) for j in range(11)]
              for u,r in [(-.082,.278),(-.068,.307),(0,.32),(.068,.307),(.082,.278)]],
             [gunmetal,paint if d>0 else dark,paint if d>0 else dark,gunmetal],
             close=False)
        for t in [-1,1]:
            tube((.08*t,v,.367),(.08*t,.36*d,.724),.023,gunmetal)
            tube((.08*t,v,.367),(.08*t,.511*d,.565),.015,rim)
            tube((.038*t,v,.367),(.104*t,v,.367),.021,grey)

    # Frame, footboard with rubber tread, battery cowl, and piped leather saddle.
    shell([(0,.105,.335,.012,.024),(0,.105,.344,.154,.286),
           (0,.105,.382,.195,.371),(0,.105,.43,.203,.365),
           (0,.105,.461,.179,.352),(0,.105,.465,.007,.028)],
          [gunmetal,gunmetal,paint,edge,dark])
    for k in [-.105,-.045,.045,.105]:
        tube((k,-.018,.466),(k,.282,.466),.004,gunmetal)
    shell([(0,-.843,.739,.016,.022),(0,-.798,.732,.11,.079),
           (0,-.653,.727,.186,.102),(0,-.498,.69,.209,.147),
           (0,-.36,.65,.213,.183),(0,-.213,.601,.201,.21),
           (0,-.111,.593,.177,.208),(0,-.041,.512,.146,.121),
           (0,.012,.456,.111,.031),(0,.043,.438,.001,.002)],
          [dark,paint,paint,paint,paint,paint,paint,paint,gunmetal],1)
    shell([(0,-.81,.835,.002,.002),(0,-.776,.86,.116,.042),
           (0,-.652,.887,.193,.068),(0,-.46,.884,.213,.077),
           (0,-.26,.858,.205,.068),(0,-.122,.855,.188,.069),
           (0,-.059,.846,.137,.055),(0,-.037,.832,.035,.031),
           (0,-.03,.826,.002,.002)], [seat],1,12,.74,PL)
    for t in [-1,1]:
        tube((.193*t,-.651,.873),(.21*t,-.46,.864),.005,grey)
        tube((.21*t,-.46,.864),(.19*t,-.12,.844),.005,grey)
        tube((.21*t,-.238,.67),(.183*t,-.653,.752),.009,rim)
        tube((.19*t,-.62,.836),(.158*t,-.849,.888),.013,gunmetal)
        tube((.19*t,-.193,.418),(.222*t,-.24,.104),.011,dark)
    tube((-.155,-.849,.888),(.155,-.849,.888),.014,gunmetal)
    shell([(0,-.784,.755,.146,.061),(0,-.845,.763,.127,.049),
           (0,-.853,.762,.001,.001)],[(.958,.096,.046)],1,10,.65,EM)

    # Swept steering column, rear-view mirrors and front optical assembly.
    shell([(0,.219,.393,.004,.002),(0,.32,.402,.147,.103),
           (0,.39,.536,.167,.091),(0,.411,.701,.221,.129),
           (0,.41,.885,.241,.136),(0,.392,1.016,.21,.116),
           (0,.39,1.073,.115,.062),(0,.392,1.085,.006,.006)],
          [dark,paint,paint,paint,paint,edge,paint])
    tube((0,.39,1.014),(0,.358,1.231),.038,gunmetal)
    shell([(0,.21,1.225,.001,.002),(0,.266,1.229,.156,.073),
           (0,.374,1.23,.203,.121),(0,.467,1.226,.166,.099),
           (0,.487,1.227,.001,.002)], [dark,paint,paint,gunmetal],1)
    shell([(0,.467,1.231,.133,.074),(0,.491,1.231,.102,.06),
           (0,.502,1.231,.002,.001)],[rim,(.964,.886,.679)],1,10,.79,EM)
    for t in (-1,1):
        tube((.134*t,.346,1.226),(.339*t,.272,1.216),.016,rim)
        tube((.246*t,.308,1.219),(.378*t,.26,1.214),.024,rubber)
        tube((.205*t,.324,1.184),(.341*t,.291,1.165),.008,grey)
        tube((.184*t,.377,1.267),(.252*t,.401,1.447),.008,gunmetal)
        tube((.252*t,.401,1.447),(.344*t,.41,1.519),.009,gunmetal)
        shell([(.351*t,v,1.534,r,r*.716) for v,r in
               [(.38,.001),(.386,.083),(.405,.094),(.441,.064),(.45,.001)]],
              [(.647,.709,.746),dark,gunmetal,dark],1,10,.89)
        tube((.158*t,.516,.934),(.194*t,.492,.898),.018,amber)
    # Open wire basket, with a slightly flared top lip.
    def grid(i,k):
        a = 2*pi*i/14
        def edge(q):
            return math.copysign(abs(q)**.55,q)
        return (.203+.041*k)*edge(cos(a)),.723+(.138+.038*k)*edge(sin(a)),.791+.249*k
    for i in range(14):
        for k in (0,.47,1):
            tube(grid(i,k), grid(i+1,k), .008 if k!=.47 else .005, dark)
        tube(grid(i,0),grid(i,1),.005,gunmetal)
    for t in [-1,1]:
        tube((.11*t,.486,.737),(.112*t,.846,.79),.014,dark)
    box(*pt(0,.723,.782),.376,.258,.021,gunmetal,METAL)
