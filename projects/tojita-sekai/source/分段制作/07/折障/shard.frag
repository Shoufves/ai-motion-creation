#version 330
in vec2 addr,grain;
in float flank,fold,k,mould;
out vec4 frag;
uniform sampler2D print0,etched;
uniform vec4 cue;
uniform float splay;
const vec3 ink=vec3(.021,.043,.16),aqua=vec3(.164,.887,.831),ivory=vec3(.99,.993,.905);
const vec3 vermilion=vec3(1.,.14,.32),royal=vec3(.067,.237,.749);
void main(){
    float w=grain.x-.5;
    float r=grain.y;
    float u=abs(w);
    float rib=u*r*.22;
    float wear=texture(etched,addr*1.6-.24).r;
    float x=sin(2.41*fold+5.71*cue.y);
    vec3 c=texture(print0,addr).rgb;
    float folded=1.-splay;
    vec3 fa=flank<.5?mix(ink,royal,.31+.1*x):mix(aqua,ivory,.37+.26*x);
    c=mix(c,fa,.081+.23*folded+.086*wear+.057*x+.083*k);
    c*=1.-.062*max(.0,1.-u*2.);
    if(u>.488)c=mix(c,ink,.74);
    if(u<.021)c=mix(c,ivory,.56);
    if(r<.515||r>1.437){
        float q=r<.5?r-.44:1.51-r;
        c=ink;
        float inlay=abs(fract(4.*grain.x)-.5)*.061;
        if(q<.058&&q>.015)c=mix(royal,aqua,.36+.41*wear+.22*x);
        if(abs(q-.033)<.011)c=ink;
        if(abs(q-.033)+inlay<.014)c=ivory;
        if(q>.047&&q<.054)c=vermilion;
        if(abs(q-.062)<.004)c=ivory;
        if(u>.458)c=ink;
        if(u<.051)c=ivory;
        if(u<.029)c=vermilion;
    }
    if(r<.439){
        float width=.007+r*.022;
        if(rib>width)discard;
        c=ink;
        if(rib<.74*width)c=flank<.5?ivory:aqua;
        if(rib<.34*width)c=mix(royal,ink,wear);
        if(abs(r-.391)<.024)c=vermilion;
        if(abs(r-.403)<.009)c=ivory;
    }
    if(abs(fold)>5.9 && sign(w)==sign(fold) && u>.397){
        c=(u<.422||u>.477)?ink:(u>.444?ivory:vermilion);
    }
    float ray=abs(mould-cue.w);
    c=mix(c,ivory,.38*(1.-smoothstep(.02,.13,ray))*(.43+.57*flank));
    frag=vec4(c,1.);
}
