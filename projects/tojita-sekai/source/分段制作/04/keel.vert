#version 330
layout(location=0) in vec2 st;
out vec2 plane;
void main(){plane=(st-.5)*vec2(3.555556,2.);gl_Position=vec4(st*2.-1.,.99999,1.);}
