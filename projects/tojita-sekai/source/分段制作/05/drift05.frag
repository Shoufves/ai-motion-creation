#version 330
//sky05
uniform int layer,page;
uniform vec4 wave,ride;
in vec3 local;
flat in vec3 pigment;
out vec4 color;
void main(){
    if(layer!=0&&abs(local.x)+abs(local.y)>.673)discard;
    vec3 c=pigment.x<.28?rose:pigment.x>.64?leaf:ice;
    if(layer==3)c=pigment.z<.29?sun:ice;
    if(layer==0)c=mix(blue,c,.66);
    if(page==11){
        if(layer==0)discard;
        if(local.z<4.+6.*wave.y)discard;
        c=mix(c,ice,ss(.23,.97,ride.y)*.97);
    }
    color=vec4(c,1.);
}
