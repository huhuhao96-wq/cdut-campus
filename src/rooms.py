from PIL import Image,ImageDraw
import random
random.seed(411)
for key in ['room','city']:
    img=Image.new('RGB',(1024,512));d=ImageDraw.Draw(img)
    for u in range(8):
        for v in range(4):
            x,y=128*u,128*v
            c=random.choice(['#fac781','#795844','#584432','#ffdfad','#ffdbb3','#cbdeeb']) if random.random()>(.72 if key=='city' else .47) else '#080e1b'
            for i in range(4):
                d.rectangle([x+12+i*26,y+15,x+34+i*26,y+93],c)
                d.line((x+12,y+41,x+119,y+41),fill='#24222a',width=2)
    img.save(key+'.png')
