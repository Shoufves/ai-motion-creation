in vec2 st;
uniform vec3 loc,bx,by,bz,last;
uniform float side;
out vec2 uv;
out vec3 wet;
out float pressure;
void main(){
    uv=st;
    float u=st.x,v=st.y;
    bool left=side<0.;
    float t0=left?10769.:10782.;
    float lift=ease0(t0,t0+33.,f);
    float y=left?-.19+u*.301:.6+u*.17;
    vec3 a=foldPoint(y,side,.887,wet);
    float towards=left?161.:143.;
    float l=v*towards;

    float pleat=.74*abs(u+.22+.12*v)-.11;
    float scale=left?1.:.757;
    float s=ease0(.0,.39,v);
    float x=.57+1.69*sin(5.1*v+.92);
    vec3 peak=vec3(side*(8.4+2.9*x+19.*lift-.7*u+.39*(u-.27)*u),side*(2.+8.*sin(3.7*v)-4.*v),-l);
    vec3 tang=vec3(-side*(3.14+4.8*lift),side*6.2,0.);
    float theta=side*(.81+1.4*v+.21*sin(5.57*v));
    float w=scale*(8.+15.*sin(v*3.07));
    vec3 across=vec3(sin(theta),cos(theta),0.)*u*w+vec3(cos(theta),-sin(theta),0.)*w*pleat;
    vec3 off=mix(a*24.,peak+across,s);
    off.z=24.*a.z*(1.-v)-l;
    off.xy+=tang.xy*v;
    off.x+=side*v*lift*(left?29.:24.);
    off.y+=side*lift*v*57.;
    float strain=ease0(10801.,10916.,f);
    off.xy+=side*vec2(19.,22.)*ease0(.014,.52,v)*strain;
    off.xy+=vec2(-1.,.92)*sin(v*12.)*strain*(left?6.8:-11.3)*ease0(.0,.124,v);
    pressure=lift;
    vec3 rel=last+off-loc;
    float z=dot(bz,rel);
    gl_Position=vec4(1.02375*dot(bx,rel),1.82*dot(by,rel),z-.11,z);
}
