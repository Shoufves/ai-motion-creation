#version 330
//common
uniform sampler2D relief, skyline;
uniform vec4 impulse;
uniform int stratum;
in vec4 map;
in vec3 place;
out vec4 color;
const vec3 indigo=vec3(.018,.066,.299), cobalt=vec3(.04,.256,.87);
const vec3 ice=vec3(.57,.86,.98), paper=vec3(.977,1.,1.);
const vec3 rose=vec3(.997,.153,.457), mint=vec3(.079,.961,.823);
void main(){
    float p=map.x, u=map.y, v=map.z, j=map.w;
    vec3 accent=j>0.?mint:rose;
    float fog=S(24.,76.,1./gl_FragCoord.w);
    vec4 grain=texture(foil,vec2(p*.084+.2*j,u*4.+.12*j));
    vec4 gr=texture(foil,vec2(.026*p+.53*j,u+.094*grain.a));
    float dry=.36*gr.g+.32*grain.r+.32*grain.b;
    if(impulse.w<.5){
        float d=abs(place.z);
        float pulse=impulse.x+.97*impulse.y;
        float line=place.x-.732*place.z+3.12*pulse+1.04+.036*grain.g;
        float slot=place.x-.78*place.z+3.62-2.61*impulse.y-1.32*S(4362.,4367.,f);
        slot+=-.032*d*d+.09*gr.b+.56*(sqrt(square(place.z+1.5)+.25)-place.z-1.5);
        if(line<.04 || slot>1.02)discard;
        float t=S(-.003,.741,line)*S(1.02,-.98,slot);
        float drag=.03*gr.a+.03*grain.a;
        vec2 uv=vec2(.31+.081*p+.044*place.z,.96-.11*d+.14*j);
        uv.x+=.43+.11*impulse.y+drag;
        float chip=texture(relief,uv).g;
        vec4 town=texture(skyline,vec2(.42+.082*place.z+.016*p,.966+.152*slot-.014*grain.b));
        float g=chip*.51+town.g*.37+gr.g*.13+grain.r*.22;
        float edge=t*.63+.43*dry+.21*gr.r+.12*chip-1.6*S(4.5,8.9,d);
        if(place.x*place.x+d*d<.24 || edge<.625 || abs(slot)<.39)discard;
        vec3 c=mix(indigo,cobalt,S(.18,.54,g));
        if(g>.5)c=mix(c,ice,S(.5,.78,g));
        if(town.a>.62 && gr.r+.51*grain.b>.61)c=mix(indigo,paper,S(.21,.67,town.g+.25*grain.r));
        if(abs(slot+.71-.16*grain.r)<.118 && grain.a>.28)c=mix(accent,paper,.28*grain.g);
        color=vec4(mix(c,mix(cobalt,ice,dry),.37-.159*impulse.y),1.);
        return;
    }
    vec3 air=edition==2?vec3(.31,.62,.92):vec3(.76,.846,.979);
    vec3 col;
    if(stratum==0){
        float basin=.48+.47*sin(.073*p+.18*j);
        float rock=texture(relief,vec2(basin,.924-.81*u+.049*gr.a)).r;
        float h=.43*rock+.51*dry+.19*gr.a;
        float eddy=.5+.5*sin(p*.34+5.*u-.53*j);
        float belt=u+.093*sin(p*.188+1.33*j)+.11*(grain.g-.5)+.042*(gr.b-.51)+.091*eddy;
        float spray=.67*dry+.39*gr.b;
        col=mix(indigo,cobalt,S(.16,.55,h));
        col=mix(col,ice,S(.53,.8,h));
        col=mix(col,paper,S(.76,.91,h));
        if(abs(belt-.54)<.105*eddy+.04*gr.b)col=mix(indigo,accent,S(.29,.62,h));
        if(abs(belt-.45)<.014 && grain.a>.32)col=paper;
        if(belt>.72)col=mix(indigo,ice,S(.35,.82,rock+.23*dry));
        if(u+.17*spray>.943)col=mix(accent,paper,S(.28,.73,spray));
        if(u+.15*spray>1.045)discard;
        if(edition==2)col=mix(col,mix(indigo,mint,S(.27,.59,h)),.54);
    }else{
        vec4 town=texture(skyline,vec2(.5+.479*sin(.062*p+.02*j-.35),1.-v));
        if(town.a<.58)discard;
        col=mix(indigo,cobalt,S(.11,.37,town.r));
        col=mix(col,paper,S(.31,.69,town.r));
        if(v<.25)col=mix(col,accent,.24);
    }
    color=vec4(mix(col,air,.13+.83*fog),1.);
}
