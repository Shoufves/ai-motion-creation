#version 330
layout(location=0)in vec2 st;
out vec2 uv;
void main(){uv=st;gl_Position=vec4(2.*st-1.,0.,1.);}
