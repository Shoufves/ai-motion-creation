#version 330
//common
uniform vec4 gem,edge,turns;
layout(location=0)in vec2 st;
out vec3 W;
out vec2 tex;
void main(){
    float q=st.y;
    float face=st.x*6.2831853;
    float b=1.-abs(2.*q-1.);
    float spread=(q<.48?q/.48:(1.-q)/.52);
    spread=.23*spread+.77*min(1.,spread*1.65);
    vec3 m=vec3((q-.5)*edge.x+edge.w*sq(q),edge.y*spread*cos(face),edge.z*spread*sin(face));
    m.x+=edge.y*.25*cos(face)*b;
    m.y+=gem.w*sin(q*3.14159);
    m.yz=rot(turns.x)*m.yz;
    m.xz=rot(turns.y)*m.xz;
    m.xy=rot(turns.z)*m.xy;
    m+=gem.xyz;
    W=m;
    tex=st;
    float h=1.-m.z*.25;
    gl_Position=vec4(m.x*.5625,m.y,h*.97-.16,h);
}
