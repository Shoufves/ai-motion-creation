#version 330
in vec2 local;
in vec2 plane;
flat in vec4 order;
flat in float age;
out vec4 pixel;
uniform sampler2D sky,city,cloud,spires;
const vec3 violet=vec3(.02,.048,.256),blue=vec3(.031,.175,.688),mint=vec3(.038,.898,.849);
const vec3 pink=vec3(.978,.13,.379),milk=vec3(.993,.977,.943);
float edge(float a,float b){return 1.-smoothstep(b,b+max(.003,fwidth(a)),abs(a));}
void main(){
    float u=local.x,v=local.y,t=order.x,k=order.y,j=order.z;
    float cur=sin(1.278*j+3.3*k);
    vec3 accent=(mod(k,3.)<.1?pink:mint);
    vec2 xy=.5+plane*.49;
    vec3 bank=texture(city,xy).rgb;
    float slope=texture(sky,xy.yx).g;
    float moisture=texture(cloud,vec2(u,.48+.253*v)).r;
    float cut=smoothstep(.45,.52,bank.g*.77+.27*moisture);
    vec3 dark=mix(violet,blue,.49+.46*slope);
    vec3 leg=mix(dark,accent,smoothstep(.26,.87,moisture));
    float inverse=step(.32,cur);
    vec3 face=mix(mix(leg,milk,.15),milk,mix(cut,1.-cut,inverse));
    face=mix(milk,face,smoothstep(-.99,-.68,v));
    if(mod(j,4.)==1.)face=mix(dark,milk,cut*.64);
    float mainVein=v-.15*sin(4.38*u);
    float longLine=edge(mainVein,.08)+edge(v+.57,.046);
    vec3 line=mix(milk,dark,1.-cut);
    if(cur<-.75)line=accent;
    face=mix(face,line,min(1.,longLine));
    float vein=fract(15.*u-.48*abs(v))-.5;
    face=mix(face,dark,.76*edge(vein,.031)*smoothstep(.31,.56,abs(v))*(1.-smoothstep(.58,.84,u)));
    if(v>.79)face=mix(dark,accent,smoothstep(.71,.98,v));
    if(order.w>.1)face=cur<-.17?accent:dark;
    if(mod(j,4.)==2.)face=mix(milk,face,.35*edge(v+.04,.18));
    if(age<.034)discard;
    pixel=vec4(face,age);
}
