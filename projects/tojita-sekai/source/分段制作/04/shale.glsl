uniform float f;
uniform int phase,slab;
uniform vec4 optic,place,aim,action;
uniform sampler2D foil,bay,litho,art,city;
const vec3 white=vec3(.973,1.,1.);
const vec3 pearl=vec3(.717,.935,1.);
const vec3 steel=vec3(.207,.412,.765);
const vec3 night=vec3(.022,.046,.21);
const vec3 deep=vec3(.023,.061,.239);
const vec3 sky=vec3(.015,.321,.962);
const vec3 ink=vec3(.018,.095,.516);
const vec3 cold=vec3(.049,.786,.81);
const vec3 mint=vec3(.173,1.,.815);
const vec3 rose=vec3(.998,.165,.512);
const vec3 berry=vec3(.602,.037,.331);
float sq(float x){return x*x;}
float ramp(float a,float b,float t){float u=clamp((t-a)/(b-a),0.,1.);return u*u*(3.-2.*u);}
mat2 rot(float a){float u=radians(a);return mat2(cos(u),sin(u),-sin(u),cos(u));}
vec3 camera(vec3 p){
    p-=place.xyz;
    p.xz=rot(optic.y)*p.xz;
    p.yz=rot(optic.z)*p.yz;
    p.xy=rot(optic.w)*p.xy;
    return p;
}
vec4 project(vec3 p){
    vec3 q=camera(p);
    float near=.026;
    vec2 u=q.xy*optic.x+aim.xy*q.z;
    return vec4(u.x*.5625,u.y,q.z*(1.+near/270.)-near*2.,q.z);
}
vec3 view(vec2 screen){
    vec3 v=vec3((screen-aim.xy)/optic.x,1.);
    v.xy=rot(-optic.w)*v.xy;
    v.yz=rot(-optic.z)*v.yz;
    v.xz=rot(-optic.y)*v.xz;
    return normalize(v);
}
