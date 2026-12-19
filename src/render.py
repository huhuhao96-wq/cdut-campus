import os,sys,time,subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
os.chdir(root/'build')
day='--day' in sys.argv
if day:sys.argv.remove('--day')
from flight import *
import moderngl as m
from PIL import Image,ImageDraw
ctx=m.create_standalone_context()
print(ctx.info['GL_RENDERER'],flush=True)
test=sys.argv[1] if len(sys.argv)>1 else 'test'
W=int(sys.argv[2]) if len(sys.argv)>2 else 640
H=round(1707*W/1280) if test=='water' else round(W*865/1170) if test=='garden' else round(W*1662/1170) if test=='cafe' else round(W*9/16);res=(W,H)
ctx.gc_mode='auto'
def tex(name,num):
    a=Image.open(name)
    t=ctx.texture(a.size,len(a.mode),a.tobytes(),alignment=1)
    t.repeat_x=t.repeat_y=False;t.build_mipmaps();t.anisotropy=4;t.use(num)
    return t
textures=[tex(f+'.png',i) for i,f in enumerate(['leaves','title','lux','track'])]
noise=ctx.texture((512,512),1,np.random.default_rng(1519).integers(0,256,(512,512),dtype=np.uint8).tobytes());noise.build_mipmaps();noise.use(4)
stage=ctx.program(vertex_shader=(root/'stage.vert').read_text('utf8'),fragment_shader=(root/('day.frag' if day else 'stage.frag')).read_text('utf8'))
for i,name in enumerate(['leaves','atlas','lux','field','randmap','mirror']):stage[name].value=i
stage['size'].value=res
z=np.load('stage.npz');attrs=[]
for key in sorted(z.files,key=lambda k: {3:0,9:2,10:3}.get(int(k.split('@')[1]),1)):
    mtl=int(key.split('@')[1])
    b=z[key];n=len(b);v=b[:,:12].reshape(n,4,3)
    nm=np.cross(v[:,1]-v[:,0],v[:,2]-v[:,0]);nm/=np.maximum(.00001,np.linalg.norm(nm,axis=1)[:,None])
    uv=np.tile(np.array([[0,0],[1,0],[1,1],[0,1]],'f'),(n,1,1))
    if mtl in (1,2,3):uv*=b[:,None,15:17]
    if mtl==11:uv[:,:,1]=(47.-b[:,17:18]+uv[:,:,1])/48.
    incl=lambda a:np.repeat(a[:,None,:],4,axis=1)
    seed=b[:,17:18] if mtl not in [1,2,3] else np.remainder(np.arange(n)[:,None]*17,91)
    attrs.append(np.concatenate([v,incl(nm),incl(b[:,12:15]),uv,np.full((n,4,1),mtl,'f'),incl(seed)],axis=2).astype('f'))
