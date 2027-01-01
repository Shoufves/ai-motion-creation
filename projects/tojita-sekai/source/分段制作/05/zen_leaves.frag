#version 330
//ink
uniform int row;
in vec3 uvw;
flat in vec4 dye;
out vec4 color;
void main(){
    float u=uvw.x,v=uvw.y;
    float a=dye.x, b=dye.y, c=dye.z, d=dye.w;
    vec2 uv=vec2(u,.82*v)+dye.rg;
    vec4 strip=texture(foil,uv*vec2(.97,1.33));
    float etch=texture(cuttings,vec2(.14,.23)+.57*vec2(u+.05*strip.g,v)).r;
    float satin=texture(marble,vec2(.53,.52)+spin(c*2.)*(uvw.xy-.5)*.584).r;
    float border=.004+.2*pow(1.-u,4.)+.042*strip.b;
    if(v<border||v>1.-border)discard;
    vec3 edge=d>.76?poppy:d>.43?mint:silk;
    vec3 body=d>.76?cherry:d>.43?jade:cobalt;
    float crease=abs(v-.34-.15*sin(4.*u+17.*a));
    float stripe=abs(v-.81-.075*sin(7.*u+3.*b));
    float coat=.38*etch+.16*satin+.13*strip.a;
    float highlight=sin(u*9.+b*13.+.077*clock.x+.621*clock.w+v*.72);
    float reflected=coat+.31*highlight+.21*v;
    vec3 col=mix(midnight,ink,.35+.54*coat);
    if(row==0)col=(b>.5?edge:ice);
    else {
        if(reflected>.293)col=mix(ink,cobalt,smoothstep(.275,.5,reflected));
        if(reflected>.575)col=mix(body,edge,smoothstep(.58,.74,reflected));
        if(reflected>.806)col=ice;
        if(crease<.113)col=mix(ink,cobalt,smoothstep(.025,.11,crease));
        if(crease<.048)col=mix(edge,ice,smoothstep(.51,.67,coat+.24*highlight));
        if(crease<.012||v>.89||v<.056)col=mix(edge,ice,.7);
        if(stripe<.032)col=midnight;
        if(stripe<.007)col=edge;
        if(etch>.71&&v>.35&&v<.63)col=mix(edge,ice,strip.r);
        if(d<.25&&v>.18&&v<.76&&fract(u*16.)>.11)discard;
        if(a>.78&&v<.25&&mod(u*33.,1.)>.67)col=ice;
        if(mode==3&&b>.65&&clock.w<2.)col=mix(silk,ice,coat);
    }
    col=mix(col,silk,.23*smoothstep(29.,63.,uvw.z));
    color=vec4(col+.062*(strip.r-.5),1.);
}
