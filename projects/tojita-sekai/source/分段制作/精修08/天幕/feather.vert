#version 330
//ink
uniform vec4 reach;
in vec2 st;
out vec3 uvw;
flat out vec3 kind;
void main(){
    float i=floor(st.y*37.+.211);
    float v=2.*(st.y*37.-i);
    float x=2.*v-1.;
    float u=st.x;
    float n=floor(i/3.);
    float rib=mod(i,3.);
    float seed=n*1.53+reach.x;
    float z=16.+10.15*n+22.4*(u-.49)+1.612*sin(3.1*u+seed)+rib*.42;
    float phi=.27+2.54*n+1.83*sin(seed)+reach.x;
    float angle=phi+reach.y*(.67*u+.31*sin(4.11*u+seed))+rib*(.113+.076*sin(3.72*u+.51));
    float w=(rib<.5?.122:rib<1.5?.041:.018);
    float taper=pow(max(.001,sin(3.14159*u)),.8);
    angle+=w*taper*x;
    float radius=2.72+1.62*sin(.47*n+1.46*u+.82)+1.24*u;
    radius+=.33*rib+1.18*pow(abs(2.*u-1.),1.95);
    radius+=.18*cos(.71*u+seed)*x*taper;
    vec2 p=spin(angle+aim.z)*vec2(radius,0.);
    p.y*=.87+.13*reach.y;
    p+=vec2(.7*cos(z*.15),.27*sin(z*.09));
    float d=z-clock.x-reach.z;
    vec2 dst=aim.xy*d+1.48*p;
    gl_Position=vec4(dst/vec2(1.777778,1.),.998*d-.1,d);
    uvw=vec3(u,v,d);
    kind=vec3(n,rib,seed);
}
