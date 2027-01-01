#version 330
//sky05
in vec2 st;
uniform vec4 cam,ride;
uniform int layer;
uniform float num;
out vec3 us;
flat out float tint;
void main(){
    float n=floor(st.y*num+.001);
    float v=fract(st.y*num+.001)*2.-.5;
    float a=hash(n*2.25+7.),b=hash(337.+n*.43),c=hash(478.-n*1.22);
    float ang=n*2.39996+.32*a;
    vec2 d=vec2(cos(ang),sin(ang));
    float r=layer==0?.93+14.4*b:1.56+3.16*b;
    float len=(.13+.81*c)*(layer==0?.8:1.66);
    float z=mod(a*57.-ride.x,57.)-3.;
    float w=(layer==0?.027:.014)*(.19+1.91*c)*ss(54.,41.,z);
    float k=st.x;
    vec2 xy=d*r+vec2(-d.y,d.x)*v*w*sin(PI*k);
    gl_Position=lens05(vec3(xy,z+k*len),cam.xy,cam.z,cam.w);
    us=vec3(k,v,z);
    tint=b;
}
