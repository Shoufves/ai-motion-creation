#version 330
//sky05
uniform vec4 ride,cam,wave;
uniform float num;
uniform int layer;
in vec2 st;
out vec3 vtx;
out vec3 local;
flat out vec3 seed;
void main(){
    float i=floor(st.y*num+.0004);
    float u=st.x,v=fract(st.y*num+.0004)*2.;
    float a=hash(i*1.83+12.+float(layer)*.51),b=hash(i*2.1+42.),c=hash(i*4.31+77.);
    seed=vec3(a,b,c);
    float z=(i+.49*a)*110./num+3.;
    float dz=z-ride.x;
    float span=layer==2?1.97+1.84*a:layer==1?.31+.89*a:.031+.183*a;
    float side=b<.44?-1.:1.;
    float x=side*(1.66+4.7*b+1.1*span);
    float y=sin(z*.166)*4.+9.6*(c-.5)+.59*span;
    float face=TAU*v+sin(i);
    float k=2.*u-1.;
    float width=sqrt(max(0.,1.-k*k));
    vec2 point=vec2(cos(face),sin(face))*width;
    vec3 stone=vec3(point.x*.52,k*1.45,point.y*.82);
    stone.yz=rot(.49+.65*a+.0017*ride.x)*stone.yz;
    stone.xy=rot(b*2.21+.06*z)*stone.xy;
    vec4 g=textureLod(paint,stone.xy*.16+stone.z*.11+seed.xy,2.);
    stone*=vec3(.91+.67*g.g,.79+.48*g.g,.78+.49*g.g);
    vec2 orbit=rot(.29+.37*sin(.073*z))*vec2(x,y);
    vtx=vec3(orbit,z)+stone*span;
    local=vec3(point.x,k,point.y);
    vtx.y-=.67*sin(ride.x*.18);
    gl_Position=lens05(vtx-vec3(0.,.0,ride.x),cam.xy,cam.z,cam.w);
}
