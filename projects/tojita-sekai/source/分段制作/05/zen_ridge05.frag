#version 330
//sky05
in vec3 loc;
flat in vec3 info;
uniform sampler2D frost;
uniform vec4 ride;
uniform int page;
out vec4 color;
float saw(float a){return 2.*abs(fract(a)-.5);}
void main(){
    vec2 p=loc.xy;
    float key=info.x,b=info.z,a=info.y;
    float link=.57-.18*sq(ride.y);
    float x=p.x+.17*(p.y-link)*(.5-b);
    vec4 wood=texture(paint,p*vec2(1.8,1.37)+info.yz);
    vec4 h=texture(foil,(p+vec2(.19,b))*vec2(2.3,.84));
    vec4 dot0=texture(filament,p*vec2(2.3,.71)+.46*info.yz);
    float s=x*8.7+b;
    float flank=(.029+.051*b)*saw(s)+.012*saw(s*2.6+a);
    float bank=p.y-link-.102+flank+.022*(wood.g-.38);
    float cx=mod(key,4.)<2.?-1.:1.;
    float bx=.49+cx*(.052+.03*a+.066*step(.5,b));
    float growth=.126+.11*a+.048*b;
    vec2 uv=vec2((p.x-bx)*3.74+(p.y-link)*.37*cx+.49,(p.y-link)/growth+.917);
    vec4 v=texture(frost,uv);
    v.a*=step(max(abs(uv.x-.5),abs(uv.y-.5)),.498);
    bool vine=v.a>.4&&bank<.06;
    if(bank<.0&&!vine)discard;
    vec3 accent=mod(key,3.)>.5?leaf:rose;
    vec3 shadow=mix(blue,ink,.54);
    float lit=.37*wood.a+.41*h.g+.26*dot0.b+.16*h.b;
    if(page==1)lit+=.061;
    vec3 c;
    if(vine){
        float y=.13*lit+.62*v.r+.22*v.g;
        c=lith(y-.12,ink,blue,accent,ice);
        if(v.b>.62)c=mix(rose,ice,ss(.24,.87,y));
        if(v.g>.84)c=mix(c,ice,.62);
        if(bank>.025)c=mix(c,shadow,ss(.025,.07,bank));
    }else{
        float r=saw(48.*x+.16*saw(s*19.));
        float snow=.38*dot0.g+.051*wood.b+.63*h.a;
        float v0=lit-.101-.41*bank+.26*flank;
        if(a<.39)c=mix(glacier(v0-.14),orchid(v0+.156),ss(.81,.08,bank*1.76+h.g*.34));
        else c=glacier(v0);
        if(b<.24)c=beryl(v0+.12);
        if(r>.79+.14*snow)c=mix(c,ice,.19*snow);
        if(saw(s*2.6+a)>.58)c=mix(c,ink,.12);
        if(saw(s)<.36)c=mix(c,blue,.18);
        if(saw(s)<.19)c=mix(c,accent,.12);
        float trace=bank+.08*saw(s);
        if(trace<.084+.062*snow)c=mix(c,ice,ss(.42,.84,lit+.23*snow));
        if(bank<.037)c=mix(c,accent,.43);
        if(bank<.022)c=mix(pale,ice,.96*lit);
        if(bank<.012)c=ice;
        if(abs(bank-.086)<.004&&dot0.g>.32)c=ice;
        if(page==2)c=mix(c,ink,.67*ss(.11,.31,bank));
    }
    c=mix(c,blue,.65*ss(14.,44.,loc.z));
    color=vec4(c,1.);
}
