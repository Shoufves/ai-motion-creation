uniform float f,bank;
uniform int phase,slab;
uniform vec4 optic,place,aim,action,light;
uniform sampler2D foil,bay,litho,art,city,under,spray,pall,cliff;
const vec3 snow=vec3(.975,1.,1.),ice=vec3(.771,.983,1.),pearl=vec3(.584,.827,1.);
const vec3 deep=vec3(.018,.035,.219),ink=vec3(.025,.113,.554),blue=vec3(.031,.323,.956);
const vec3 pool=vec3(.013,.747,.893),foam=vec3(.197,.994,.821),pink=vec3(.998,.118,.458);
const float pi=3.14159265;
float rise(float a,float b,float t){float u=clamp((t-a)/(b-a),0.,1.);return u*u*(3.-2.*u);}
mat2 R(float a){float u=radians(a);return mat2(cos(u),sin(u),-sin(u),cos(u));}
vec4 proj(vec3 p){
    p-=place.xyz;
    p.xz=R(optic.y)*p.xz;
    p.yz=R(optic.z)*p.yz;
    p.xy=R(optic.w)*p.xy;
    vec2 q=p.xy*optic.x+aim.xy*p.z;
    return vec4(q.x*.5625,q.y,p.z*1.00023-.056,p.z);
}
vec3 view04(vec2 pt){
    vec3 w=vec3(R(-optic.w)*(pt-aim.xy),optic.x);
    w.yz=R(-optic.z)*w.yz;
    w.xz=R(-optic.y)*w.xz;
    return normalize(w);
}
