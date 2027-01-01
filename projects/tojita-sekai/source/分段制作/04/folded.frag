#version 330
uniform float f;
uniform vec4 strike;
uniform sampler2D spire,print0,mist,foil;
in vec2 plane;
out vec4 color;
const vec3 paper=vec3(.973,1.,1.),night=vec3(.015,.031,.17),blue=vec3(.024,.251,.976);
const vec3 aqua=vec3(.125,1.,.807),pink=vec3(.99,.156,.507);
void main(){
    float t=strike.x, pre=strike.y, beat=strike.z, tip=strike.w;
    float x=plane.x;
    float y=plane.y+.09+x*(.061+.107*t);
    float dist=x-tip;
    float side=sign(y);
    float lean=.04+.049*pre+.082*beat;
    float z=abs(y)-lean*(.14+.31*(x+1.8));
    float march=.18*t+.043*pre+.077*beat;
    vec4 grain=texture(foil,vec2(.29*x-march,.76*z+.21*side));
    vec4 press=texture(foil,vec2(.83*x-1.4*march,.58*z-.18*grain.r));
    vec2 uv=vec2(.57+.159*x-.62*march,.955-.73*z+.009*grain.g);
    vec4 city=texture(spire,uv);
    vec4 blocks=texture(print0,vec2(uv.x+.06,.51-.41*z));
    vec4 sky=texture(mist,vec2(.46+.247*x-.087*t,.71-.41*z+.063*grain.r));
    vec3 dye=side>0.?aqua:pink;
    vec3 reverse=side<0.?aqua:pink;
    float fleck=.53*grain.b+.49*press.a;
    vec3 c=mix(night,blue,smoothstep(.13,.74,sky.r));
    if(f>=4741.)c=mix(dye,paper,smoothstep(.28,.81,sky.r));
    if(f>=4762.)c=mix(night,blue,smoothstep(.21,.96,sky.r));
    float texture0=.67*city.r+.19*grain.a+.14*press.b;
    if(city.a>.45 && z>0. && uv.y>0.){
        c=mix(night,blue,smoothstep(.26,.51,texture0));
        if(texture0>.54)c=dye;
        if(texture0>.68)c=paper;
        if(f>=4741.&&f<4762.&&texture0<.57)c=night;
    }
    if(z<.087+.042*grain.r){
        c=mix(night,dye,smoothstep(.33,.82,blocks.r+.13*grain.b));
        if(z<.047)c=night;
        if(abs(z-.059)<.009)c=paper;
    }
    if(z<.0){
        c=mix(blue,night,smoothstep(.36,.65,fleck));
        if(z>-.067)c=mix(paper,reverse,smoothstep(.36,.88,grain.r));
        if(z>-.019)c=night;
    }
    // Each impact reveals another strip of the reflection, leaving the printed tip sharp.
    if(f>=4754.){
        float k=max(.0,.72-x+.34*abs(y)+.16*(press.r-.5))*1.36;
        float ink=(.063+.085*k+.051*(x+1.78))*smoothstep(k-.26,k+.5,beat);
        float r=abs(y)-ink*(.93+.069*grain.a+.14*fleck);
        if(r<.026)c=night;
        if(r<.012)c=reverse;
        if(r<.0)c=mix(blue,night,smoothstep(.46,.53,blocks.r));
        if(r<-.038 && fleck>.54)c=dye;
        if(abs(r+.071)<.012&&fleck>.42)c=paper;
    }
    float width=.029+.18*dist+.029*grain.b;
    float gap=abs(y)-width;
    if(dist>0.&&gap<.027)c=night;
    if(dist>0.&&gap<.0)c=paper;
    if(dist>.14&&gap<-.052)c=mix(blue,dye,smoothstep(.27,.6,press.a));
    if(abs(y)<.009+.019*fleck)c=paper;
    color=vec4(c,1.);
}
