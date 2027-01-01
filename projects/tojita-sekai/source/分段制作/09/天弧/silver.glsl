uniform sampler2D Vitreum,Watershed,Pliocene,Typhoon,Nocturne,Lead;
uniform vec4 hit;
const vec3 alba=vec3(.993,.983,.953), ultramarine=vec3(.014,.121,.589);
float core(float z,float w){float s=max(.00066,fwidth(z)*.61);return ss(w+s,w-s,abs(z));}
vec3 glass(vec2 p){
    return texture(Vitreum,ping(.5+p/sz)).rgb;
}
float goldleaf(vec2 p){return mezz(rot(.24)*p*vec2(122.,107.),.27);}
vec3 nitrate(vec3 c,vec2 p){
    float h=lum(c);
    vec3 color=palette(h,night,ultramarine,vec3(.25,.876,.901),alba);
    color=mix(color,vec3(.91,.885,1.),goldleaf(p)*ss(.02,.43,h)*ss(.57,.29,h)*.62);
    return color;
}
vec3 tint(vec3 c){return mix(c,vec3(1.,.329,.51),ss(.13,.37,c.r-c.b)*.42);}
vec3 lowsea(vec2 p){
    return texture(Nocturne,ping(.5+p/sz)).rgb;
}
vec3 polar(vec2 p){
    return texture(Watershed,ping(.5+p/sz)).rgb;
}
vec3 keel(vec2 p){
    return texture(Pliocene,ping(.5+p/sz)).rgb;
}
float distanceToLid(float x){
    float a=(1080.*x-18.)/752.;
    return (106.-203.*a*a-62.*a+25.*a*a*a)/1080.;
}
