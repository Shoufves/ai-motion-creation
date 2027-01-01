#version 330
//sky05
in vec3 loc;
flat in vec3 info;
uniform sampler2D frost,ridge;
uniform int page;
out vec4 color;
void main(){
    vec2 p=loc.xy;
    vec4 a=texture(paint,p+info.yz);
    vec4 v=texture(foil,p*vec2(3.12,.92)+info.z);
    float gy=p.y+.092*a.r+.13*v.g;
    float x=p.x+.021*v.b;
    float y=1.-gy;
    vec2 q=vec2(x,y);
    vec4 cloud0=texture(cloud,q);
    float edge=ss(.0,.12,min(x,1.-x));
    vec4 b=texture(filament,p*vec2(3.41,.31)+info.y);
    float active0=edge*max(cloud0.a,ss(.14,.32,gy-.16*b.b));
    if(active0<.41)discard;
    float value=.29*v.g+.28*a.b+.17*cloud0.g+.31*b.r;
    vec3 c=glacier(value-.14);
    if(info.y<.41)c=orchid(value-.07);
    if(info.z<.33)c=beryl(value-.02);
    c=mix(c,ice,ss(.47,.16,gy+.18*v.b-.14*b.a));
    if(page==1)c=mix(c,ice,.64*ss(.26,.81,value));
    if(page==2)c=mix(c,ink,ss(.48,.72,gy));
    c=mix(c,ice,ss(.74,.38,active0));
    c=mix(c,blue,ss(12.,41.,loc.z)*.68);
    color=vec4(c,1.);
}
