#version 330
//common
layout(location=0)in vec2 st;
out vec2 pos,uv;
void main(){
    uv=st;pos=(st-.5)*vec2(3.55555556,2.);
    gl_Position=vec4(st*2.-1.,.99999,1.);
}
