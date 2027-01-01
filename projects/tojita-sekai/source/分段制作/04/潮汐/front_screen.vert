#version 330
layout(location=0) in vec2 st;
out vec2 pos;
void main(){
    pos=(st-.5)*vec2(3.55555556,2.);
    gl_Position=vec4(st*2.-1.,.99,1.);
}
