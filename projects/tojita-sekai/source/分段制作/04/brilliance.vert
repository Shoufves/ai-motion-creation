#version 330
layout(location=0)in vec2 st;
out vec2 uv,pt;
void main(){uv=st;pt=(st-.5)*vec2(3.5555556,2.);gl_Position=vec4(st*2.-1.,.99999,1.);}
