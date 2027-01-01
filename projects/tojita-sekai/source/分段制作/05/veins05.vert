#version 330
//sky05
in vec2 st;
uniform vec4 cam,ride,wave;
uniform float num;
uniform int page,layer;
out vec3 local;
out vec3 world;
flat out vec3 seed;
void main(){
    float i=floor(st.y*num+.001);
    float u=st.x,v=fract(st.y*num+.001)*2.;
    float a=hash(i*1.7+13.),b=hash(i*3.1+44.),c=hash(i*.73+39.);
    seed=vec3(a,b,c);
    float z=3.2+(i+.34*b)*111./num;
    float side=mod(i,2.)*2.-1.;
    float size=layer==0?6.78+a*8.13:1.84+c*4.36;
    float bend=sin(5.3*u+a)*.43;
    vec2 p=vec2((u-.46)*2.*size,(v-.5)*1.5*size);
    p.y+=size*.17*bend*(u-.5);
    float offset=size*.94+1.92;
    float ang=(.33+.56*sin(z*.071))+(side>0.?1.1:-1.47);
    if(page==7){
        ang=.31*cos(z*.145)+.18+a*.64+(side>0.?0.:PI);
        size*=1.41;
        offset=size*.67+1.4;
    }
    p=rot(ang)*(p+vec2((b-.51)*9.74,offset));
    z+=size*(.88*v+.28*sq(u-.67)+.26*bend);
    world=vec3(p,z);
    local=vec3(u,v,z-ride.x);
    vec2 track=vec2(.96*sin(.071*ride.x),.56*cos(.086*ride.x));
    gl_Position=lens05(vec3(p-track,z-ride.x),cam.xy,cam.z,cam.w);
}
