in vec2 pos;
out vec4 color;
uniform sampler2D foil, bay;
uniform float f;
const vec3 indigo=vec3(.015,.052,.202), blue=vec3(.032,.215,.82);
const vec3 aqua=vec3(.041,.949,.814), chalk=vec3(.957,1.,.995);
const vec3 rose=vec3(1.,.134,.46), ice=vec3(.622,.917,.998);
const float tau=6.28318531;
float sat(float x){return clamp(x,0.,1.);}
float edge(float x){
    float aa=max(.00082,.56*fwidth(x));
    return smoothstep(-aa,aa,x);
}
float band(float x,float w){return edge(w-abs(x));}
vec2 mirror(vec2 p){return abs(fract(.5*p+.5)*2.-1.);}
vec2 swivel(vec2 x,float a){float c=cos(a),s=sin(a);return mat2(c,-s,s,c)*x;}
float fleck(vec2 uv){return texture(foil,uv).r-.47;}
float printDots(vec2 p,float val){
    vec2 screen=swivel(p,.46)*63.;
    float r=length(fract(screen)-.5);
    return smoothstep(.0,.14,.073+.637*val -r);
}
vec3 tone(float x, vec3 a, vec3 b, vec3 c){
    return mix(mix(a,b,smoothstep(.06,.62,x)),c,smoothstep(.51,.928,x));
}
vec3 engraved(float k,vec3 a,vec3 b,vec3 c){
    float v=sat(k+.20*(printDots(pos,k)-k));
    return tone(v,a,b,c);
}
void page(vec3 col){
    color=vec4(col+.031*fleck(pos*vec2(.62,.69)),1.);
}
