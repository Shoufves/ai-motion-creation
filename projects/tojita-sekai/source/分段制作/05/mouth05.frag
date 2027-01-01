#version 330
//sky05
in vec2 screen;
uniform vec4 wave,cam;
uniform sampler2D negative;
out vec4 color;
void main(){
    vec2 p=screen-vec2(.0,.241);
    p=rot(.083)*p;
    float k=ss(6316.6,6322.,f);
    float d=dm(p.x*1.48,p.y);
    float r=.733+k*7.83;
    vec3 inside=texture(negative,screen*vec2(.28125,.5)+.5).rgb;
    vec3 c=deepPrint(p,.23,1.);
    vec4 g=texture(foil,vec2(atan(p.y,p.x)*4.82,length(p)*.24));
    c+=g.r*vec3(.09,.321,.77)+.44*ss(.8,.91,g.r);
    c=mix(c,leaf,ss(.24,.2,abs(d-r)));
    c=mix(c,ice,ss(r+.121,r-.11,d));
    c=mix(c,inside,ss(r-.41,r-.55,d)*ss(.0,.28,k));
    color=vec4(c,1.);
}
