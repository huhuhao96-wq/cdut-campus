"""Three eye-level tracking shots. Run python detailfilm.py water 1440 for a 3:4 film."""
from look import viewAt
import sys
sys.argv.extend(["--day"])
import render as gfx
import numpy as np
import sys, subprocess
from PIL import Image
from pathlib import Path
from detail_track import angles
def move(t):return viewAt(angles(t))
gfx.pose=move
def configure(t):
    gfx.test='water' if t<6 else 'garden'
    gfx.span=153. if t<6 else 76.
    gfx.stage['shadowSpan'].value=gfx.span
w,h=gfx.res
if w<720:
    im=Image.new('RGB',(w*3,h*3))
    for i,t in enumerate([0.,3.,5.98,6.03,8.,9.98,10.04,12.5,14.98]):
        configure(t)
        im.paste(gfx.still(t,4),(w*(i%3),h*(i//3)))
    im.save('stillfilm.jpg',quality=96)
else:
    assert w*4==3*h
    dest=Path('portrait.mp4')
    cmd=['ffmpeg','-v','error','-y','-f','rawvideo','-s',f'{w}x{h}','-pix_fmt','rgb24','-r','30','-i','-','-an','-vf','vflip,scale=out_color_matrix=bt709,format=yuv420p,fade=t=out:st=14.55:d=0.45','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','7','-preset','fast','-crf','16','-movflags','+faststart','-metadata','title=成都理工大学 · 水上图书馆与珙桐花园餐厅','-metadata','comment=Map data via OpenFreeMap / OpenMapTiles / © OpenStreetMap contributors, ODbL | https://www.openstreetmap.org/copyright',str(dest)]
    process=subprocess.Popen(cmd,stdin=subprocess.PIPE)
    for n in range(450):
        t=(n+.5)/30
        configure(t)
        process.stdin.write(gfx.frame(t,9))
        if n%90==0:print(n,flush=True)
    process.stdin.close()
    if process.wait(): raise RuntimeError("FFmpeg failed")
