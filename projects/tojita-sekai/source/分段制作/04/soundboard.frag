#version 330
//common
in vec4 mark;
in vec3 position;
out vec4 color;
void main(){
    float u=mark.x, v=mark.y;
    if(position.y<0.||mark.z<.005)discard;
    vec2 paper=vec2(u*1.27-.023*action.x+.24*float(slab)-.18*v*v,v*.84+.22*u);
    vec4 brush=texture(foil,paper);
    vec4 tooth=texture(foil,paper.yx*vec2(2.54,3.8)+brush.ba*.032);
    float line=v+.064*brush.r+.048*tooth.b;
    float scratch=.34*brush.b+.31*tooth.a+.26*brush.a+.19*tooth.g;
    float shape=texture(litho,vec2(u,.23+.61*(1.-v))).r;
    float coast=texture(city,vec2(.27+.54*u,.94-.81*v)).r;
    float relief=.46*shape+.38*coast+.58*scratch;
    if(line>.8+.19*scratch+.075*shape||v<.14*scratch)discard;
    vec3 dye=action.y<0.?mint:rose;
    vec3 c=mix(night,ink,ramp(.41,.71,relief));
    if(line>.31)c=mix(ink,sky,ramp(.38,.73,relief));
    if(line>.47)c=mix(ink,dye,ramp(.35,.75,relief));
    if(line>.59)c=mix(dye,white,ramp(.54,.89,relief));
    if(line>.72)c=mix(night,white,ramp(.52,.81,relief));
    if(abs(line-.24)<.022||line>.86)c=white;
    if(abs(line-.661)<.018&&relief>.56)c=white;
    if(abs(line-.69)<.017&&scratch>.42)c=ink;
    if(line>.79&&scratch<.37)discard;
    if(phase==2&&line<.42)c=mix(ink,night,ramp(.48,.78,scratch));
    if(line<.16&&scratch<.58)discard;
    if(slab>=5){
        float breakUp=ramp(4625.,4629.,f);
        if(scratch<.32+.14*v+.53*breakUp)discard;
        if(line<.46)c=mix(ink,white,ramp(.36,.58,scratch));
        if(line>.59)c=mix(dye,white,ramp(.31,.49,scratch));
        c=mix(c,ink,.86*breakUp);
    }
    color=vec4(c,1.);
}
