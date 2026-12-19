import numpy as np, math, json, random, os
from math import sin,cos,atan2,hypot,pi,sqrt
from PIL import Image, ImageDraw,ImageFont,ImageFilter
from pathlib import Path
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT/'build')
random.seed(164);rng=np.random.default_rng(601)
rr=random.uniform; pick=random.choice
d=json.load(open(ROOT/'west.json',encoding='utf8'))
def conv(r):
    return (np.array(r)@np.array([[.942,.336],[-.336,.942]])).tolist()
# Material identifiers for architecture, window grids, masonry, roads and light.
PL,WIN,GLS,CT,WALK,RD,GR,EM,ROCK,LEAF,WATER,TEXT,SPORT,METAL,ROOF,BARK,WOOD=range(17)
white=(.81,.8,.75); beige=(.87,.78,.63); grey=(.49,.53,.58); brick=(.54,.276,.174); gold=(.9,.61,.27); iron=(.20,.235,.28); coal=(.095,.112,.14);warm=(2.8,1.71,.71);flood=(3.6,4.3,5)
# Optical density of a crown of many leaves, used on crossed branch fans.
leaves=Image.new('L',(768,768));a=ImageDraw.Draw(leaves)
for i in range(112):
    t=rr(0,2*pi);r=345*random.random()**.54
    x=384+cos(t)*r;y=384+sin(t)*r
    a.line((384,381,x,y),rr(40,115).__int__(),2)
    for j in range(42):
        u=x+random.gauss(0,23);v=y+random.gauss(0,21)
        q=rr(-pi,pi);l=rr(4,15);dx=sin(q)*l;dy=cos(q)*l
        a.polygon([(u-dx,v-dy),(u+dy*.42,v-dx*.42),(u+dx,v+dy),(u-dy*.5,v+dx*.5)],int(rr(72,248)))
leaves.save('leaves.png')
# Baked distribution of pools of illumination across the real ground plane.
L=6656;lux=np.zeros((L,L,3),'f');halos=[]
def pool(x,y,r,c=(1,.63,.30),e=1):

    xx,yy=int(L/2+(x-475)*3),int(L/2+(y-100)*3);n=int(r*3)
    if abs(x-475)>1040 or abs(y-100)>1040 or n<=0:return
    X,Y=np.ogrid[-n:n+1,-n:n+1];f=np.maximum(0,1-(X*X+Y*Y)/n**2)**3
    lux[yy-n:yy+n+1,xx-n:xx+n+1]+=np.multiply.outer(f,np.array(c)*e)
groups={};G='Ground'
def group(name):
    global G
    G=name
def quad(a,b,c,d,C=white,M=0,U=1,V=1,i=0):
    groups.setdefault((G,M),[]).append((*a,*b,*c,*d,*C,U,V,i))
def slab(x,y,z,w,l,C,M=0,ang=0):
    u,v=w*cos(ang)/2,w*sin(ang)/2;q,r=-l*sin(ang)/2,l*cos(ang)/2
    quad((x-u-q,y-v-r,z),(x+u-q,y+v-r,z),(x+u+q,y+v+r,z),(x-u+q,y-v+r,z),C,M,w,l)
def wall(a,b,z,h,C,M=PL,u=1,v=1,i=0):
    quad((*a,z),(*b,z),(*b,z+h),(*a,z+h),C,M,u,v,i)
def box(x,y,z,w,l,h,C=white,M=0,ang=0,bottom=True):
    u,v=w*cos(ang)/2,w*sin(ang)/2;q,r=-l*sin(ang)/2,l*cos(ang)/2
    p=[(x-u-q,y-v-r),(x+u-q,y+v-r),(x+u+q,y+v+r),(x-u+q,y-v+r)]
    for a,b in zip(p,p[1:]+p[:1]):wall(a,b,z,h,C,M,hypot(b[0]-a[0],b[1]-a[1]),h)
    quad(*[(*a,z+h) for a in p],C,M,w,l)
    if bottom:quad(*[(*a,z) for a in p[::-1]],C,M,w,l)
def bar(a,b,z,w,h,c,m=0):
    x,y=a;u,v=b;box((x+u)/2,(y+v)/2,z,hypot(u-x,v-y)+.027,w,h,c,m,atan2(v-y,u-x),False)
