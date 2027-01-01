#version 330
uniform vec3 loc,bx,by,bz;
in vec3 corner;
in vec2 st;
in float key;
out vec2 uv;
out vec3 worldpt;
out float eye;
out float mark;
void main(){
    uv=st;worldpt=corner;mark=key;
    vec3 pt=corner-loc;
    eye=dot(bz,pt);
    gl_Position=vec4(1.02375*dot(pt,bx),1.82*dot(pt,by),eye-.11,eye);
}
