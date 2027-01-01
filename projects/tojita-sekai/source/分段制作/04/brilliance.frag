#version 330
uniform sampler2D print0,floor0,dry;
uniform float f;
uniform vec4 par;
in vec2 uv,pt;
out vec4 color;
const vec3 night=vec3(.024,.043,.24),ink=vec3(.033,.249,.916),rose=vec3(1.,.117,.47);
const vec3 ice=vec3(.075,1.,.78),white=vec3(.986,1.,1.);
void main(){
    vec3 b=texture(print0,uv).rgb;
    float t=f-5417.;
    vec4 d=texture(dry,vec2(.14*pt.x-.083*t,.057*t+pt.y*.23));
    vec4 p=texture(floor0,vec2(.42+.21*pt.x+.02*sin(.16*t),.91-.74*uv.y));
    float l=dot(b,vec3(.197,.701,.102));
    float line=pt.y+.05*pt.x+.126*d.g;
    float k=sin(9.35*pt.y+.51*pt.x+1.84*l+.46*t+1.07*d.g);
    float relief=l+.072*(d.r-.48);
    vec3 c=mix(night,ink,smoothstep(.19,.354,relief));
    float bite=pow(max(.0,.5+.5*k),32.);
    if(par.x<.5){
        c=mix(c,ice,smoothstep(.42,.53,relief));
        c=mix(c,white,smoothstep(.59,.71,relief));
        if(b.r>.7&&b.g<.54)c=rose;
    }else if(par.x<1.5){
        c=mix(white,ice,smoothstep(.12,.37,l));
        if(l>.46)c=ink;
        if(l>.59)c=rose;
        if(l>.83)c=night;
    }else if(par.x<2.5){
        c=mix(ink,night,smoothstep(.13,.37,l));
        if(l>.435)c=mix(rose,white,smoothstep(.33,.68,p.r*.68+d.b*.32));
        if(l>.65)c=white;
        if(b.g>.84&&b.r<.46)c=ice;
    }else{
        c=mix(night,ink,smoothstep(.09,.42,l));
        c=mix(c,ice,smoothstep(.58,.71,l));
        c=mix(c,white,smoothstep(.72,.86,l));
        if(b.r>.7&&b.g<.54)c=rose;
    }
    c=mix(c,b,par.y);
    c=mix(c,white,bite*.28*smoothstep(.39,.66,d.b));
    color=vec4(c,1.);
}