def sign(x,y,z,w,h,idx,c=warm,rot=0):
    a=sin(rot)*w*.5;b=cos(rot)*w*.5
    wall((x+a,y-b),(x-a,y+b),z,h,c,TEXT,1,1,idx)
def edges(r):
    for a,b in zip(r,r[1:]+r[:1]):
        dx,dy=b[0]-a[0],b[1]-a[1];l=hypot(dx,dy)
        if l>.06:yield a,b,l,dx/l,dy/l
def roof(r,z,C,M=ROOF):
    # ear-clipping for concave plans
    p=list(r); cross=lambda a,b,c:(b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])
    if sum(a[0]*b[1]-b[0]*a[1] for a,b in zip(p,p[1:]+p[:1]))<0:p.reverse()
    while len(p)>2:
        for i,b in enumerate(p):
            a,c=p[i-1],p[(i+1)%len(p)]
            if cross(a,b,c)<0:continue
            if not any(cross(a,b,t)>0 and cross(b,c,t)>0 and cross(c,a,t)>0 for t in p if t not in (a,b,c)):break
        quad((*a,z),(*b,z),(*c,z),(*a,z),C,M);p.pop(i)
def line(a,b,z,w,C,M=PL):
    x,y=a;u,v=b;slab((x+u)/2,(y+v)/2,z,hypot(u-x,v-y)+.01,w,C,M,atan2(v-y,u-x))
def rod(a,b,r,t,C,M=0,n=5):
    x,y,z=a;u,v,w=b
    for j in range(n):
        p=j*2*pi/n;q=(j+1)*2*pi/n
        quad((x+r*cos(p),y+r*sin(p),z),(x+r*cos(q),y+r*sin(q),z),(u+t*cos(q),v+t*sin(q),w),(u+t*cos(p),v+t*sin(p),w),C,M)
def halo(x,y,z,r,c=warm):
    halos.append((x,y,z,r,*c))
def light(x,y,h=5.2,mode=0):
    rod((x,y,0),(x,y,h),.09,.04,iron,METAL,7)
    rod((x,y,0),(x,y,.61),.17,.12,iron,METAL,7)
    rod((x,y,h-.19),(x,y,h),.095,.24,gold,METAL)
    rod((x,y,h),(x,y,h+.42),.155,.22,warm,EM,7)
    rod((x,y,h+.42),(x,y,h+.6),.33,.036,iron,METAL,8)
    halo(x,y,h+.2,1.25)
    pool(x,y,h*1.83,e=1.15)
def road(a,b,w,side=2.2,z=.021,lanes=True):
    x,y=a;u,v=b;l=hypot(u-x,v-y);dx=(u-x)/l;dy=(v-y)/l
    def at(s,t):return (x+dx*s-dy*t,y+dy*s+dx*t)
    line(a,b,z-.018,w+2*side,(.66,.62,.57),WALK)
    line(a,b,z,w,(.315,.325,.341),RD)
    if lanes:
        for s in [-1,1]:
            line(at(0,s*(w*.5-.29)),at(l,s*(w*.5-.29)),z+.009,.099,white)
            if w>12:line(at(0,s*.098),at(l,s*.098),z+.01,.104,(1,.66,.22))
        for i in range(1,int(l-3),7):line(at(i,0),at(i+3,0),z+.012,.113,(1,.76,.36))
slab(450,100,-.07,12400,12400,(.127,.294,.19),GR)
slab(-324,-10,-.006,54,95,(.69,.635,.577),WALK)
# Through campus axis and tree-lined approach to the fork.

road((-388,-9.74),(-316,-9.74),15.32,6.2,.039,False)
road((-316,-9.74),(-255,-12),15.34,3,.039,False)
road((-255,-12),(-152.2,-13.25),15.31,3,.039,False)
for side in (-1,1):
    slab(-230,-12+side*.129,.059,140,.095,(.897,.68,.256))
    slab(-230,-12+side*6.52,.055,140,.345,(.487,.209,.138))
    slab(-230,-12+side*7.772,.057,140,2.08,(.61,.61,.56),WALK)
    slab(-230,-12+side*6.714,.059,140,.092,beige)
