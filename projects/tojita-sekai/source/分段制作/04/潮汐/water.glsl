uniform float f;
uniform vec4 aperture, crown, optic, beat;
uniform sampler2D sky, cliff, paper, cotton, etched, az, brush, roller, tower, guide, petals, rays;
const float PI=3.141592654, W=1.777777778;
const vec3 ink=vec3(.012,.028,.167), indigo=vec3(.015,.116,.628);
const vec3 lapis=vec3(.03,.32,.94), cyan=vec3(.125,.82,.99), mist=vec3(.69,.933,1.);
const vec3 snow=vec3(1.,.998,.97), mint=vec3(.075,.989,.795), cherry=vec3(1.,.062,.37);
float sat(float x){return clamp(x,0.,1.);}
float sp(float a,float b,float x){float y=sat((x-a)/(b-a));return y*y*(3.-2.*y);}
float bell(float x){return exp(-x*x);}
float thread(float x, float t){return sp(t+.0016,t-.0006,abs(x));}
float rnd(float x){
    uint k=uint(483441.+x*31.);
    k=((k>>16u)^k)*0x7feb352du;
    k=((k>>15u)^k)*0x846ca68bu;
    return float((k>>16u)^k)/4294967295.;
}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec3 tint(float x,vec3 a,vec3 b,vec3 c,vec3 d){
    return mix(mix(a,b,sp(.08,.41,x)),mix(c,d,sp(.60,.89,x)),sp(.34,.63,x));
}
vec3 blues(float x){return tint(x,ink,indigo,cyan,snow);}
vec3 coast(float x){return tint(x,ink,indigo,lapis,mist);}
float dots(vec2 p, float n, float size) {
    vec2 v=fract(rot(.51)*p*n)-.5;
    return sp(size+.07,size-.06,length(v));
}
vec3 star(vec2 uv,vec3 col,float gain,float rad){
    vec2 a=abs(rot(-.095)*uv)/rad;
    float d=pow(a.x*1.75,.53)+pow(a.y,.53);
    col+=vec3(.12,.44,.57)*exp(-length(a)*1.65)*gain;
    col+=vec3(.61,.73,.75)*exp(-abs(a.y+.06*a.x)*17.-a.x*.88)*gain;
    return mix(col,snow,gain*sp(1.03,.965,d));
}
// A single cut edge drives both the sky reveal and the holes in the ink plate.
float opening(vec2 p){
    float u=sp(5443.,5468.,f);
    float a=atan(p.y,p.x);
    float reach=2.83*u+.023*sp(5442.,5446.,f);
    float fold=.14*sin(4.*a+1.86*u)+.054*cos(8.*a-2.4*u);
    return reach*(1.+fold)-length(p);
}
