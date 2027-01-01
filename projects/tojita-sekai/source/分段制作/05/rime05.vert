#version 330
//sky05
uniform float num;
uniform int species;
uniform vec4 cam,ride;
in vec2 st;
out vec3 local;
flat out vec3 colorID;
out vec3 wp;
void main(){
    float id=floor(st.y*num+.0001);
    float a=hash(id*2.1+10.),b=hash(3.5*id+3.2),c=hash(id*.61+13.);
    float y=fract(st.y*num+.0001)*2.;
    float u=st.x;
    float z=1.2+(id+.84*a)*95./num-ride.x;
    float ang=1.272*id+b*.27;
    float theta=1.18+.94*b;
    float r=2.67+9.04*c;
    float len=1.24+1.52*c+11.43*pow(a,2.);
    float wide=(.012+.101*b*b)*len;
    float mid=.215+.24*c;
    float w=min(u/mid,(1.-u)/(1.-mid))*(.82+.11*sin(47.*u+id)+.12*sin(21.*u));
    float phi=y*TAU+.64*id;
    float x=sin(phi)*wide*w+len*.76*u*(1.-u)*(a-.5), dz=cos(phi)*wide*w;
    vec2 p=rot(ang)*(vec2(r,.0)+rot(theta-1.49)*vec2(u*len,x));
    wp=vec3(p,z+dz+len*u*(b-1.34));
    gl_Position=lens05(wp,cam.xy,cam.z,cam.w);
    colorID=vec3(a,b,c);
    local=vec3(u,y,w);
}
