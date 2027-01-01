#version 330
//sky05
uniform int layer,page;
uniform float num;
uniform vec4 cam,ride,wave;
in vec2 st;
out vec3 tone;
void main(){
    float i=floor(st.y*num+.0001);
    float v=fract(st.y*num+.0001)*2.-.5;
    float k=st.x;
    float a=hash(i*3.24+135.),b=hash(i*.744+68.),c=hash(i*1.23+51.);
    float ang=i*2.39996+(a-.5)*.456;
    float far=layer==0?166.:63.;
    float z=mod(far*c-ride.x,far)-6.;
    float r=(layer==0?.51+34.8*b:2.17+16.3*b);
    float len=layer==0?.36+1.68*sq(a):.91+9.4*pow(a,4.);
    float wide=(layer==0?.074:.046)*(.34+.86*b+2.61*pow(a,18.))*ss(far-6.,far*.52,z);
    wide*=ss(.0,.04,k)*ss(1.23,.41,k);
    float phi=ang+(.32+sin(.114*ride.x)*.02)*b;
    float speed=1.-.78*ss(0.,.36,ride.z)+.34*wave.w;
    vec2 p=rot(phi)*vec2(r,v*wide);
    p.y+=sin(r*.076)*.43;
    gl_Position=lens05(vec3(p,z+k*len*speed),cam.xy,cam.z,cam.w);
    tone=vec3(k,a,b);
}