verts=np.concatenate(attrs,axis=0);idx=(np.arange(len(verts),dtype='i4')[:,None]*4+np.array([0,1,2,0,2,3],dtype='i4')).ravel()
scene=ctx.vertex_array(stage,[(ctx.buffer(verts.tobytes()),'3f 3f 3f 2f 1f 1f','pos','normal','albedo','st','mt','tag')],ctx.buffer(idx.tobytes()))
full="""#version 330
out vec2 uv;
void main(){vec2 q=vec2((gl_VertexID<<1)&2,gl_VertexID&2);uv=q;gl_Position=vec4(q*2.-1.,.999999,1.);}
"""
sky=ctx.program(vertex_shader=full,fragment_shader="""#version 330
uniform mat3 basis;
uniform sampler2D rn;
uniform float west;
uniform bool isDay;
uniform float clock;
in vec2 uv;
out vec4 frag;
float noise(vec2 v){return texture(rn,v/512.).r;}
float fbm(vec2 q){float f=0.;float a=.51; for(int i=0;i<6;i++){ vec2 p=floor(q);vec2 b=fract(q);b=b*b*(3.-2.*b);f+=a*noise(p+.5+b);q=mat2(1.8,.91,-.91,1.8)*q+vec2(3.89,-12.74);a*=.5;}return f;}
void main(){
 vec3 d=normalize(basis*vec3(uv*2.-1.,1.));
 vec3 moon=normalize(vec3(.856,.47,.32));
 float h=max(0.,d.z);
 float m=length(d-moon);
 vec3 col=mix(vec3(.197,.263,.389),vec3(.031,.068,.164),smoothstep(-.025,.46,h));
 vec2 f=d.xy/(h+.034);
 float cum=fbm(f*vec2(1.23,2.37)+clock*.014);
 float cloud=smoothstep(.36,.82,cum);
 col=mix(col,vec3(.247,.298,.416),cloud*.66*smoothstep(0.,.25,h));
 col+=vec3(.25,.29,.434)*exp(-m*5.8);
 col+=vec3(.51,.59,.79)*exp(-m*28.);
 col+=vec3(1.34,1.31,1.23)*(1.-smoothstep(.023,.025,m))*(.88+.155*noise(d.xy*756.));
 col+=vec3(.25,.28,.35)*smoothstep(.994,1.,noise(floor(d.xy*911.)+.5))*smoothstep(.09,.4,h)*(.9-cloud);
 vec3 daylight=mix(vec3(.934,.935,.902),vec3(.489,.691,.87),smoothstep(.019,.734,h));
 daylight=mix(daylight,vec3(.872,.877,.871),cloud*.76)+.036*(cum-.413);
 frag=vec4(isDay ? daylight+col*.0001+west*.0001 : col*mix(vec3(1.),vec3(.168,.14,.102),west),1.);
}""")
sky['isDay'].value=day
sky['rn'].value=4;skydraw=ctx.vertex_array(sky,[])
hp=ctx.program(vertex_shader="""#version 330
in vec3 p,color;
in float r;
in vec2 corner;
uniform vec3 front,right,up;
uniform mat4 vp;
uniform float flip;
out vec2 xy;
out vec3 col;
void main(){
 vec3 w=p;
 if(flip<0.)w.z=.164-w.z;
 vec4 clip=vp*vec4(w,1.);
 float rad=max(r,clip.w*.005);
 col=color*min(1.,r/rad)*exp(-abs(clip.w)*.0019);
 gl_Position=vp*vec4(w+rad*(corner.x*right+corner.y*up)-front*min(r*.38,.79),1.);
 xy=corner;
}""",fragment_shader="""#version 330
in vec2 xy;in vec3 col;out vec4 frag;
void main(){float d=length(xy);float e=.24*exp(-d*4.9)+.63*exp(-d*19.)+.128*exp(-abs(xy.y)*48.-abs(xy.x)*4.);frag=vec4(e*col,0);}
""")
rect=np.array([[-1,-1],[1,-1],[1,1],[-1,-1],[1,1],[-1,1]],'f')
halos=np.load('glow.npy')
hd=ctx.vertex_array(hp,[(ctx.buffer(rect.tobytes()),'2f','corner'),(ctx.buffer(halos.tobytes()),'3f 1f 3f /i','p','r','color')])
def target(w,h,depth=True,dt='f2'):
    t=ctx.texture((w,h),4,dtype=dt)
    t.repeat_x=t.repeat_y=False
    return t,ctx.framebuffer([t],ctx.depth_renderbuffer((w,h)) if depth else None)
