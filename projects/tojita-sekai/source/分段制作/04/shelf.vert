#version 330
layout(location=0) in vec2 st;
out vec2 local;
void main(){local=(st*2.-1.)*vec2(1.7777778,1.);gl_Position=vec4(st*2.-1.,.9999,1.);}
