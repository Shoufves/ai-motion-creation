#version 330
//common
uniform vec4 lean,arc,pitch,drive;
in vec4 web;
in vec3 P;
out vec4 color;
void main(){
    float u=web.x,v=web.y;
    float r=arc.x,k=arc.y;
    float t=f-4960.;
    vec2 UV=vec2(.48,.54)+P.xy*vec2(.171,-.224);
    UV=clamp(UV,vec2(.018),vec2(.98));
    vec4 foam=texture(foil,vec2(.76*u-.009*t+2.*r,.14*v+.38*r+.084*u));
    vec4 strokes=texture(foil,vec2(1.61*u-.018*t,.84*v+.34*u));
    float s=foam.r+.21*strokes.a;
    float cr=texture(litho,UV).r;
    float yr=texture(city,UV+.008*strokes.a).r;
    float heavy=ramp(.51,.77,yr+.14*strokes.r);
    float flute=web.z+.087*foam.a+.16*strokes.a+.16*(v-.5);
    vec3 c=mix(night,steel,ramp(.53,.75,flute));
    if(flute>.66)c=mix(steel,white,ramp(.53,.87,s));
    if(flute>.82)c=mix(white,ink,ramp(.22,.61,s));
    if(flute>.96)c=mix(ink,mint,heavy);
    if(flute>1.06)c=mix(white,pearl,cr);
    if(k<.5||k>9.)c=mix(mint,white,ramp(.26,.76,s));
    if(k>1.5&&k<2.5)c=mix(berry,rose,ramp(.16,.74,s));
    if(phase==1||phase==2){
        c=mix(night,sky,heavy);
        if(k<.5)c=mix(rose,white,ramp(.41,.77,cr));
        if(abs(k-1.)<.4)c=phase==2?ink:white;
        if(k>1.5&&k<2.5)c=phase==2?rose:mint;
        if(k>2.5&&k<4.5)c=mix(mint,white,ramp(.39,.82,yr));
        if(k>4.5&&k<5.5)c=night;
        if(k>5.5)c=mix(white,rose,ramp(.19,.58,cr));
        if(k>7.5)c=mod(k,3.)<.9?white:night;
        if(u>.64&&k<3.5)c=mix(c,mix(sky,white,ramp(.44,.75,cr)),.77*ramp(.61,.83,u));
    }
    if(slab==1){
        c=k<.5?mix(ink,night,ramp(.44,.58,yr)):k<1.5?mint:rose;
        if(v>.67+.12*s)c=white;
    }
    float edge=min(v,1.-v);
    if(v<.18+.09*foam.r&&k<7.)c=mix(night,ink,.21*foam.a+.31*strokes.g);
    if(v>.828&&k<6.)c=mix(white,mint,ramp(.49,.8,s));
    if(k<7.&&edge<.031)c=white;
    if(k<7.&&abs(v-.778)<.014)c=night;
    if(abs(v-.27)<.014&&s>.31)c=white;
    if((k>7.&&strokes.r<.14)||(v>.71&&s<.219))discard;
    color=vec4(c,1.);
}
