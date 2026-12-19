#version 330
uniform sampler2D leaves,atlas,lux,field,mirror,randmap;
uniform vec3 eye;
uniform vec2 size;
uniform float flip,clock;
uniform int reflectOn;
in vec3 p,n,c;
in vec2 uv;
flat in int k;
flat in float code;
uniform sampler2D shadowDepth,wideDepth; uniform float shadowSpan; uniform vec2 shadowOrigin;
out vec4 frag;
float hash(vec2 v){vec3 h=fract(vec3(v.xyx)*vec3(.1031,.103,.0973));h+=dot(h,h.yzx+33.33);return fract((h.x+h.y)*h.z);}
float noise(vec2 q){return texture(randmap,q*.001953125).r;}
float grid(vec2 coords,float r){
 vec2 w=max(fwidth(coords),vec2(.0001));
 vec2 d=abs(fract(coords+.5)-.5);
 vec2 g=1.-smoothstep(vec2(r)-.5*w,vec2(r)+.5*w,d);
 return max(g.x,g.y)*(1.-smoothstep(.22,1.2,max(w.x,w.y)));
}
float stripe(float x,float w){return 1.-smoothstep(w,w+max(.001,fwidth(x)),abs(x));}
void main(){
 if(flip<0.&&(k==10||p.z<.083))discard;
 vec3 ray=p-eye;
 float dist=max(.001,length(ray));vec3 D=ray/dist;
 vec3 N=normalize(n);if(dot(N,D)>0.)N*=-1.;
 vec3 moon=normalize(vec3(.856,.47,.32));
 vec3 fog=vec3(.175,.246,.384)+.069*max(0.,dot(moon,D));
 vec3 col=c;vec2 xy=p.xy;
 vec2 q=abs(N.z)>.6?p.xy:vec2(dot(p.xy,normalize(vec2(N.y+.00001,-N.x))),p.z);
 vec3 pool=texture(lux,vec2(.5)+(xy-vec2(475.,100.))*3./6656.).rgb*2.;
 if(abs(xy.x-475.)>1090.||abs(xy.y-100.)>1090.)pool=vec3(0.);
 vec3 ambient=vec3(.215,.275,.411)+vec3(.162,.181,.234)*max(dot(moon,N),0.);
 ambient+=.036*N.z;
 vec3 light=ambient+pool*(.79/(1.+.038*p.z*p.z));
 float grain=noise(q*187.1);
 float shag=noise(q*4.4);
 if(code>=100. && mod(code,10.)==6.){
    if(length(uv-.5)>.47)discard;
    col=vec3(.172,.139,.131)+.09*pool;
 }
 else if(k==7){
    col=c;
    if(c.y<.11 && abs(p.x+334.)<.81){
       float a=atan(p.x+334.,mod(p.y+12.,2.45)-1.225);
       col*=.76+.24*cos(16.*a);
    }
 }
 else if(k==11){
    vec2 tt=vec2(uv.x,1.-uv.y);
    float m=texture(atlas,tt).r;
    float sh=texture(atlas,tt+vec2(-.0012,-.00031)).r;
    if(max(m,sh)<.18)discard;
    col=mix(vec3(.185,.086,.019),c*mix(.39,.77,m)*(.84+.22*sin(7.*p.z)),smoothstep(.12,.68,m));
    if(p.x< -310.)col*=vec3(.74,.76,.89);
 }
 else if(k==9){
    float alpha=texture(leaves,uv).r;
    if(alpha<.142)discard;
    vec2 a=(uv-.5)*2.;
    float occ=clamp(1.-dot(a,a)*.59,0.,1.);
    col=c*(.36+alpha*.86)*(.71+occ*.42)*(.57+uv.y*.65)*(ambient*1.16+pool*(.63/(1.+.028*p.z*p.z)));
 }
 else if(k==10){
    vec2 q=p.xy;
    float a=noise(q*vec2(3.,15.)+clock*.59)-.5;
    float b=noise(q*vec2(19.,4.)-clock*.88)-.5;
    float ripple=sin((q.x*9.+q.y*3.8)+clock*1.79+shag*4.)*.33+a*.7+b*.28;
    vec2 offs=vec2(b*.008,.028*ripple)*clamp(88./dist,.025,1.1);
    vec3 ref=reflectOn!=0?texture(mirror,clamp(gl_FragCoord.xy/size+offs,.002,.998)).rgb:vec3(.07,.131,.209);
    col=mix(vec3(.021,.094,.104)+shag*.013,ref*vec3(.901,.946,.991),.36+.44*pow(1.-abs(D.z),1.31));
    col+=pool*.16+vec3(.561,.72,.94)*pow(max(0.,dot(reflect(D,normalize(vec3(a,b,8.))),moon)),128.)*.81;
 }
 else if(k==1 || k==2 || k==3){
    vec2 f=fract(uv);vec2 cell=floor(uv);
    float h=hash(cell+floor(n.xy*4.+.5)+vec2(code,code*2.3)+5.);
    float orient=hash(vec2(floor(p.z/3.6),floor(p.x*.012)));
    float area=1.;
    if(k==1)area=smoothstep(.073,.086,f.x)*smoothstep(.081,.095,1.-f.x)*smoothstep(.212,.228,f.y)*smoothstep(.10,.115,1.-f.y);
    if(k==2)area=smoothstep(.455,.469,f.y)*smoothstep(.053,.068,1.-f.y);
    if(k==3)area=step(.28,f.x)*step(.422,f.y)*step(f.y,.914);
    float lit=step(k==3?.788:(k==2?.316:.433),h);
    vec3 color=vec3(1.,.694,.411);
    if(hash(cell+floor(n.xy*4.+.5)+code+12.7)>.786)color=vec3(.735,.807,.945);
    if(k==3)color=mix(vec3(1.,.812,.604),vec3(.81,.892,1.),step(.42,hash(cell+11.)));
    float shine=hash(cell+1.961)*.34+.56;
    vec3 glass=vec3(.058,.092,.142)+vec3(.076,.081,.095)*max(0.,reflect(D,N).z);
    float contrast=.68+.32*f.y;
    float mullion=0.;
    if(k!=3){
       mullion=grid(uv*vec2(k==1?4.:5.,1.),.026);
       mullion=max(mullion,stripe(f.y-.714,.012));
       float blinds=.84+.16*smoothstep(.36,.44,f.y)+.051*sin(f.x*42.+h*34.);
       contrast*=blinds;
       if(f.y<.44+.13*hash(cell+floor(f.x*4.)+.772))contrast*=.64;
       contrast+=.58*stripe(f.y-.82+.046*D.z,.014)*step(.21,f.x)*step(f.x,.84);
       contrast*=.8+.16*smoothstep(.01,.3,f.x);
    }else{contrast*=.94;}
    glass+=lit*color*shine*contrast*(k==3?1.32:1.07);
    glass=mix(glass,vec3(.156,.181,.222)+lit*vec3(.179,.106,.07),mullion*.96);
    float halo=.06*(1.-area)*lit*(.4+.6*f.y);
    col=mix(c*(light+vec3(.115,.073,.018)*orient)*(1.-grid(q*vec2(5,8),.026)*.122)+halo*color,glass,area);
    if(k==3)col*=.675;
    if(p.x< -105. && p.x> -173. && p.y< -33.)col*=vec3(.35,.37,.42);

    if(k==2 && p.x>50. && p.x<87.){
        float sill=(1.-smoothstep(.43,.474,f.y));
        col=mix(col,c*(light+.065)*(1.-.168*grid(q*vec2(9.,9.),.03)),sill);
    }
 }
 else{
    float variation=.93+.09*grain+.056*(shag-.5);
    if(k==8){
       variation+=.08*(noise(q*.85)-.5)-.246*grid(q/vec2(1.26,.83),.008);
       if(abs(p.x+317.44)<2.87 && abs(abs(p.y+9.74)-10.54)<2.83){
           float d=abs(abs(p.y+9.74)-10.54);
           float beam=exp(-abs(d-2.22)*2.51);
           float bz=min(abs(p.z-2.034),abs(p.z-7.4));
           float tmp=exp(-1.38*bz)+.66*exp(-1.53*abs(p.z-9.055));
           light=ambient*.55+vec3(1.,.881,.736)*(.227+.234*beam+(.22+.44*beam)*tmp);
           if(p.z<1.68)light=vec3(1.,.927,.851)*(.763+.434*exp(-abs(p.z-1.65)*4.8));
           variation+=.126*noise(q*78.)-.06;
           if(p.z<1.68)variation+=.34*(noise(q*13.)-.43);
           else variation+=.07*grid(vec2(d,p.z)*vec2(.57,1.53),.014);
       }
       if(p.x>9.&&p.x<17.&&abs(p.y+12.)<20.)light+=vec3(.218,.153,.058);
    }
    if(k==4){
       variation-=.283*grid(q*vec2(1.55,1.95),.012);
       variation+=.074*(noise(floor(q*vec2(1.55,1.95)))-.5);
       if(xy.x<0.&&abs(xy.y+12.)<8.42){
          light+=vec3(.201,.123,.068)*(.59+.41*cos((xy.x+317.)*.392699));
          light*=.76+.24*(1.-smoothstep(2.,7.,abs(xy.y+12.)));
       }
    }
    if(k==14){variation-=.123*grid(q*.4,.008);variation+=.089*noise(q*.2);}
    if(k==6){variation=.84+.21*shag+.24*noise(q*38.);light+=vec3(.024,.079,.031);}
    if(k==12){col=texture(field,uv).rgb;light=vec3(.638,.688,.78)+pool*.165;variation=.871+.206*grain+.086*(shag-.5);}
    if(k==5){variation=.82+.23*grain+.16*shag;}
    if(k==15)variation+=.26*noise(q*vec2(44.,2.1));
    if(k==13)light+=vec3(.194,.221,.238)*pow(max(0.,reflect(D,N).z),2.);
    if(k==0&&p.z>2.)light+=vec3(.062,.036,.009);
    if(k==0&&abs(xy.x+145.)<80.&&xy.y>53.&&xy.y<241.)light+=vec3(.256,.29,.32);
    if(p.x> -310.&&p.x< -303.&&p.z>3.8&&abs(p.y+9.74)<9.)light+=vec3(.252,.21,.13);
    if(k==5 && p.x< -318. && p.x> -382.){
      float d=abs(p.y+9.74);
      light=ambient*1.24+pool*.674;
      light+=vec3(.329,.304,.277)*exp(-abs(d-6.97)*1.132)*exp(-abs(p.x+320.)*.061);
      light+=vec3(.203,.256,.301)*exp(-abs(d-1.15)*2.86)*exp(-abs(p.x+320.)*.118);
    }
    col*=variation*light;
 }

 // Sculpture. Highlights from above, side lights and silver edge reflections.
 if(p.x> -134. && p.x< -130. && abs(p.y+13.37)<3.6 && p.z>2.823 && k==13) {
   vec3 r=reflect(D,N);
   float f=pow(1.-abs(dot(-D,N)),3.);
   float skyband=smoothstep(.0,.06,r.z);
   float la=pow(max(0.,dot(r,normalize(vec3(-.88,.53,.375)))),9.);
   float lb=pow(max(0.,dot(r,normalize(vec3(-.38,-.76,.643)))),16.);
   float highlight=exp(-abs(abs(r.y)-.73)*22.)+.85*exp(-abs(r.z-.43)*13.);
   float top=pow(max(0.,N.z),1.5);
   col=vec3(.204,.191,.164)+skyband*vec3(.179,.226,.266)+vec3(.4,.357,.27)*top;
   col+=vec3(1.,.871,.647)*(.46*highlight+1.15*la)+lb*vec3(.725,.881,1.19);
   col+=vec3(.327,.346,.405)*f;col*=.842;
   col*=.932+.063*grain;
 }
 if(p.x> -142.&&p.x< -127.&&abs(p.y+13.37)<8.4&&p.z<3.65 && (k==0||k==13||k==8||k==6||k==9)){
   col+=c*vec3(.205,.181,.136);
   if(k==0 && c.r>c.g*2.7)col=c*(.732+.115*N.z+.068*shag);
   if(k==13 && c.r>.84 && c.g<.68 && c.b<.32)col=c*.784;
   if(k==0 && c.r>.84 && c.g<.68 && c.b<.32)col=c*.833;
   if(k==8 && p.x< -136.)col*=.728;
 }
 if(p.x> -140.&&p.x< -133.&&k==11)col*=.816;
 vec2 local=mat2(.941075,-.338197,.338197,.941075)*(p.xy-vec2(1170.,131.));
 if(local.x< -44. && local.x> -65. && abs(local.y)<75.7){
    if(k==0 || k==13 || k==8 || k==14){
      float lit=.47*max(0.,dot(N,normalize(vec3(.919,.41,.838))))+.214*max(N.z,0.);
      col=c*(vec3(.464,.529,.632)+lit*vec3(.61,.628,.659))*(.978+.022*grain);
      if(k==0&&c.b>1.76*c.r)col+=c*.183;
      if(k==0&&c.r>.81)col+=vec3(.13,.108,.076);
      if(p.z>8.2 && N.z<-.6)col*=.72;
    }
    if(k==11)col*=1.21;
 }


 bool waterArea=p.x>10.6&&p.x<93.&&p.y> -50.&&p.y<20.&&p.z>.22;
 if(waterArea){
   if(k==8 && p.z>3.7 && abs(N.z)<.35){
     vec2 tile=q*vec2(7.7,7.94);
     float pat=(.959+.078*hash(floor(tile))-.26*grid(tile,.047))*(.936+.123*noise(q*.57));
     float streak=1.-.133*noise(vec2(q.x*4.,q.y*.27));
     col=c*vec3(.617,.622,.662)*pat*streak;
   }
   if(k==2 && p.x>12. && p.z>3.746){
     vec2 bay=floor(uv*vec2(4.,1.));
     float who=hash(bay+floor(p.z*.284)*.912);
     float drape=step(.58,hash(bay+42.7));
     vec3 tint=mix(vec3(.885,.754,.526),vec3(.653,.738,.731),step(.6,who));
     float lit=step(.564,hash(floor(uv)+floor(p.z*.286)*16.3));
     float shine=.61+.236*who;
     float blinds=.67+.106*cos(uv.x*83.+who)+.16*drape;
     vec3 night=vec3(.084,.139,.184)+vec3(.133,.141,.122)*drape;
     col=mix(night,tint*shine*blinds,lit)+vec3(.061,.093,.111)*max(0.,reflect(D,N).z);
     col+=vec3(.413,.395,.327)*stripe(fract(uv.y)-.583,.013)*lit*step(.41,who);
   }
   if(k==13)col=c*(vec3(.486,.501,.543)+.16*max(N.z,0.)+.125*max(0.,-N.y));
   if(k==8&&p.z<3.7)col=c*(vec3(.287,.329,.385)+.323*pool+.131*max(0.,N.x));
   if(p.z<.56)col*=.769;
   if(p.x<81.7&&p.z<3.74&&p.y> -30.)col*=.61;
 }
 if(p.x>636.&&p.x<727.&&p.y>315.&&p.y<371.){
   if(k==8 && c.x>c.y*1.55 && abs(N.z)<.6) {
     vec2 tiles=q*vec2(3.78,11.61);tiles.x+=.5*mod(floor(tiles.y),2.);
     vec3 rgb=c*(.873+.199*hash(floor(tiles)));
     col=mix(rgb,vec3(.328,.245,.199),grid(tiles,.039)*.68);
     col*=vec3(.59,.564,.57)+.44*pool/(1.+.081*p.z*p.z);
   }
   if(k==13 && c.z>c.x*1.31){
     float pane=hash(floor(q*vec2(.926,.34)));
     vec3 sky=vec3(.152,.228,.311);
     float reflection=pow(abs(reflect(D,N).z),.76);
     col=c*.437+sky*(.361+.706*reflection)+vec3(.355,.231,.132)*pane;
     float floorline=clamp(1.-abs(p.z-1.05)*1.64,0.,1.);
     col+=floorline*vec3(.139,.062,.024)*stripe(fract(q.x*1.923)-.5,.122);
     col+=.36*stripe(fract(p.z*.924)-.58,.009)*vec3(1.,.752,.445)*step(.513,pane);
   }
   if(k==4 || k==0 || k==13 || k==9)col+=c*vec3(.115,.121,.127);
   if(p.y>322.5 && (k==0 || k==4 || k==13 || k==9 || k==8)){
      col*=vec3(.83,.866,.897);
      if(k==13 && c.z>c.x*1.31)col*=.715;
      if(k==4 || k==13){
          col*=vec3(.787,.87,.883);
          if(k==4) col+=.034;
      }
   }
   if(k==11&&p.y>322.5)col*=.91;
   if(k==11 && code>=32.)col*=vec3(.895,.947,1.);
   if(k==11 && code>=32. && p.y<323.){
      float a=texture(atlas,vec2(uv.x,1.-uv.y)).r;
      col=mix(vec3(.015,.028,.031),c*.617,a);
   }
 }


 float fogAmt=1.-exp(-dist*.00091*max(.177,1.-eye.z*.00218));
 if(k==6 && dist>320.){
   float streaks=noise(p.xy*.014)+noise(p.xy*.151)*.47;
   col*=.69+.36*streaks;
 }
 if(k==14 && eye.z>29.)col*=1.17;
 if(k==3||k==6)fogAmt=mix(fogAmt,.949,smoothstep(1740.,3720.,dist));
 if(k==13 && p.x>978.&&p.x<1042.&&p.y>68.&&p.y<98.&&p.z>12.7&&p.z<23.1)
     col+=vec3(.031,.075,.108);
 if(k==7 && p.x>1000.&&p.x<1200.&&p.z>20.)col*=.725;

 if(k==7 || k==11)fogAmt*=.93;
 float gateview=clamp((-eye.x-300.)/40.,0.,1.)*clamp((95.-eye.z)/67.,0.,1.);
 fog*=mix(vec3(1.),vec3(.23,.21,.183),gateview);
 if(p.x> -305.)col*=mix(1.,.23,gateview);
 if(p.x< -314.&&p.x> -382.&&k!=11){
   float grey=dot(col,vec3(.237,.674,.089));
   col=mix(col,grey*vec3(1.036,1.015,.992),gateview*.472);
   if(k==5||k==4)col+=gateview*vec3(.057,.039,.012);
 }
 if(p.x> -310. && p.x< -305. && k==0)col=min(col,vec3(.479,.353,.139));
 // Overcast daylight plate, occlusion from the same scene meshes.
 vec2 vq=(p.xy-shadowOrigin-vec2(.644,-.419)*p.z)/shadowSpan+.5;
 float vis=0.;
 float nearWeight=1.-smoothstep(.19,.298,dist/shadowSpan);
 vec2 broad=(p.xy-vec2(492.,130.)-vec2(.644,-.419)*p.z)/2250.+.5;
 float shade=0.;
 if(nearWeight<.999){
 for(int j=0;j<4;j++){
   vec2 uvShadow=broad+vec2(float(j%2)-.5,float(j/2)-.5)/6144.;
   float dz=.50-p.z/200.-texture(wideDepth,uvShadow).r;
   shade+=.25*(1.-smoothstep(.00054,.0014,dz));
 }
 if(min(broad.x,broad.y)<0.||max(broad.x,broad.y)>1.)shade=.76;
 }
 if(nearWeight>.001){
 for(int j=0;j<10;j++){
    float a=float(j)*2.39996;
    vec2 vv=vq+vec2(cos(a),sin(a))*(.74*sqrt(float(j))/4096.);
    float above=.50-p.z/200.-texture(shadowDepth,vv).r;
    vis+=1.-smoothstep(.00007,.00043,above);
 }
 vis=clamp(vis*.1+.02,0.,1.);
 }
 vis=mix(shade,vis,nearWeight);
 vec3 sun=normalize(vec3(.644,-.419,1.));
 float fill=max(dot(N,sun),0.);
 vec3 lum=vec3(.495,.545,.604)+vec3(.52,.463,.388)*vis*(.445+.555*fill)+vec3(.099)*N.z;
 float ao=.84+.16*smoothstep(.07,.97,p.z);
 vec3 day=c*lum*ao;
 if(k==0)day*=.97+.037*grain;
 if(k==8){
    vec2 pat=q*vec2(7.75,7.83);
    if(c.r>c.g*1.61){pat=q*vec2(3.78,11.61);pat.x+=.5*mod(floor(pat.y),2.);day=c*lum*(.756+.199*hash(floor(pat)));day=mix(day,vec3(.36,.295,.265),grid(pat,.032)*.79);}
    else {
      if(!waterArea)pat=q*vec2(1.041,2.31);
      day*=.949+.114*hash(floor(pat))-.19*grid(pat,.042)-.101*noise(q*vec2(6.3,.394));
    }
 }
 if(k==14||k==15||k==16)day*=.829+.19*shag+.069*grain;
 if(k==7)day=clamp(c,vec3(0.),vec3(.772))*.989;
 if(k==11){
   float m=texture(atlas,vec2(uv.x,1.-uv.y)).r;
   day=mix(vec3(.115,.12,.126),min(c*vec3(.655,.667,.682),vec3(.971)),smoothstep(.24,.86,m));
 }
 if(k==4)day*=.952+.101*shag-.217*grid(q*vec2(1.4,2.4),.009)+.106*(noise(floor(q*vec2(1.4,2.4)))-.5);
 if(k==5)day*=.845+.138*grain+.122*shag;
 if(k==12)day=texture(field,uv).rgb*lum*(.934+.083*grain+.046*(shag-.5));
 if(k==13 && p.x> -134.&&p.x< -130.&&abs(p.y+13.37)<3.6&&p.z>2.823){
    vec3 spec=reflect(D,N);
    float shine=pow(max(0.,dot(spec,sun)),17.);
    day=vec3(.353,.345,.325)*(.56+.431*vis)+vec3(.43,.429,.441)*smoothstep(-.079,.111,spec.z)+.21*max(0.,N.z)+.46*shine;
 }
 if(k==6)day*=.86+.24*noise(q*2.54);
 if(k==9){
   float alpha=texture(leaves,uv).r;
   day=c*vec3(1.02,1.1,.927)*(.523+alpha*.851)*(.44+vis*.598)*(.878+.2*uv.y);
 }
 if(k==1||k==2||k==3){
    vec2 frac=fract(uv);
    vec2 coord=floor(uv*vec2(4,1))+floor(p.z*.286)*1.317;
    float random=hash(coord);
    float drape=step(.565,hash(coord+418.));
    vec3 panel=mix(vec3(.149,.223,.24),vec3(.731,.764,.722),.095+random*.657);
    panel+=vec3(.091,.078,.052)*drape*(.69+.19*cos(uv.x*48.));
    float border=grid(uv*vec2(4.,1.),.034);
    panel=mix(panel,vec3(.716,.744,.74),border);
    panel*=.72+.27*vis;
    if(k==2 && waterArea)day=panel*(.79+.27*smoothstep(4.,16.,p.z));
    else day=mix(day,panel,step(.07,frac.x)*step(frac.x,.93)*step(.18,frac.y)*step(frac.y,.87));
 }
 if(k==13 && !waterArea && c.z>1.31*c.x){
    float px=hash(floor(q*.84));
    day=mix(vec3(.163,.202,.24),vec3(.439,.485,.535),px*.47+max(0.,reflect(D,N).z));
    day+=vec3(.157,.134,.121)*stripe(fract(q.y*.68)-.43,.013);
    day*=.781+.211*vis;
 }
 if(waterArea&&p.z<3.737&&p.x<82.7&&p.y> -36.&&k!=10)day*=.52;
 if(waterArea&&p.z>3.7&&k==8&&abs(N.z)<.6)day*=1.049;
 if(k==8&&p.y< -57.&&p.y> -60.&&p.x>57.&&p.x<154.&&p.z<1.08)day*=.84+.16*noise(q*3.51)+.08*grain;
 if(k==13&&p.x>645.&&p.x<722.&&p.y>320.&&p.y<367.&&c.r>.36&&c.r>c.g*1.3)day*=.875;
 if(k==8&&p.x>655.&&p.x<707.&&p.y>315.&&p.y<323.&&p.z<1.105)day*=1.09;
 if(k==10){
    float drift=noise(p.xy*vec2(3.,15.)+clock*.38)-.5;
    float wave=noise(p.xy*vec2(19.,41.)-clock*.46)-.5;
    float ripple=noise(p.xy*vec2(13.,4.)+clock*.517)-.5;
    vec2 displace=vec2(.0024*drift,.017*ripple+.009*wave+.0047*sin(6.*p.x+22.*p.y+3.*shag+clock*1.27));
    vec3 reflection=texture(mirror,clamp(gl_FragCoord.xy/size+displace,.002,.998)).rgb;
    day=mix(vec3(.378,.394,.268)*(.87+.13*vis),reflection*vec3(.858,.886,.821),.291+.497*pow(1.-abs(D.z),4.8));
    day+=vec3(.081)*max(0.,grain-.38)+.067*drift+.02*shag+.12*wave;
 }
 col=mix(day,col,.0009);
 fog=vec3(.749,.809,.826);
 fogAmt=1.-exp(-dist*mix(.00128,.000315,smoothstep(88.,613.,abs(eye.z))));


 frag=vec4(mix(col,fog,clamp(fogAmt,0.,.93)),1);
}
