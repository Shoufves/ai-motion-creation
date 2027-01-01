#version 330
//sky05
in vec3 us;
flat in float tint;
out vec4 color;
void main(){
    vec3 c=mix(tint>.71?leaf:ice,tint<.185?rose:pale,us.x);
    color=vec4(c,1.);
}
