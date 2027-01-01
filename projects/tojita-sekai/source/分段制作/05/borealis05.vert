#version 330
//sky05
uniform vec4 cam,ride,wave;
uniform int page,layer;
uniform float num;
in vec2 st;
out vec3 uv;
flat out vec3 seeds;
void main(){
    float i=floor(st.y*num+.001);
    float v=fract(st.y*num+.001)*2.;
    float u=st.x;
    float a=hash(i*2.23+13.1+float(layer)*.77);
    float b=hash(i*3.25+57.32);
    float c=hash(i*1.41+.17);
    seeds=vec3(a,b,c);
    float s=mod(i,2.)*2.-1.;
    float z=4.+(i+b*.51)*106./num;
    float depth=z-ride.x;
    float span=layer==0?27.:layer==1?13.:5.5;
    float x=(u-.5)*span*2.+(a-.5)*6.;
    float height=layer==0?8.+b*12.:layer==1?.39+.74*a:.026+.15*pow(a,3.);
    float repeat0=layer==0?1.:layer==1?.47:.21;
    float d=.74*sin(.38*x+a*3.)+.54*sin(x*.241+8.31*b);
    float y=3.3+sq(x*.26)+2.*a+.121*x+2.18*d;
    float lean=.071+.51*pow(a,2.);
    if(page==3){
        x*=.77;
        y=3.41+2.*a+pow(abs(x*.396),1.35)+d*.64;
    }
    if(layer!=0)y+=4.*(c-.5);
    float fringe=sin(u*PI)*(.79+.27*sin(u*PI*4.+i));
    y+=v*height*fringe;
    x+=lean*v*height*fringe;
    float theta=.32*sin(z*.086)-.54*s+.09*a;
    vec2 xy;
    if(page==2)xy=rot(theta)*vec2(x,s*y);
    else xy=rot(1.25+.19*s+.17*sin(z*.12))*vec2(x,s*y);
    depth+=.24*b*x+.017*x*x-.31*height*v+.24*d;
    vec2 offset=vec2(sin(.094*ride.x),cos(.072*ride.x))*.66;
    if(page==3)offset+=vec2(1.3,-.53)*sin(.088*ride.x);
    gl_Position=lens05(vec3(xy-offset,depth),cam.xy,cam.z,cam.w);
    uv=vec3(u,v,z);
}
