#version 330
//sky05
//paper
uniform sampler2D city;
uniform int layer,page;
in vec3 inkpos;
flat in vec3 type0;
out vec4 color;
void main(){
    vec2 p=inkpos.xy;
    vec4 a=texture(foil,p*vec2(2.88,.66)+type0.yz),b=texture(filament,p*vec2(2.7,.46)+.19*a.bg);
    vec4 k=texture(city,p*.86+.08);
    float h=.34*a.r+.43*b.r+.38*k.g;
    float angle=p.y+.09*(a.g-.51);
    if(layer==0&&angle>.27+.51*h)discard;
    vec3 edge=type0.x>.58?copper:signal;
    vec3 c=chalk(h+.07);
    if(h<.44)c=blue;
    if(angle<.29||angle>.52)c=h<.62?Prussian:milk;
    if(angle<.061)c=edge;
    if(angle<.023)c=ice;
    if(layer==1)c=type0.z<.32?edge:type0.z<.57?blue:milk;
    if(layer==2){
        if(type0.z==0.||angle<.018||angle>.49+.61*h)discard;
        c=h<.49?Prussian:h>.67?milk:azure;
        if(k.r>.64&&angle<.62)c=blue;
        if(angle>.57)c=h>.61?ice:Prussian;
        if(angle<.21)c=blue;
        if(angle<.113)c=milk;
        if(angle<.056)c=edge;
        if(type0.y>.2)c=type0.y>.65?edge:angle<.32?ice:Prussian;
    }
    color=vec4(mix(c,fog,.77*ss(13.,44.,inkpos.z)),1.);
}
