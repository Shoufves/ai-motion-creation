#version 330
//common
layout(location=0) in vec2 st;
uniform vec4 axle;
uniform vec4 drift;
out vec3 W;
out vec4 D;
const float pi=3.14159265359;
vec3 scroll(float t,float u,float face){
    float a=-.56+9.62*t;
    float r=6.32*exp(-2.24*t);
    float taper=.35+.65*ramp(0.,.28,t);
    vec2 center=vec2(1.38*r*cos(a),r*sin(a));
    vec2 n=vec2(cos(a-.32),sin(a-.32));
    float loft=r*taper*(.381+.041*sin(8.*a));
    vec2 belly=center+n*(u*loft+.14*r*face);
    float z=r*(.19*face+.28*u+.14*u*u);
    float front=ramp(.29,0.,t);
    belly.x+=front*(8.7-.87*u);
    belly.y-=front*(3.8-1.2*u);
    vec3 v=vec3(belly,z);
    float closed=drift.w==0.?0.:action.w;
    if(closed>0.){
        float old=1.31+t*8.62;
        float R=7.26*exp(-2.65*t);
        vec2 p=vec2(1.46*R*cos(old),R*sin(old));
        p+=vec2(cos(old-.182),sin(old-.182))*(u*.56+.38*sin(u*1.68)+.07*face)*R;
        p+=vec2(5.4-1.1*u,-1.1-.44*u)*ramp(.41,0.,t);
        vec3 rolled=vec3(p,(face*.27+.44*sq(u)-.83*sqrt(1.-min(1.,u*u)))*R*.67);
        v=mix(v,rolled,closed);
    }
    v.xy=rot(drift.x)*v.xy;
    v.yz=rot(drift.y)*v.yz;
    v.xz=rot(drift.z)*v.xz;
    return v*axle.w+axle.xyz;
}
void main(){
    float u=st.y*2.-1.;
    float a=st.x;
    float t=a;
    float side=0.;
    float key=0.;
    if(slab==1){
        // Turn each plate about its own radial spine.
        float id=floor(st.x*27.+.001);
        a=fract(st.x*54.+.001);
        float width=.0358;
        float center=id/27.+width*.5;
        float kick=smoothstep(.0,.31,action.z-center);
        key=sin(kick*pi);
        float hinge=1.37*key;
        float roll=a*2.-.5;
        t=center+(roll-(.73-.52*action.w)*u+.32*u*u)*width*cos(hinge);
        side=roll*sin(hinge)*.95;
    }
    if(slab==2){
        float id=floor(st.x*33.+.001);
        a=fract(st.x*66.+.001);
        t=id/33.+.0085*a-.00275-.0161*u+.014*u*u;
        side=-.17-.055*sin(2.*pi*a);
    }
    if(slab==3){
        u=sign(drift.w)*(.89+.062*sin(st.y*6.28318));
        side=-.039+.059*cos(st.y*6.28318);
    }
    t=clamp(t,0.,1.);
    vec3 pos=scroll(t,u,side);
    W=pos;
    D=vec4(t,u,a,key);
    gl_Position=project(pos);
}
