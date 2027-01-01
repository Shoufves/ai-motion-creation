#version 330
//sky05
uniform vec4 ride,cam,wave;
uniform int layer;
uniform float num;
in vec2 st;
out vec3 world;
out vec3 local;
flat out vec3 seed;
void main(){
    float n=floor(st.y*num+.001);
    float u=st.x,v=fract(st.y*num+.001)*2.;
    float a=hash(n*2.71+float(layer)*3.81+12.),b=hash(n*2.33+.7),c=hash(n*1.41+521.);
    seed=vec3(a,b,c);
    float z=3.2+(n+.74*a)*155./num;
    float s=mod(n,2.)*2.-1.;
    float phi=.54*sin(z*.073)+.36*cos(.052*z)+.18;
    float band=layer==0?1.:layer==1?.43:.15;
    float length0=layer==0?23.+21.*c:layer==1?12.+23.*c:2.3+6.1*c;
    float width=layer==0?5.+5.26*a:layer==1?.23+2.17*pow(b,3.):.018+.112*pow(b,3.);
    float along=.5-.5*cos(PI*u);
    float w=max(.0,sin(along*PI));
    float spread=pow(w,.61);
    float x=(along-.56)*length0;
    float bend=sin(4.25*along+.81*c);
    float r=layer==0?6.1+4.2*c:layer==1?3.57+5.*a:2.46+12.6*a;
    vec4 g=textureLod(paint,vec2(u*.46+a,.16*v+b),2.);
    float y=r+sq(x)*.041+(v-.18)*spread*width+2.1*bend-.7*(g.b-.5);
    if(layer!=0)y+=2.1*sq(b)-1.41;
    if(layer==2)y=max(y,3.91+.381*y);
    z+=.21*x*s+.81*width*v*spread+width*.41*sin(PI*along)+3.*bend;
    float theta=phi+.32*(b-.49)+s*.21;
    vec2 p=rot(theta)*vec2(x,y*s);
    p+=vec2(1.39*cos(z*.14),1.08*sin(z*.117));
    world=vec3(p,z);
    local=vec3(u,v,z-ride.x);
    vec2 offset=vec2(1.4*sin(ride.x*.069),.77*cos(.091*ride.x));
    gl_Position=lens05(vec3(p-offset,z-ride.x),cam.xy,cam.z,cam.w);
}
