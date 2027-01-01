#version 330
layout(location=0) in vec2 st;
uniform vec4 base,run,form,rot;
uniform float f;
out vec2 local;
out vec3 position;
out float across;
const float PI=3.14159265;
void main(){
    float x=st.x;
    float a=st.y*2.-1.;
    float b=rot.x+x*rot.y+.27*sin(7.*x+rot.w)+.28*a;
    float height=form.x*pow(max(.0001,sin(x*PI)),.74)*(.22+1.65*x);
    vec3 p=base.xyz+x*run.xyz;
    p.y+=sin(x*PI)*(form.y+x*form.z);
    p.z+=form.w*sin(PI*x);
    float bend=a*height;
    float dx=run.x,dy=run.y+PI*cos(PI*x)*(form.y+x*form.z)+sin(PI*x)*form.z;
    vec2 normal=normalize(vec2(-dy,dx));
    p.xy+=normal*(bend*cos(b));
    p.z+=bend*sin(b);
    p.xy+=.042*a*height*vec2(.48*sin(x*27.+rot.w),.26*cos(x*64.+rot.w));
    float t=1.-.25*p.z;
    local=st;
    float c=cos(rot.z),s=sin(rot.z);
    p.xy=mat2(c,s,-s,c)*p.xy;
    position=p;
    across=cos(b);
    gl_Position=vec4(p.x*.5625,p.y,t*.97-.16,t);
}
