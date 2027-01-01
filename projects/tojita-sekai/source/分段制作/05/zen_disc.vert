#version 330
//ink
uniform vec4 globe,part;
in vec2 st;
out vec2 pos;
void main(){
    pos=(st-.5)*vec2(5.65,3.04);
    vec2 q=spin(aim.z)*((globe.xy+spin(globe.w)*pos)*globe.z)+aim.xy;
    gl_Position=vec4(q/vec2(1.777778,1.),0.,1.);
}
