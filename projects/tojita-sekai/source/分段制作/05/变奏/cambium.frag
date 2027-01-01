#version 330
//sky05
//paper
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
    float slope=ss(.01,.12,min(min(q.x,1.-q.x),min(q.y,1.-q.y)));
    if(b.a*slope<.314)discard;
    float live=ss(66.,7.,local.z)+.09*sin(.22*ride.x);
    float shade=b.r*.64+.23*v.b+.21*b.b;
    float bright=ss(b.g-.24,b.g+.11,live+.28);
    vec3 accent=seed.x<.29?signal:copper;
    vec3 c=lith(shade,ink,blue,azure,pale);
    if(seed.y>.46)c=mix(Prussian,blue,.56*b.r);
    if(seed.y<.22)c=mix(dusk,accent,ss(.41,.8,b.r));
    if(shade>.86)c=page==6?milk:Prussian;
    if(bright<.23)c=fog;
    color=vec4(mix(c,fog,ss(16.,62.,local.z)*.78),1.);
}
