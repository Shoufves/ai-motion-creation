#version 330
layout(location=0) in vec3 xyz;
layout(location=1) in vec3 surface;
layout(location=2) in vec2 st;
layout(location=3) in vec2 material;
uniform mat4 view;
uniform float distanceTravelled,f,zoom;
out vec2 uv;
out vec3 pt,normal,eye;
out float id,accent;
void main(){
    uv=st;
    pt=xyz;
    normal=surface;
    id=material.x;
    accent=material.y;
    eye=(view*vec4(pt,1.)).xyz;
    float d=-eye.z;
    gl_Position=vec4(eye.x*.5625*zoom,eye.y*zoom,d*1.002-.22,d);
}
