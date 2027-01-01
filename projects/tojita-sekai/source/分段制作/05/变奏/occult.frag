#version 330
//sky05
//paper
uniform vec4 hit;
uniform sampler2D city;
in vec2 screen;
out vec4 color;
void main(){
    float t=hit.y,idx=hit.x;
    vec2 p=rot(-hit.z)*(screen-vec2(-.02,.19));
    bool late=idx>=3.;
    float density=late?.77:.52;
    // A chord of a nearby sphere. Its tangent overtakes the viewer.
    float depth=1.-.92*t;
    float speed=pow(t,2.);
    float sweep=2.53-2.28*pow(sin(3.14159*t),.92)+density*.36;
    if(late)sweep+=.35;
    float r=(.42+1.03*t)/depth;
    vec2 uv=vec2(p.x-sweep-r,p.y+(.6-t)*4.);
    float k=length(uv)-r;
    vec2 q=vec2(atan(uv.y,-uv.x)*1.61+t*.62,k*1.33);
    vec4 b=texture(foil,q+.053*idx), a=texture(paint,q*.38);
    vec4 v=texture(city,.47+.25*sin(q*.77));
    float h=.34*a.g+.33*b.r+.34*v.r;
    float tide=k+.084*(a.g-.51)-.017*cos(23.*q.x);
    if(tide>.057)discard;
    float ex=sin(58.*tide+8.*h);
    vec3 col=h>.53?chalk(.32+h*.57):glacier(.64*h);
    if(h>.42&&ex>.8)col=milk;
    if(tide>-.071)col=mod(idx,2.)>.1?signal:copper;
    if(tide>.013)col=milk;
    if(tide<-.15&&tide>-.2)col=blue;
    if(late&&k<-.09)col=h>.45?china:Prussian;
    color=vec4(col,1.);
}
