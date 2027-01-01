#version 330
in vec2 st;
out vec2 screen;
void main(){
    vec2 p=st*2.-1.;
    screen=p*vec2(1.77777778,1.);
    gl_Position=vec4(p,0.,1.);
}
