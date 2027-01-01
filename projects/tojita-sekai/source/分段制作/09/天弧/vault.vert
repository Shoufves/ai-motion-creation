#version 330
in vec2 corner;
in vec3 world;
in float tooth;
out float zEye;
out vec2 uv;
out float facing;
uniform vec3 pos,viewX,viewY,viewZ;
void main(){
    uv=corner;
    vec3 v=world-pos;
    zEye=dot(v,viewZ);
    facing=tooth;
    gl_Position=vec4(1.02375*dot(v,viewX),1.82*dot(v,viewY),zEye-.016,zEye);
}
