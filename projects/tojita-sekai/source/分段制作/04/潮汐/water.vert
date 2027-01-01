#version 330
in vec2 st;
out vec2 screen;
void main(){
    vec2 q=st*2.-1.;
    screen=q*vec2(1.77777778,1.);
    gl_Position=vec4(q,0.,1.);
}
