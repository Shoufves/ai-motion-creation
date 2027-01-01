#version 330
//sky05
in vec2 st;
uniform float num;
uniform vec4 cam,ride;
out vec3 loc;
flat out vec3 info;
void main(){
    float i=floor(st.y*num+.09);
    float v=(st.y*num-i)*6.18;
    float a=hash(i+7.),b=hash(i*2.3+.63),u=st.x;
    float side=mod(i,2.)*2.-1.;
    float z=1.7+i*3.04-ride.x+.74*b;
    float r=7.+11.*a;
    float x=(u-.5)*r*3.35;
    float peak=abs(fract(3.2*u+.071*b)-.5);
    float link=.57-.18*sq(ride.y);
    float y=side*(1.8+1.7*b+sq(u-.47)*r*4.11+(v-link)*r*1.23+peak*.6);
    vec2 p=rot(.39-.67*ride.y+.97*(a-.5))*vec2(x,y);
    z+=4.61*sq(u-.31)+x*(a-.49)*.59;
    gl_Position=lens05(vec3(p,z),cam.xy,cam.z,cam.w);
    loc=vec3(u,v,z);
    info=vec3(i,a,b);
}
