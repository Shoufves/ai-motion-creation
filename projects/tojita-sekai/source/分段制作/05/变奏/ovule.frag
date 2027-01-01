#version 330
//sky05
//paper
uniform vec4 cam,ride,wave,fold;
uniform sampler2D city;
in vec2 screen;
out vec4 color;
void main(){
    float settle=ss(5782.,5790.,f);
    float t=ss(5824.,5829.,f);
    vec2 p=screen-cam.xy-vec2(.09,.12);
    float leafTurn=ss(5825.,5833.,f);
    p+=vec2(.64,.91)*t+vec2(3.87,1.21)*leafTurn;
    p=rot(-.69-.11*fold.x)*p;
    float r=.34+.245*fold.x;
    p/=r*(1.+1.92*t);
    p.x+=.73*leafTurn;
    float d=length(p);
    vec4 b=texture(foil,p*.35);
    vec4 a=texture(paint,p*.48);
    vec4 m=texture(city,p*vec2(.26,-.26)+.5);
    float w=.53*m.r+.22*a.b+.25*b.r;
    float chord=p.y+.64*p.x+.06*sq(p.x)-.14;
    float zone=abs(chord);
    float outer=abs(d-1.18);
    bool rim=outer<.014&&ride.z>1.&&p.x<-.38;
    if(d>settle+.051*(b.b-.55)&&!rim)discard;
    vec3 c=Prussian;
    if(w>.53)c=blue;
    if(w>.65)c=azure;
    if(w>.71)c=fog;
    if(d>.91+.042*a.g)c=milk;
    if(d>.96)c=Prussian;
    if(rim)c=copper;
    float arc=length(p-vec2(.32+.12*fold.x,.37));
    if(chord<.0&&arc<1.38&&w<.64)c=mix(blue,ink,.69);
    if(zone<.046&&p.x<.86&&ride.z<.28)c=ice;
    if(arc<.949&&ride.z>.39)c=mix(china,mix(azure,blue,.56),.23*pin(p,.21)*ss(.2,.82,d));
    if(arc<.62&&ride.z>1.42)c=mix(azure,blue,ss(.37,.91,w));
    if(chord<-.05&&chord>-.093&&arc>.64&&ride.z>2.24)c=signal;
    if(ride.z>3.4&&d<1.&&chord<-.18&&arc>.86)c=mix(Prussian,blue,ss(.46,.58,w));
    if(ride.z>4.2&&d<1.)c=core(p-vec2(.32,.18),c,.41-.21*leafTurn,.98,.23);
    color=vec4(c,1.);
}
