#version 330
//sky05
in vec2 st;
uniform vec4 cam,ride;
uniform float num;
uniform int layer;
out vec3 leaves;
flat out vec3 key;
void main(){
    float i=floor(st.y*num+.001);
    vec2 uv=vec2(st.x,fract(st.y*num+.001)*2.);
    float a=hash(i*23.+3.),b=hash(i+103.);
    float side=mod(i,2.)<1.?1.:-1.;
    float z=i*3.71+2.37*a-ride.x+2.6;
    float r=8.+9.4*b;
    vec2 q=uv-.5;
    float phase=i*1.3+.45*ride.y;
    float k=.26*side+sin(phase)*.48+1.26;
    vec2 p=rot(k)*vec2(q.x*1.23,q.y*1.74)*r;
    p+=vec2(side*(1.9+.35*r),side*(1.6+2.41*a));
    p+=rot(.79)*vec2(sin(phase)*2.1,.13*z);
    z+=3.*q.x+2.9*sin(3.*q.y)+.78*(uv.y-.5)*q.x;
    if(layer==0){p.x+=.18;z+=.31;}
    gl_Position=lens05(vec3(p,z),cam.xy,cam.z,cam.w);
    leaves=vec3(uv,z);
    key=vec3(i,a,side);
}
