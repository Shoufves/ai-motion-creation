uniform float f;
uniform sampler2D paint,foil,filament,cloud,base;
const float PI=3.14159265, TAU=6.2831853;
const vec3 ice=vec3(.971,1.,.992), pale=vec3(.731,.952,1.), rose=vec3(1.,.113,.458);
const vec3 ink=vec3(.011,.041,.161), blue=vec3(.021,.115,.667), azure=vec3(.052,.435,1.);
const vec3 leaf=vec3(.187,1.,.763), violet=vec3(.368,.178,.954), sun=vec3(1.,.928,.616);
float sat(float x){return clamp(x,0.,1.);}
float ss(float a,float b,float x){float t=sat((x-a)/(b-a));return t*t*(3.-2.*t);}
float sq(float a){return a*a;}
float hash(float a){
    uint k=uint(234563.+171.*a);
    k=(k^(k>>16u))*0x7feb352du;
    k=(k^(k>>15u))*0x846ca68bu;
    k=k^(k>>16u);
    return float(k&0xffffffu)/16777216.;
}
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec4 lens05(vec3 pt,vec2 aim,float lean,float focal){
    vec2 h=rot(lean)*pt.xy*focal+aim*pt.z;
    return vec4(h.x*.5625,h.y,pt.z*1.00018-.105,pt.z);
}
vec3 lith(float x,vec3 a,vec3 b,vec3 c,vec3 d){
    return mix(mix(a,b,ss(.02,.405,x)),mix(c,d,ss(.58,.961,x)),ss(.29,.68,x));
}
vec3 glacier(float x){return lith(x,ink,blue,vec3(.124,.747,1.),ice);}
vec3 orchid(float x){return lith(x,vec3(.051,.024,.27),vec3(.661,.048,.615),vec3(1.,.468,.668),vec3(1.,.988,.888));}
vec3 beryl(float x){return lith(x,vec3(.014,.091,.241),vec3(.034,.419,.54),leaf,ice);}
float dm(float x,float y){return pow(pow(abs(x),.56)+pow(abs(y),.56),1.7857143);}
float sparkle(vec2 p,vec2 span,float lean){
    p=(rot(-lean)*p)/span;
    float r=dm(p.x,p.y);
    return ss(1.11,.87,r);
}
vec3 core(vec2 p,vec3 c,float size,float lean,float heat){
    vec2 q=rot(-lean)*p/max(.001,size);
    float r=length(q);
    float a=sparkle(q,vec2(.44,1.),.0);
    float b=sparkle(q,vec2(.28,.39),.77);
    float h=exp(-r*7.);
    c+=mix(vec3(.17,.53,1.),vec3(.91,.252,.678),heat)*h*1.49;
    c+=vec3(.9,.97,.95)*.78*exp(-abs(q.x)*212.-1.23*abs(q.y));
    c=mix(c,mix(leaf,rose,heat),.84*b);
    return mix(c,ice,a);
}
vec3 deepPrint(vec2 uv,float advance,float side){
    vec2 tc=uv*vec2(.25,.31)+vec2(.43,.22)+vec2(.009*side,.002)*advance;
    vec4 a=texture(filament,tc),b=texture(paint,tc*2.43);
    float flare=.51*a.r+.18*a.g+.26*b.b+.26*a.a;
    vec3 c=lith(flare-.24,ink*.61,vec3(.018,.054,.261),blue,vec3(.117,.375,1.));
    return c;
}
