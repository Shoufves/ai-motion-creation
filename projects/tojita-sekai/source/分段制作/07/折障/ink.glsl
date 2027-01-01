#version 330
in vec2 st;
uniform float f;
out vec4 color;
const float W=1.77777778;
const float pi=3.1415926536;
const vec2 A=vec2(W,1.);
const vec3 ink=vec3(.021,.045,.154),royal=vec3(.032,.211,.658),blue=vec3(.035,.385,.903);
const vec3 rose=vec3(.991,.114,.338),mint=vec3(.066,.922,.834),ivory=vec3(.991,.999,.963);
const vec3 aqua=vec3(.661,.966,1.),pink=vec3(1.,.765,.817);
vec2 pos(){return (st*2.-1.)*A;}
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float noise1(vec2 u){
    vec3 p=fract(vec3(u.xyx)*vec3(.1031,.103,.0973));
    p+=dot(p,p.yzx+33.33);
    return fract((p.x+p.y)*p.z);
}
float paint(float v,float a,float b){return smoothstep(a,b,v);}
float line(float d,float w){return 1.-smoothstep(w,w+.002,abs(d));}
vec3 four(float x,vec3 a,vec3 b,vec3 c,vec3 d){
    return mix(mix(a,b,smoothstep(0.,.37,x)),mix(c,d,smoothstep(.67,1.,x)),smoothstep(.32,.71,x));
}
vec3 skyTone(float x){return four(x,ink,royal,aqua,ivory);}
vec3 coralTone(float x){return four(x,ink,vec3(.54,.026,.291),rose,ivory);}
vec3 mintTone(float x){return four(x,ink,vec3(.034,.454,.56),mint,ivory);}
