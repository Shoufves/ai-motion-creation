#version 330
//sky05
in vec3 local,world;
flat in vec3 seed;
uniform sampler2D bolt;
uniform vec4 ride,wave;
uniform int page,layer;
out vec4 color;
void main(){
    vec2 uv=local.xy;
    vec4 v=texture(paint,uv*.84+seed.z);
    vec2 q=vec2(uv.x,1.-uv.y);
    if(seed.z>.5)q.x=1.-q.x;
    q+=vec2(.018,.022)*(v.gr-.48);
    vec4 b=texture(bolt,q);
    if(min(min(q.x,q.y),min(1.-q.x,1.-q.y))<.005)discard;
    float live=ss(66.,7.,local.z)+.09*sin(.22*ride.x);
    float fork=ss(b.g-.24,b.g+.11,live+.28);
    if(b.a*(.31+.69*fork)<.344)discard;
    float shade=b.r*.64+.23*v.b+.21*b.b;
    vec3 c;
    if(page==6){
        c=lith(shade,ink,rose,leaf,ice);
        if(seed.y>.57)c=lith(shade,violet,rose,sun,ice);
        c=mix(blue,c,.38+.62*fork);
        c=mix(c,ice,ss(.86,.99,b.r));
    }else{
        c=mix(ink,mix(blue,azure,v.b),ss(.18,.77,shade));
        if(seed.y>.54)c=mix(rose,violet,shade);
        if(seed.x>.73)c=mix(blue,vec3(.0,.647,.646),shade);
    }
    c=mix(c,page==7?pale:blue,ss(17.,56.,local.z)*.82);
    color=vec4(c,1.);
}
