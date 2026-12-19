"""Optional: regenerate the sign atlas and running track from local fonts."""
from PIL import Image, ImageDraw, ImageFont
from pathlib import Path
import argparse

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--chinese", required=True, help="CJK font path")
parser.add_argument("--latin", required=True, help="Latin font path")
args = parser.parse_args()
output = Path(__file__).resolve().parent / "custom"
output.mkdir(exist_ok=True)

# Sign plate atlas
atlas=Image.new('L',(2048,12288)); brush=ImageDraw.Draw(atlas)
def lettering(i,title,fname,gap=0):
    b=ImageFont.truetype(fname,240)
    widths=[b.getlength(c) for c in title]; w=int(sum(widths)+gap*(len(title)-1)+10)
    tmp=Image.new('L',(w,380));art=ImageDraw.Draw(tmp);x=3
    for c,k in zip(title,widths):
        art.text((x,175),c,font=b,fill=255,anchor='lm',stroke_width=1);x+=k+gap
    atlas.paste(tmp.crop(tmp.getbbox()).resize((1992,218),Image.Resampling.LANCZOS),(28,256*i+19))
lettering(0,'成都理工大学',args.chinese,12)
lettering(3,'图 书 馆',args.chinese,14)
lettering(4,'第六教学楼',args.chinese,9)
lettering(6,'成 都 理 工 大 学',args.chinese)
lettering(7,'CHENGDU UNIVERSITY OF TECHNOLOGY',args.latin,25)
vertical=Image.new('L',(256,1536))
for ii,ch in enumerate('成都理工大学'):
    img=Image.new('L',(320,320))
    ImageDraw.Draw(img).text((160,160),ch,fill=255,font=ImageFont.truetype(args.chinese,254),anchor='mm')
    vertical.paste(img.resize((256,256)),(0,ii*256))
atlas.paste(vertical.transpose(Image.Transpose.ROTATE_90).resize((1970,244)),(39,1286))
lettering(8,'庆祝成都理工大学建校70周年',args.chinese,9)
lettering(9,'CELEBRATING THE 70TH ANNIVERSARY OF CHENGDU UNIVERSITY OF TECHNOLOGY',args.latin,15)
lettering(10,'亲爱的校友   欢迎回家',args.chinese,43)
lettering(11,'图 书 馆',args.chinese,19)
lettering(1,'CHENGDU UNIVERSITY',args.latin,13)
lettering(2,'OF TECHNOLOGY',args.latin,12)
for i,txt in enumerate(['1956-2026','70','倒计时 002 天','穷究于理  成就于工','体 育 强 则 中 国 强','国 运 兴 则 体 育 兴','1956','庆祝建校七十周年']):
    lettering(12+i,txt,args.latin if i in (0,1,6) else args.chinese,6)
for i,t in enumerate(['XII','I','II','III','IV','V','VI','VII','VIII','IX','X','XI']):
    lettering(20+i,t,args.latin,0)
for j,t in enumerate(['珙桐花园餐厅','CDUT','DAVIDIA INVOLUCRATA BAILL','Cotti Coffee','luckin coffee','肯悦咖啡','呼啦面馆','隆广顺','请上2楼','鲜果园','KCOFFEE','手抄食','瑞幸咖啡','同学店','珙 桐 餐 厅','库迪咖啡']):
    lettering(32+j,t,args.latin if j in (1,2,3,4,10) else args.chinese,4 if j!=0 else 13)
atlas.save(output/'title.png')
# West sports field. Two straights, semicircular bends and eight lanes.
tw,th=2304,4096
turf=Image.new('RGB',(tw,th),(47,87,70)); art=ImageDraw.Draw(turf)
def xy(x,y):return (tw//2+round(20*x),th//2+round(20*y))
def capsule(r,color):
    art.rounded_rectangle((xy(-r,-42.2-r),xy(r,42.2+r)),round(20*r),fill=color)
capsule(48,(186,169,145));capsule(47.5,(165,61,49))
for i in range(8,-1,-1):
    s=36.5+i*1.22
    capsule(s+.041,(248,225,207));capsule(s-.035,(189,65,52) if i else (42,125,77))
for k in range(-7,7):
    art.rectangle((xy(-34,k*7.5),xy(34,k*7.5+7.5)),[(41,127,76),(51,140,87)][k%2])
ink=(225,231,195)
def mark(p,q,clr=ink,t=3):art.line((xy(*p),xy(*q)),clr,t)
def rect(x,y,w,h):
    art.rectangle([xy(x,y),xy(x+w,y+h)],outline=ink,width=3)
def circ(x,y,r):art.ellipse((xy(x-r,y-r),xy(x+r,y+r)),outline=ink,width=3)
rect(-34,-52.5,68,105);mark((-34,0),(34,0));circ(0,0,9.15);circ(0,0,.18)
for s in [-1,1]:
    for x,y in [(20.15,36),(9.16,47)]:
        rect(-x,min(52.5*s,y*s),x*2,52.5-y)
    circ(0,s*41.5,.15)
    art.arc((xy(-9.15,s*41.5-9.15),xy(9.15,s*41.5+9.15)),(217 if s>0 else 37),(323 if s>0 else 143),ink,width=3)
    for y in [-42,-39,20,30,40,42]:
        mark((s*36.52,y),(s*46.2,y),(245,221,200),2)
    for i in range(8):
        x=s*(37.1+i*1.22)
        art.text(xy(x,s*27.9),str(i+1),font=ImageFont.truetype(args.latin,21),fill='white',anchor='mm')
        for y in [-33,-24,-8,4,16,36]:
            mark((x-.42,y),(x+.42,y),(235,175,60),3)
turf.save(output/'track.png')
