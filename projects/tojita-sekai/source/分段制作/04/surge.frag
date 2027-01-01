#version 330
//common
uniform vec4 sweep,stretch,kick;
in vec4 wave;
in vec3 mark;
out vec4 color;
void main(){
    float side=kick.x;
    float u=wave.x,v=wave.y;
    float t=(f-5140.)*.041;
    vec4 chips=texture(foil,vec2(.51*u-.081*t+.034*side,v*.31+.44*wave.w));
    vec4 flecks=texture(foil,vec2(.86*u-.24*t,.086*mark.y+.067*wave.w+.071*side));
    float sky0=texture(litho,vec2(.14+.2*mark.x,.84-.26*abs(mark.y))).r;
    float wall=texture(city,vec2(.16+.26*mark.x,.07+.22*abs(mark.y))).r;
    float brush=.49*chips.r+.38*flecks.b+.36*flecks.a;
    vec3 water=mix(ink,sky,ramp(.32,.56,brush));
    vec3 stain=side<.0?rose:mint;
    if(phase==1)stain=side<.0?mint:rose;
    vec3 c=water;
    if(slab==0){
        float edge=v+.034*chips.b;
        float tone=.47*brush+.4*sky0+.19*wall+.046*cos(u*3.71+mark.y);
        if(edge>.12)c=night;
        if(edge>.16)c=mix(ink,stain,ramp(.34,.66,tone));
        if(edge>.376)c=mix(stain,white,ramp(.45,.58,tone));
        if(edge>.664)c=mix(ink,sky,ramp(.41,.64,sky0));
        if(edge>.79)c=night;
        if(edge>.846)c=mix(white,mint,ramp(.35,.72,tone));
        if(edge>.791&&edge<.814)c=white;
        if(edge<.096)c=white;
        if(abs(edge-.29)<.021)c=night;
        if(edge>.37&&edge<.383)c=white;
        if(edge>.61&&edge<.626)c=ink;
        if(phase==2){
            c=mix(white,night,ramp(.49,.63,brush));
            if(edge<.21)c=rose;
            if(edge<.067)c=white;
        }
        if(v>.78&&brush<.21)discard;
    }else{
        float a=wave.z;
        if(a<.23)c=stain;
        else if(a<.36)c=night;
        else if(a<.69)c=mix(ink,sky,sky0);
        else c=white;
        if(v<.13&&slab==1)c=white;
        if(slab==2&&a>.59)c=white;
        if(slab==2&&(a<.53||wave.w>.71))discard;
        if(slab==1&&brush<.29)discard;
    }
    color=vec4(c,1.);
}
