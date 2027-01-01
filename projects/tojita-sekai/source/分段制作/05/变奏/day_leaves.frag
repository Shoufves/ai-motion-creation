#version 330
//ink
uniform int row;
in vec3 uvw;
flat in vec4 dye;
out vec4 color;
void main(){
    float u=uvw.x,v=uvw.y;
    vec4 brush=texture(foil,vec2(u,.82*v)+dye.rg);
    float cut0=texture(cuttings,vec2(.14,.23)+.57*vec2(u+.05*brush.g,v)).r;
    float w=texture(marble,vec2(.53,.52)+spin(dye.z*2.)*(uvw.xy-.5)*.584).r;
    float cut1=.004+.2*pow(1.-u,4.)+.042*brush.b;
    if(v<cut1||v>1.-cut1)discard;
    vec3 edge=dye.w>.76?poppy:dye.w>.43?mint:silk;
    float crease=abs(v-.34-.15*sin(4.*u+17.*dye.x));
    float stroke=abs(v-.81-.075*sin(7.*u+3.*dye.y));
    float coat=.38*cut0+.16*w+.13*brush.a;
    float highlight=sin(u*9.+dye.y*13.+.11*clock.x+.621*clock.w+v*.72);
    float mirror=coat+.31*highlight+.21*v;
    vec3 col=mirror>.32?mix(silk,ice,coat+.38):mix(ink,cobalt,.55+coat);
    if(mode==3)col=mirror>.19?ice:silk;
    if(row==0)col=(dye.y>.5?edge:ice);
    else{
        if(crease<.098)col=mix(ink,cobalt,smoothstep(.025,.1,crease));
        if(crease<.039)col=edge;
        if(crease<.012||v>.91||v<.056)col=ice;
        if(stroke<.018)col=ink;
        if(cut0>.71&&v>.35&&v<.63)col=mix(edge,ice,brush.r);
        if(dye.w<.25&&v>.18&&v<.76&&fract(u*16.)>.11)discard;
    }
    color=vec4(mix(col,silk,.28*smoothstep(29.,63.,uvw.z))+.052*(brush.r-.5),1.);
}
