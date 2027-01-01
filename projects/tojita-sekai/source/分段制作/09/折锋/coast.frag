in float eye,mark;
in vec3 worldpt;
uniform sampler2D Vane,Enamel,Yonder,Fjords,Watershed,Vitreum,Pliocene,Nocturne;
uniform vec2 load;
void main(){
    if(eye<.1)discard;
    float u=uv.x,v=uv.y;
    vec3 c=night;
    float d=1.;
    
    float tow=.023*(scatter(uv*44.)-.5)+.013*(scatter(uv*vec2(132.,255.))-.5);
    float reach=42.;
    if(mark<20.5){
        vec4 a=texture(Vane,uv);
        if(a.a<.32)discard;
        vec3 colour=a.rgb/max(.01,a.a);
        float pale=ss(.78,.92,lum(colour));
        vec3 shadow=texture(Nocturne,uv).rgb;
        c=mix(colour,vec3(1.,.482,.553),ss(.03,.22,.41-u+v*.13)*pale*.83);
        c=mix(c,shadow,.11*ss(.0,.4,u));
        c+=vec3(.06,.10,.13)*load.y*pale;
        reach=32.;
    }else if(mark<21.5){
        vec2 q=vec2(.09+.74*u,.616+.46*(.5-u)+.315*(v-.5));
        vec3 en=texture(Enamel,q).rgb;
        float l=lum(en);
        float w=sin(3.14159*u);
        d=min(.492*w-abs(v-.5),l-.045)+tow;
        c=mix(en,ice,.25*ss(.33,.78,u)*v);
        c=mix(c,china,penline(v-.167-.051*cos(29.*u),.012));
    }else if(mark<22.5){
        vec2 q=vec2(u,.11+.78*v+.096*sin(6.*u));
        vec3 water=texture(Vitreum,q).rgb;
        float a=lum(water);
        vec3 rock=texture(Watershed,q).rgb;
        float b=lum(rock);
        d=min(min(.898+.08*a-v,.406+.053*b-abs(u-.5)),v-.04-.127*a)+tow;
        c=palette(a,night,lapis,ice,china);
        c=mix(c,rock,ss(.072,.105,v-.106*a)*.83);
        c=mix(c,white,ss(.034,.012,d));
        c=mix(c,rose,penline(v-.135-.131*a,.005));
        c*=.84+.15*ss(.48,.19,v);
        reach=54.;
    }else if(mark<23.5){
        vec3 land=texture(Fjords,uv).rgb;
        float w=lum(land);
        float shore=max(w-.224,.398-.72*v+.015*sin(67.*u));
        d=min(min(.77-v,shore),min(.431-abs(u-.514)+.028*cos(20.*v),v-.108+.031*sin(18.*u)))+tow;
        float depth=ss(.071,.202,d);
        vec3 green=palette(w,night,blue,jade,china);
        c=mix(land,green,.58);
        vec3 gulf=texture(Watershed,vec2(.916-u*.842,.319+v*.59)).rgb;
        c=mix(gulf,c,.44+.54*depth);
        c=mix(c,china,ss(.044,.014,d));
        c=mix(c,ice,penline(w-.31,.013));
        reach=51.;
    }else if(mark<24.5){
        vec3 r=texture(Pliocene,uv).rgb;
        float k=lum(r);
        float island=length(vec2((u-.312)*1.779,v-.58))-.333;
        float seafloor=v-.55-.117*cos((u-.48)*6.6)-.085*sin(8.33*u);
        d=min(min(u-.023,.972-u),min(.893+.046*sin(26.*u)-v,max(max(-island,seafloor),min(k-.14,v-.275+.12*sin(u*6.)))))+tow;
        vec3 neg=palette(k,lapis,blue,vec3(.97,.42,.56),white);
        d=min(d,length((uv-vec2(.549,.243))*vec2(1.78,1.))-.205+.031*cos(12.*u));
        float stroke=v+u*.6-.024*sin(24.*u);
        float across=ss(-.016,.012,stroke-.84+.15*load.y);
        c=mix(r,neg,.7*across);
        c=mix(c,ice,penline(stroke-.79+.15*load.y,.006));
        reach=54.;
    }else{
        float x=.036+.9*u+.023*cos(26.*u);
        vec3 r=texture(Pliocene,vec2(x,.69+.271*v)).rgb;
        float l=lum(r);
        float whorl=fract(13.*u-.22*sqrt(v));
        d=min(min(v-.086*l,.77+.16*l-v),min(.947-u,u-.041))+tow;
        c=mix(night,mix(mix(blue,china,l),r,.63),ss(.012,.041,whorl));
        c=mix(c,vec3(.98,.94,.923),.24*mezz(uv*vec2(393.,34.),.36));
        c=mix(c,china,.66*ss(.92,.995,whorl));
        c=mix(c,ice,ss(.126,.042,v));
        c=mix(c,rose,penline(v-.182-.054*l,.023));
        reach=49.;
    }
    if(d<0.)discard;
    c=mix(c,white,ss(.009,.0,d)*.87);
    float air=ss(.53*reach,1.54*reach,eye);
    vec3 farplane=texelFetch(Yonder,ivec2(gl_FragCoord.xy),0).rgb;
    if(air>.998)discard;
    pixel=vec4(mix(c,farplane,air),1.);
}
