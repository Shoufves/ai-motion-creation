#version 330
in vec2 st;
out vec2 plane;
void main(){
    plane=(st-.5)*vec2(3.555556,2.);
    gl_Position=vec4(2.*st-1.,.99999,1.);
}
