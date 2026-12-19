from base import *
group('02   Yanhu library')
pond=conv(d['lake'][0]);island=conv(d['lake'][1])
roof(pond,.082,(.057,.182,.185),WATER)
roof(island,.245,(.15,.34,.16),GR)
for outline in [pond,island]:
    for a,b,l,dx,dy in edges(outline):
        wall(a,b,-.2,.58,grey,ROCK);bar(a,b,.36,.41,.11,beige)
        for i in range(1,int(l),4):
            x=a[0]+i*dx;y=a[1]+i*dy
            box(x,y,.28,.34,.34,.07,(1.9,1.14,.43),EM)
            pool(x,y,3,e=.57)
from waterside import library
library()
slab(2,-12,.115,34,39,(.68,.592,.486),WALK)
# Model the setback and the bands of the facade as seen across the memorial.
group('02a   水上图书馆 · 朝向群雕的西立面')
cream=(.82,.733,.579)
box(14.35,-12,.16,5.48,45.2,16.91,cream,ROCK)
for j in range(4):
    z=1.7+j*3.76
    wall((11.50,-34.57),(11.50,10.57),z,2.01,(.415,.506,.554),GLS,13,1)
    for i in range(41):box(11.45,-34.5+i*1.122,z,.11,.084,2.03,white,METAL)
    box(11.39,-12,z-.07,.379,45.24,.189,beige)
for s in (-1,1):
    box(14,-12+s*18.8,16.92,5.47,7.48,3.65,cream,ROCK)
    box(13.71,-12+s*18.8,20.48,6.18,7.98,.24,white)
    for i in range(4):box(11.34,-12+s*(14.57+i*2.24),14.64,.16,.147,2.51,white)
    box(11.04,-12+s*18.1,14.56,.716,8.13,.251,grey)
    box(11.04,-12+s*18.1,17.18,.83,8.13,.239,white)
    for i in range(6):box(11.05,-12+s*(14.66+i*1.287),14.86,.536,1.085,.45,(.195,.357,.13),GR)
    pool(8,-12+s*10,11,e=.41)
group('04   West stadium')
# West field aligned with the west teaching district.
FX,FY=-145,164
slab(FX,FY,.076,115.2,204.8,white,SPORT)
for s in [-1,1]:
    for x in [-3.66,3.66]:
        box(FX+x,FY+52.5*s,.086,.105,.118,2.45,white)
        for j in range(11):
            box(FX+x,FY+s*(52.5+j*.167),.1,.018,.019,2.42,white)
    box(FX,FY+52.5*s,2.5,7.41,.11,.11,white)
    for j in range(39):
        box(FX-3.62+j*.19,FY+54.13*s,.1,.019,.019,2.42,white)
    for j in range(15):box(FX,FY+54.14*s,.1+j*.17,7.35,.015,.022,white)
for x in [FX-53,FX+53]:
    for y in [FY-65,FY,FY+65]:
        rod((x,y,0),(x,y,21),.32,.156,grey,METAL,9)
        box(x,y,20.66,.45,5.81,2.32,iron,METAL)
        for j in range(8):
            for k in range(3):
                box(x,y-2.43+j*.694,20.74+k*.717,.71,.512,.519,flood,EM)
        halo(x,y,21.82,6.78,flood);pool(x,y,38,(.68,.84,1),1.08)
for i in range(17):
    box(-196.8-.78*i,164,.05,.82,105,.32+i*.39,(.48,.511,.583))
    for j in range(6):
        box(-196.74-.78*i,121+j*17,.37+i*.39,.47,15,.21,[(.21,.36,.49),(.57,.62,.59)][j%2])
for i in range(14):
    box(-209.4,112.45+i*7.92,0,.38,.39,10.67,white)
    box(-202,112.45+i*7.92,10.4,16.1,.21,.27,grey)
box(-202,164,10.69,16.6,107,.39,grey,ROOF)
box(-193.66,164,10.67,.079,107,.136,(1.65,1.21,.68),EM)
box(-201,164,5.79,.18,42,2.08,brick)
sign(-200.85,164,6.12,19,1.43,6,(2.2,1.67,.8),pi)
# run-up and long jump sand pit, benches
for y in [FY-64,FY+64]:
    slab(FX,y,.099,46,3.2,(.68,.29,.19))
    slab(FX-12,y,.112,9,3.03,(.82,.711,.537))
for i in range(10):
    y=FY-37+i*8
    box(-95.52,y,.08,1,3.7,.58,(.26,.35,.46))
    box(-95.52,y,.66,1.12,3.91,.084,grey)
