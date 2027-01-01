#version 330
layout(location=0) in vec2 st;
out vec2 uv;
void main(){gl_Position=vec4(st*2.-1.,0.,1.);uv=st;}
