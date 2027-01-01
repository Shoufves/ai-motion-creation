#version 330
//common
layout(location=0)in vec2 st;
out vec2 flatpos;
out vec3 W;
out vec3 normal;
out vec4 detail;
void main(){
    flatpos=(2.*st-1.)*vec2(1.77777777,1.);
    gl_Position=vec4(st*2.-1.,.99999,1.);
    W=vec3(0);normal=vec3(0);detail=vec4(0);
}
