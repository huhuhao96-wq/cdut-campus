#version 330
uniform mat4 vp;
uniform float flip;
uniform float clock;
in vec3 pos,normal,albedo;
in vec2 st;
in float mt,tag;
out vec3 p,n,c;
out vec2 uv;
flat out int k;
flat out float code;
void main(){
 p=pos;n=normal;uv=st;c=albedo;k=int(mt+.5);code=tag;
 if(tag>=100.){
   float unit=floor(tag*.1),piece=mod(tag,10.);
   float dir=mod(unit,2.)*2.-1.;
   float rate=5.+.49*sin(unit*13.);
   float t=clock*rate+unit*1.367;
   p.x+=dir*(clock-6.)*rate*.19;
   float s=piece<3.?-1.:1.;
   if(piece==1.||piece==3.){
       float v=1.-smoothstep(.08,.96,p.z);
       p.x+=v*s*(.27*sin(t)*dir-.17);
       p.z+=v*.105*max(0.,s*cos(t));
   }else if(piece==2.||piece==4.){
       p.x+=s*(.108-.164*sin(t)*dir)*(1.-smoothstep(.9,1.38,p.z));
   }
   if(piece<6.)p.z+=.029*cos(2.*t)*smoothstep(.37,.86,p.z);
 }
 vec3 q=p;
 if(flip<0.)q.z=.164-q.z;
 gl_Position=vp*vec4(q,1.);
}
