#version 330
//sky05
in vec2 st;
uniform vec4 cam,ride,wave;
uniform float num;
uniform int layer;
out vec3 xyz;
out vec3 local;
flat out vec3 seed;
void main(){
    float i=floor(st.y*num+.001);
    float u=st.x,v=fract(st.y*num+.001)*2.;
    float a=hash(i+3.2*float(layer)),b=hash(i*.77+5.41),c=hash(i*1.41+53.);
    seed=vec3(a,b,c);
    float side=mod(i,2.)*2.-1.;
    float z=2.+(i+.81*b)*122./num;
    float s=layer==0?1.:layer==1?.17:.017;
    float r=1.91+4.7*b+4.7*s;
    vec2 axis=rot(.59*sin(z*.082)-.35)*(vec2(r*side,(c-.5)*15.));
    float l=layer==0?6.+14.*a:layer==1?1.61+5.6*a:.51+3.7*a;
    float h=(v-.5)*2.;
    float curve=(u-.5)*(1.2+.75*c);
    vec2 edge=vec2(1.54*s*(b+1.7)*h*sin(PI*u),curve*l);
    float pr=pow(abs(h),.57);
    float arch=1.-sq(curve);
    float j=textureLod(paint,vec2(u*.41+b,v*.12+c),1.).b;
    edge.x+=s*2.42*arch+.81*s*j;
    vec2 p=axis+rot(side*(.69*sin(z*.072)+.76*b-.38))*edge;
    z+=s*(pr*4.31-arch*1.81)+curve*l*(b-.79);
    xyz=vec3(p,z);
    local=vec3(u,v,j);
    vec2 offset=vec2(.64*sin(.11*ride.x),2.1*sin(.037*ride.x)-.56);
    gl_Position=lens05(vec3(p-offset,z-ride.x),cam.xy,cam.z,cam.w);
}
