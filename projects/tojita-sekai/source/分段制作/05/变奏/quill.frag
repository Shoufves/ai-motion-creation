#version 330
//sky05
uniform sampler2D frost;
in vec2 screen;
out vec4 color;
void main(){
    float u=ss(5672.,5683.,f);
    vec2 q=rot(.36+.26*(1.-u))*(screen-vec2(-.08+2.99*(1.-u),-.088));
    q=q/(2.33+2.587785*u)+vec2(0.,-.259198);
    vec2 p=.482+q*vec2(.5,-.5);
    vec4 v=texture(frost,p);
    if(v.a<.38||abs(q.x)>.94||abs(q.y)>.94)discard;
    vec3 c=glacier(.76*v.r+.14*v.g+.14);
    if(v.b>.6)c=orchid(.65*v.r+.28);
    if(v.g>.84)c=mix(c,ice,.65);
    color=vec4(c,1.);
}
