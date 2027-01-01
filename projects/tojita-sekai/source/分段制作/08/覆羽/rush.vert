#version 330
uniform vec3 eye;
uniform mat3 axes;
uniform float lens;
in vec3 position;
in vec2 sheet,tag;
out vec2 st;
out vec3 xyz,world;
flat out vec2 what;
void main(){
    st=sheet;what=tag;world=position;
    xyz=axes*(position-eye);
    gl_Position=vec4(xyz.xy*vec2(1.125,2.)*lens,xyz.z-.12,xyz.z);
}
