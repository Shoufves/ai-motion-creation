#version 330
uniform sampler2D edge09,name09,gate09;
uniform float f,W;
out vec4 col;
const vec3 milk=vec3(1.), ice=vec3(.72,.85,1.),ink=vec3(.047,.087,.243), blue=vec3(.057,.184,.51);
const float pi=3.14159265;
float unit(float t){return clamp(t,0.,1.);}
float ease(float a,float b,float t){float u=unit((t-a)/(b-a));return u*u*(3.-2.*u);}
float box(float t,float x,float w){return ease(w+.0012,w-.0012,abs(t-x));}
mat2 turn(float a){return mat2(cos(a),-sin(a),sin(a),cos(a));}
float thin(float z,float w){return unit(.5+(.5*w-abs(z))/max(1.7/W,.75*fwidth(z)));}
float seed(float u){return fract(sin(mod(u,165.)*.73484)*4433.71);}
float star(vec2 z,float r,float aspect){
    vec2 d=abs(z*vec2(1.,aspect))/r;
    float dist=pow(sqrt(d.x)+sqrt(d.y),2.);
    return ease(1.+.0016/r,.95,dist);
}
float hit(float t){
    return ease(-.06,.2,t)*ease(1.,.2,t);
}
float ratchet(float t){return floor(t)+.62*ease(0.,.46,fract(t))+.38*fract(t);}
vec2 uv(vec2 p){return p*vec2(.5,8./9.)+.5;}
vec3 relay(vec2 p,float n){
    vec3 outp=vec3(0);
    for(int i=0;i<12;i++){
        float t=n+(float(i)-5.5)*.044;
        float stamp=t*.017+.0013*t*t+.015*pow(max(0.,t-7.),2.55);
        float g=t*.031+.003*t*t+.033*pow(max(0.,t-9.),2.7);
        float o=.009*t+.001*t*t+.012*pow(max(0.,t-10.),2.);
        vec3 paper=texture(edge09,uv(p*exp(-o))).rgb;
        vec3 name=texture(name09,uv(p*exp(-stamp))).rgb*ease(16.,13.,t);
        vec3 gate=texture(gate09,uv(p*exp(-g))).rgb*ease(21.,18.,t);
        outp+=max(paper,max(name,gate))/12.;
    }
    return outp;
}
