#version 330
//sky05
uniform vec4 cam,ride,wave,fold;
uniform float num,side,boost;
uniform int layer,page;
in vec2 st;
out vec4 uv;
flat out vec3 identity;
void main(){
    float i=floor(st.y*num+.0001),u=st.x,v=fract(st.y*num+.0001)*2.;
    float a=hash(i*1.4+side*.5),b=hash(4.17*i+18.*side);
    float row=layer==0?i:mod(i,5.);
    float id=hash(row*1.4+side*.5);
    float pos=mix(v,.02+.91*b+.023*(v-.5)*(.34+.66*a)*sin(PI*u),float(layer));
    bool after=page>=2;
    float width=after?16.9:10.8;
    float z=(u-.5)*width+row*9.53+3.+63.*float(after);
    float s=(pos-.5)*2.;
    float lift=2.1+3.71*id+.89*cos(.32*z+side)+1.64*sq(s);
    float ra=.072*z+side*.07;
    vec2 p=vec2(14.*s+2.18*sin(.15*z+side),side*(lift+.38*sin(4.*s+1.6*id)+.31*(1.-u)));
    if(layer==1)p.y-=side*(.18+.42*a);
    p=rot(.21*sin(ra)+.42*side*id-.27)*p;
    if(after){
        p=rot(.98+.47*sin(z*.11)+.37*side)*p;
        p+=vec2(-1.22,.64)*wave.w;
        p*=1.+1.16*fold.w;
    }else{
        p.y+=side*(13.*wave.y);
    }
    if(layer==1)z+=a*1.8;
    z+=2.4*sin(pos*2.82+3.*id)+s*s+side*.41*p.x;
    float advance=ss(17.,2.1,z-ride.x)*boost*(layer==0?2.36:3.91);
    gl_Position=lens05(vec3(p,z-ride.x-advance),cam.xy,cam.z,cam.w);
    uv=vec4(u,v,pos,z);
    identity=vec3(id,a,row);
}
