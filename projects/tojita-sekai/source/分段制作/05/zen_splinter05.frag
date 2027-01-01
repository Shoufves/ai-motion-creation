#version 330
//sky05
in vec2 screen;
uniform sampler2D frost;
out vec4 color;
void main(){
    // Extend the last etched branch in its local coordinates across the cut.
    float j=(f-5683.)/9.;
    float px=-.08+.74*j+5.8*j*j*j;
    float py=-.088-.14*j-4.07*j*j*j;
    vec2 p=rot(.36-.16*j)*(screen-vec2(px,py));
    vec2 q=p/(4.917785+1.5*j+1.58*j*j)+vec2(0.,-.259198-.192*j);
    vec2 uv=.482+q*vec2(.5,-.5);
    uv.y-=.012;
    vec4 v=texture(frost,uv);
    float b=texture(frost,uv+vec2(.011,.005)).a;
    vec4 grain=texture(paint,.48*q);
    vec4 polish=texture(filament,(p+vec2(.144,.36))*.31);
    if(v.a<.28&&b<.53)discard;
    if(abs(q.x)>.948 || abs(q.y)>.96)discard;
    float l=v.r*.68+.09*v.g+.17*grain.b+.12*polish.a;
    vec3 c=glacier(l*.97);
    if(v.b>.6)c=orchid(l+.09);
    if(v.g>.84)c=mix(c,ice,.65);
    if(v.a<.28)c=rose;
    color=vec4(c+.032*(grain.r-.5),1.);
}
