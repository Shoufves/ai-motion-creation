#version 330
//ink
in vec2 plane;
out vec4 color;
void main(){
    float last=smoothstep(6205.,6211.,f);
    float t=f<6211.?f-6176.:f-6247.;
    float phase=mode==4?mod(t,13.2):t<8.?t:t<17.?t-8.:t<26.?t-17.:t-26.;
    float pump=exp(-phase*.32);
    float drift=.41*sin(clock.x*.18+.65)+.23*sin(.44*t);
    float fade=mode==4?1.-.23*last:1.-.71*smoothstep(6271.,6282.,f);
    float scale=(.305+.113*pump+.081*drift+.034*cos(t*.26))*fade;
    float twist=.31*aim.z-.028+.093*sin(.253*t+.31);
    vec2 p=spin(twist)*(plane-aim.xy);
    vec2 q=p/vec2(scale*(1.-.13*drift),scale*(1.12+.32*drift));
    float u=dash(q);
    float cut=abs(p.y+.006*sin(p.x*2.21));
    float tip=smoothstep(.02,.4,length(p));
    float width=.0021+.004*exp(-abs(p.x)*2.4);
    if(u>1.05 && cut>width)discard;
    vec3 c=cobalt;
    if(u<.984 || cut<width*.73)c=mix(mint,silk,.44+.19*drift+.18*tip);
    if(u<.882 || cut<width*.37)c=ice;
    color=vec4(c,1.);
}
