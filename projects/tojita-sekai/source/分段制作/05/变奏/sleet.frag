#version 330
//sky05
//paper
uniform int layer,page;
uniform vec4 wave,ride;
in vec3 local;
flat in vec3 pigment;
out vec4 color;
void main(){
    if(layer!=0&&abs(local.x)+abs(local.y)>.645)discard;
    vec3 c=pigment.x<.13?signal:pigment.x>.83?copper:pigment.y>.47?milk:blue;
    if(layer==0)c=mix(Prussian,dusk,pigment.x);
    if(layer==3)c=pigment.z<.32?blue:ice;
    if(page==11){
        if(layer==0||local.z<4.+6.*wave.y)discard;
        c=mix(c,milk,.41+.59*ss(.04,.82,ride.y));
    }
    color=vec4(c,1.);
}
