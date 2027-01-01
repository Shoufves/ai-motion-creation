#version 330
uniform vec3 loc,bx,by,bz;
uniform float f,side;
uniform vec3 anchor0,anchor1;
in vec2 st;
out vec2 uv;
out float depth,flex;
out vec2 plane;
#include JOINT
void main(){
    float across=st.x;
    float edge=.618+.031*sin(6.3*across+.33)+.014*sin(16.*across)+.006*sin(47.*across);
    float u=mix(edge,side<0.?0.:1.,st.y);
    float part=smoothstep(10741.17,10747.61,f-.38*across-.21*side);
    float tip=(1.-st.y);
    vec3 a=release(anchor0,11.);
    vec3 b=release(anchor1,10.);
    vec3 pt=mix(a,b,u);
    vec2 N=normalize(vec2(anchor0.y-anchor1.y,anchor1.x-anchor0.x));
    float width=2.3+6.47*exp(-pow(abs(u-.586)*4.9,2.))+.33*cos(u*7.2);
    float curl=sin(u*3.14159265);
    float arch=-3.4*curl+.48*sin(7.*u)*curl;
    float t=part*tip*side;
    float warp=1.16*t;
    pt.xy+=N*(arch+width*across*cos(warp)+t*3.5);
    pt.xy+=vec2(1.,.11)*t*6.32;
    pt.z+=curl*(-4.6+.64*across)-tip*part*(.6+6.2*tip)+width*across*sin(warp);
    // Bury both ends of the printed stem past the actual crease, even mid-tear.
    float root=smoothstep(.791,1.,st.y);
    pt+=vec3(side*normalize(b.xy-a.xy)*3.2,3.9)*root;
    vec3 rel=pt-loc;
    depth=dot(bz,rel);
    uv=vec2(u,across);
    plane=vec2((u-.587)*2.17,across*.8);
    flex=part*tip;
    gl_Position=vec4(1.02375*dot(bx,rel),1.82*dot(by,rel),depth-.11,depth);
}
