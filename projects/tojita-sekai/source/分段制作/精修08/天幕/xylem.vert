#version 330
//ink
in vec2 st;
uniform vec4 fold;
out vec3 uvw;
flat out vec2 group0;
void main(){
    float i=floor(8.*st.y+.211);
    float v=2.*(st.y*8.-i);
    float side=floor(i*.25);
    float rib=mod(i,4.);
    float z=149.*st.x;
    float t=mode==4?z:z-56.;
    float bend=.225*sin(.143*t+.83)*(.72+.28*cos(t*.297));
    float over=.19*sin(t*.431+side*.54);
    float glide=smoothstep(8.,14.,t)*(1.-smoothstep(20.,27.,t));
    float a=mode==4?2.81+bend+.217*sin(t*.085-.42)+.17*sin(.31*t-.41)
                    :.39-bend+.23*cos(.217*t+.42)-.59*glide-.27*fold.w;
    if(side>.5) a=mode==4?-1.71-.48*cos(.089*t-.13)+bend:
                         -2.51+.34*cos(.093*t-.49)+.24*fold.w;
    float r=2.11+.64*cos(.273*t+.17+side)+.38*sin(.46*t);
    if(side<.5 && mode==6)r*=1.-.27*glide;
    float s=side<.5?1.:-1.;
    float shift=.098+.042*sin(.71+t*.52);
    a+=s*(rib*shift+.13*over)+aim.z*.49;
    r+=.21*rib+.31*side;
    float width=rib<.5?.059+.027*cos(.42*t+side):rib<1.5?.011:rib<2.5?.019:.008;
    width*=.81+.25*cos(.616*t+side-.54);
    a+=width*(v*2.-1.);
    vec2 p=spin(a)*vec2(r,0.);
    p+=vec2(.227*cos(.21*z),.281*sin(.121*z-.67));
    float d=z-clock.x+.32*rib;
    vec2 dst=aim.xy*d+1.46*p;
    gl_Position=vec4(dst/vec2(1.777778,1.),.998*d-.1,d);
    uvw=vec3(z,v,d);
    group0=vec2(side,rib);
}
