#version 330
//sky05
in vec2 st;
uniform float num;
uniform vec4 cam,ride;
out vec3 loc;
flat out vec3 info;
void main(){
    float i=floor(st.y*num+.001);
    float v=fract(st.y*num+.001)*2.;
    float a=hash(i+7.),b=hash(i*2.3+.63),u=st.x;
    float side=mod(i,2.)*2.-1.;
    float z=1.7+i*3.04-ride.x+.74*b;
    vec4 g=textureLod(paint,vec2(u*.42,a+.13),3.);
    float r=6.7+12.*a;
    float x=(u-.5)*r*3.35;
    float y=side*(1.9+2.*b+sq(u-.46)*r*4.35+v*r*2.4+g.b*r*.19);
    vec2 p=rot(.27-.66*ride.y+.92*(a-.5))*vec2(x,y);
    z+=4.61*sq(u-.31)+x*(a-.49)*.59;
    gl_Position=lens05(vec3(p,z),cam.xy,cam.z,cam.w);
    loc=vec3(u,v,z);info=vec3(i,a,b);
}