a,fb=target(W,H)
b,rf=target(W//2,H//2)
sumt,sumb=target(W,H,False)
out,outfb=target(W,H,False,'f1')
dummy=ctx.texture((2,2),4)
def view(t,jx,jy,flip):
    pt,F,R,U,fov=pose(t)
    near=max(.105,min(pt[2]*.074,19))
    far=4200.
    scale=math.tan(math.radians(fov*.5))
    vp=np.eye(4);vp[:3,:3]=np.array([R/scale+F*jx/W,U*(W/H)/scale+F*jy/H,F*(far+near)/(far-near)])
    vp[3,:3]=F;vp[:,3]=-(vp[:,:3]@pt);vp[2,3]-=2*near*far/(far-near)
    vp=vp.T.astype('f').tobytes()
    sky['basis'].write(np.asarray([R*scale,U*scale*(H/W),F],'f').__mul__(np.array([1,1,flip],'f')).tobytes())
    sky['clock'].value=t;sky['west'].value=float(np.clip((-pt[0]-300)/40,0,1)*np.clip((95-pt[2])/67,0,1))
    ctx.disable(m.DEPTH_TEST|m.BLEND)
    ctx.clear(0.,0.,0.,1.,depth=1.)
    skydraw.render(vertices=3)
    ctx.enable(m.DEPTH_TEST)
    stage['vp'].write(vp);stage['flip'].value=flip;stage['clock'].value=t
    pt[2]=pt[2]*flip+(.164 if flip<0 else 0)
    stage['eye'].value=tuple(pt)
    scene.render()
    hp['vp'].write(vp);hp['front'].value=tuple(F);hp['right'].value=tuple(R);hp['up'].value=tuple(U);hp['flip'].value=flip
    ctx.enable(m.BLEND);ctx.blend_func=m.ONE,m.ONE
    if not day:hd.render(vertices=6,instances=len(halos))
    ctx.disable(m.DEPTH_TEST|m.BLEND)
add=ctx.program(vertex_shader=full,fragment_shader="""#version 330
uniform sampler2D pic;uniform float weight;in vec2 uv;out vec4 frag;
void main(){vec3 c=texture(pic,uv).rgb;frag=vec4(c*c*weight,1.);}
""")
add['pic'].value=6;ad=ctx.vertex_array(add,[])
tonemap=ctx.program(vertex_shader=full,fragment_shader="""#version 330
uniform sampler2D pic;
uniform bool isDay;
uniform float time;
in vec2 uv;out vec4 frag;
vec3 tap(float l){return sqrt(max(textureLod(pic,uv,l).rgb,vec3(0.)));}
void main(){
 vec3 v=tap(0.);
 vec3 bloom=.132*max(tap(2.)-.4,0.)+.23*max(tap(3.)-.27,0.)+.237*max(tap(4.)-.232,0.)+.17*max(tap(5.)-.212,0.)+.138*max(tap(6.)-.166,0.);
 v=isDay ? v*1.061+bloom*.082 : v*1.085+bloom;
 vec2 pos=uv-.5;
 v=mix(v,vec3(dot(v,vec3(.241,.674,.085))),isDay ? -.047 : -.116);
 v=clamp(v-.023,0.,20.);
 v=v*(1.-(isDay ? .185 : .53)*dot(pos,pos));
 v=isDay ? min(vec3(.995),v) : 0.73*min(v/.73,1.)+.269*(1.-exp(-max(v-.73,0.)*3.399));
 v+=vec3(.007,.012,.024);
 float grain=fract(52.982*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))+time*6.));
 v+=(grain-.5)*.011;
 v*=1.-smoothstep(40.82,41.2367,time);
 frag=vec4(v,1.);
}
""")
tonemap['isDay'].value=day
tonemap['pic'].value=7;td=ctx.vertex_array(tonemap,[])
if day:
    sunprog=ctx.program(vertex_shader="""#version 330
    in vec3 pos; in vec2 st; in float mt; uniform vec2 center; uniform float span;
    out vec2 T;flat out int K;
    void main(){T=st;K=int(mt+.5);gl_Position=vec4(2.*(pos.xy-center-vec2(.644,-.419)*pos.z)/span,-pos.z/100.,1.);}
    """,fragment_shader="""#version 330
    in vec2 T;flat in int K;
    uniform sampler2D leaves,atlas;
    void main(){if(K==10)discard;if(K==9&&texture(leaves,T).r<.23)discard;if(K==11&&texture(atlas,vec2(T.x,1.-T.y)).r<.3)discard;}
    """)
    sunprog['leaves'].value=0;sunprog['atlas'].value=1
    shadevao=ctx.vertex_array(sunprog,[(ctx.buffer(verts.tobytes()),'3f 24x 2f 1f 4x','pos','st','mt')],ctx.buffer(idx.tobytes()))
    def shade(size):
        d=ctx.depth_texture((size,size));d.compare_func='';d.repeat_x=False;d.repeat_y=False
        return d,ctx.framebuffer(depth_attachment=d)
    def drawshadow(shf,span,center):
        sunprog['center'].value=center;sunprog['span'].value=span
        shf.use();ctx.enable(m.DEPTH_TEST);shf.clear();shadevao.render()
        ctx.disable(m.DEPTH_TEST)
    fartex,farfb=shade(6144)
    drawshadow(farfb,2250.,(492.,130.))
    fartex.use(9)
    stage['wideDepth'].value=9
    depth,shf=shade(4096)
    span=153. if test=='water' else (76. if test in ('garden','cafe') else 184.)
    stage['shadowDepth'].value=8;stage['shadowSpan'].value=span
    focus=None

def frame(t,num):
    global focus
    if day:
        p0,f0,*_=pose(t)
        focusTarget=p0[:2]+f0[:2]*min(32.,span*.235)
        center=tuple(np.rint(focusTarget/(span/4.))*(span/4.))
        if test=='water':center=(86.,-27.)
        if test in ('garden','cafe'):center=(681.,338.)
        if focus!=center:
            drawshadow(shf,span,center)
            depth.use(8);stage['shadowOrigin'].value=center
            focus=center
    sumb.use();sumb.clear()
    add['weight'].value=1./num
    reflect=True
    stage['reflectOn'].value=int(reflect)
    if reflect:
        dummy.use(5);rf.use();view(t,0.,0.,-1)
    b.use(5)
    for j in range(num):
        tt=t+((j+.5)/num-.5)*.48/30.
        fb.use()
        view(tt,((j+.5)*.754877666%1-.5)*1.83,((j+.5)*.56984029%1-.5)*1.83,1)
        sumb.use();a.use(6)
        ctx.enable(m.BLEND);ctx.blend_func=m.ONE,m.ONE
        ad.render(vertices=3);ctx.disable(m.BLEND)
    sumt.build_mipmaps(max_level=6);sumt.use(7)
    outfb.use();tonemap['time'].value=t;td.render(vertices=3)
    return outfb.read(components=3,alignment=1)
def still(t,num=2):
    return Image.frombytes('RGB',res,frame(t,num)).transpose(Image.Transpose.FLIP_TOP_BOTTOM)
if __name__=='__main__':
    st=time.time()
    if test=='test':
        times=list(map(float,sys.argv[3:])) or [0,1.6,2.9,3.7,5,7.8,9.75,10.9,11.8,12.9,13.9,14.95,16.3,18,19.7,21.2,22.9,24.1,25.4,28.2,32.23,36.53,39.9]
        im=Image.new('RGB',(W*2,(H+24)*((len(times)+1)//2)))
        draw=ImageDraw.Draw(im)
        for i,t in enumerate(times):
            x=W*(i%2);y=(H+24)*(i//2)
            im.paste(still(t),(x,y));draw.text((x+3,y+H+4),str(t))
        im.save('day-check.jpg' if day else 'night-check.jpg',quality=94)
    elif test=='still':
        for t in map(float,sys.argv[3:]):still(t,5).save(('day' if day else 'night')+'-%.2f.jpg'%t,quality=97)
    elif test=='video':
        num=int(sys.argv[3]);n=int(sys.argv[4]);
        if W%2 or H%2 or num<1 or n<1 or n>1237:
            raise ValueError('Use even video dimensions, positive samples and 1 to 1237 frames')
        print(W,H,num,n,flush=True)
        proc=subprocess.Popen(['ffmpeg','-hide_banner','-loglevel','warning','-y','-f','rawvideo','-s',str(W)+'x'+str(H),'-pix_fmt','rgb24','-r','30','-i','-','-vf','vflip,scale=out_color_matrix=bt709,format=yuv420p','-an','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','7','-preset','veryfast','-crf','16','-movflags','+faststart','-metadata','comment=Map data via OpenFreeMap / OpenMapTiles / © OpenStreetMap contributors, ODbL | https://www.openstreetmap.org/copyright','day.mp4' if day else 'night.mp4'],stdin=subprocess.PIPE)
        for i in range(n):
            proc.stdin.write(frame(i/30.,num))
            if i%50==0: print(i,round(time.time()-st,1),flush=True)
        proc.stdin.close()
        if proc.wait(): raise RuntimeError("FFmpeg failed")
    else:
        raise SystemExit('Modes: test / still / video. Add --day for sunlight.')
    print('Elapsed',time.time()-st,flush=True)
