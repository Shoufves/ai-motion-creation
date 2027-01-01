#version 330
in vec3 xyz,normal,sty;
uniform vec3 eye05,lens05;
uniform mat3 axes05;
uniform float f;
out vec3 P,N,T;
out float depth;
void main(){
  vec3 w=xyz;
  T=sty;
  N=normal;
  // The old inspection flags remain pegged to the metal cleats.
  if(sty.z>=11.&&sty.z<13.){
    float t=sty.y,phase=sty.z*14.6;
    float gust=smoothstep(1663.,1698.,f)-.62*smoothstep(1701.,1743.,f);
    float reach=smoothstep(.0,.91,t);
    float swing=gust*(.94+.085*cos(phase))+.105*sin(.094*f+phase-4.*t);
    w.z+=t*(.217+swing*.788)+reach*(.077*sin(11.*t-f*.22));
    w.y-=t*t*(.14+swing*.609)+t*.12*sin(8.*t-f*.152+phase);
    w.x+=reach*.212*sin(5.*t-.09*f+phase);
  }
  P=w;
  vec3 v=axes05*(w-eye05);
  depth=v.z;
  vec2 shift=(lens05.xy-vec2(800.,450.))*v.z;
  gl_Position=vec4((v.xy*lens05.z+shift)/vec2(800.,450.),v.z-.084,v.z);
}
