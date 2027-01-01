#version 330
uniform vec4 base,run,form,rot;
uniform sampler2D foil,print;
uniform vec3 ink0,ink1,ink2,ink3;
uniform int face;
uniform float f;
in vec2 local;
in vec3 position;
in float across;
out vec4 color;
float S(float a,float b,float x){float n=clamp((x-a)/(b-a),0.,1.);return n*n*(3.-2.*n);}
const vec3 paper=vec3(.963,1.,1.);
const vec3 indigo=vec3(.012,.048,.233);
void main(){
    float u=local.x,v=local.y*2.-1.;
    float shift=base.w;
    vec4 grain=texture(foil,vec2(1.2*u-shift+rot.w,.37*v+.08*sin(12.*u)));
    vec4 foam=texture(foil,vec2(2.91*u-.7*shift,.82*v+.27*grain.b));
    float a=abs(v)+.083*grain.g+.065*foam.r;
    if(a>.996)discard;
    float wire=smoothstep(.764,.957,a);
    float copper=grain.g*.5+foam.r*.44+.14*foam.a;
    vec2 cap=position.xy/(1.-.25*position.z);
    vec2 co=vec2(.504,.498)+cap*vec2(.179,-.272);
    co.x+=.087*sin(rot.w)-.061*sin(2.8*shift);
    co.y+=.126*v+.076*cos(u*6.+rot.w);
    vec4 street=texture(print,co);
    float l=street.r;
    float t=.84*l+.16*copper;
    vec3 c=mix(mix(ink0,ink1,S(.14,.53,t)),mix(ink2,ink3,S(.81,1.,t)),S(.49,.81,t));
    if(face==1){
        c=mix(ink0,ink1,S(.21,.75,copper));
        c=mix(c,ink3,S(.74,.83,copper));
        if(abs(v-.23+.025*foam.g)<.053)c=ink3;
    }
    if(face==2){
        c=mix(ink0,ink1,S(.37,.64,copper));
        if(v<.058*grain.r)c=ink3;
        if(v<-.16+.028*grain.a)c=ink2;
        if(v<-.56)c=ink0;
    }
    if(face==3)c=mix(ink0,ink3,S(.52,.775,street.a*.67+.49*t));
    if(across<-.04)c=mix(ink2,ink1,S(.09,.74,copper));
    if(abs(across)<.19)c=ink0;
    if(abs(a-.776)<.034)c=ink2;
    if(a>.866)c=ink0;
    if(a>.923)c=ink3;
    if(v>.42&&foam.g*.38+grain.b*.67>.845)c=ink3;
    if(u>.71&&abs(v)>.82-.6*(u-.7)&&copper<.29)discard;
    color=vec4(c,1.);
}
