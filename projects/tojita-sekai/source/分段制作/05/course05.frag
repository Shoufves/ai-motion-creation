#version 330
//sky05
in vec3 tone;
uniform int layer;
out vec4 color;
void main(){
    vec3 c=tone.y>.85?leaf:tone.z<.145?rose:ice;
    if(layer==0)c=mix(c,azure,.35*tone.x);
    color=vec4(c,1.);
}
