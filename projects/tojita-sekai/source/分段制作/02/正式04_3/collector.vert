#version 330
in vec3 xyz,normal,sty;
out vec3 N,U,W;
out float depth;
uniform float clock,theta;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float e(float a,float b){return smoothstep(a,b,clock);}
void main(){
 vec3 p=xyz;
 U=sty;N=normal;
 if(sty.z>20.){
   p.xy=rot(theta)*(p.xy-vec2(2.57,-.42))+vec2(2.57,-.42);
   U.z-=20.;
   N.xy=rot(theta)*N.xy;
 }
 if(U.z>=14.){
   float t=clock*.131+U.z*5.;
   p.x+=U.y*(.054*sin(6.*U.y-t)+.022*sin(24.*U.y-2.9*t)+.061*cos(2.*t));
 }
 W=p;
 float u=clamp((clock-2190.)/78.,0.,1.);
 float z=-(1.-u)*(32.2-4.67*u);
 float enter=e(2166.,2191.);
 vec2 ctr=vec2(2164.-1364.*enter,332.+118.*enter);
 float reach=23.3*(1.-clamp((clock-2166.)/24.,0.,1.))+.02;
 float roll=-.081-.159*enter+.348*e(2193.,2229.)-.294*e(2232.,2268.);
 vec3 cam=vec3(-1.2+2.21*e(2195.,2229.)-1.01*e(2232.,2268.),
               -.46-.79*e(2202.,2219.)+1.28*e(2216.,2234.)-.03*e(2238.,2268.),z-reach);
 float lens=863.+110.*e(2234.,2268.);
 vec2 shift=vec2(57.*sin(u*6.28)-153.*e(2198.,2213.)*(1.-e(2222.,2243.)),100.*sin(2.*u*3.14159));
 vec3 v=p-cam;
 depth=v.z;
 vec2 screen=rot(-roll)*(lens*v.xy+shift*v.z)+(ctr-vec2(800.,450.))*v.z;
 gl_Position=vec4(screen/vec2(800.,450.),.9998*v.z-.084,v.z);
}
