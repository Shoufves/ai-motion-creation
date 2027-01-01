#version 330
//sky05
in vec2 st;
uniform float num;
uniform int species;
uniform vec4 cam,ride;
out vec3 sampleAt;
flat out vec3 style;
void main(){
    float n=floor(st.y*num+.001);
    float v=fract(st.y*num+.001)*2.;
    float r0=hash(n+4.),r1=hash(n*1.89+3.),r2=hash(n*7.2+3.);
    float z=3.5+(n+.76*r2)*99./num-ride.x;
    float ang=mod(n,2.)*PI+cos(n*.32)*.79+.92*(r1-.54)-.28;
    float height=5.7+12.6*r0;
    float rad=height*.96+.7+6.4*r2;
    if(n==7.||n==12.)rad*=.855;
    if(n==11.)rad+=2.;
    if(n>14.)rad+=9.;
    vec2 uv=vec2(st.x,v);
    vec2 p=(uv-.5)*vec2(3.35,1.94);
    float tilt=.61*(r1-.5);
    vec2 xy=rot(ang)*(vec2(.2*n/num,rad)+height*rot(tilt)*p);
    z+=height*(.46*(v-.5)+1.99*sq(st.x-.49)+.87*(r0-.5)*(st.x-.5));
    gl_Position=lens05(vec3(xy,z),cam.xy,cam.z,cam.w);
    sampleAt=vec3(r0>.5?1.-uv.x:uv.x,uv.y,z);
    style=vec3(r0,r1,r2);
}
