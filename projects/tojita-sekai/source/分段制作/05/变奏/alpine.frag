#version 330
//sky05
//paper
in vec3 leaves;
flat in vec3 key;
uniform sampler2D frost,spruce;
uniform vec4 ride;
uniform int layer;
out vec4 color;
void main(){
    vec2 p=leaves.xy;
    vec4 v=key.z>0.?texture(frost,p):texture(spruce,p);
    float step0=floor(ride.w+.14);
    if(v.a<.42||p.y>.994)discard;
    vec4 a=texture(foil,p*1.54+vec2(.1,key.y));
    float q=.31*v.r+.31*v.g+.32*v.b+.21*a.a;
    vec3 tone=key.y>.59?signal:copper;
    vec3 c=lith(q-.13,ink,blue,dusk,milk);
    if(v.g>.78)c=mix(c,ice,.64);
    if(v.b>.75)c=mix(c,tone,.58);
    if(step0==1.||step0==3.)c=v.g>.62?china:v.r>.32?mix(dusk,tone,.38):Prussian;
    if(step0==2.)c=q>.61?ice:Prussian;
    if(layer==0)c=key.z>0.?mix(milk,copper,.45):mix(signal,dusk,.18);
    c=mix(c,milk,.83*ss(9.,43.,leaves.z));
    color=vec4(c,1.);
}
