#version 330
out vec2 addr,grain;
out float flank,fold,k,mould;
uniform vec4 cue;
uniform vec2 joint;
uniform float phi,splay;
uniform float step0[13];
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
void main(){
    int index=gl_VertexID/12;
    int face=(gl_VertexID%12)/6;
    int id=gl_VertexID%6;
    float u=.5*float(face)+.5*float(id==1||id==3||id==5);
    float v=float(id==2||id==4||id==5);
    float j=float(index-6);
    float a=2.904/13.;
    float theta=(j+u-.5)*a;
    float r=mix(.012,1.509,v);
    k=step0[index];
    float h=sin(3.87*j+.27);
    // Coordinates on a single unrolled print. The fold is in the surface, never in the image.
    vec2 p=vec2(sin(theta),cos(theta))*r;
    addr=.5+.5*(p-vec2(0.,.74))/vec2(1.7777778,1.);
    grain=vec2(u,r);
    flank=float(face);
    fold=j;
    mould=theta;
    float angle=theta*splay+.21*k*h-.82*theta*k*abs(j/6.);
    vec2 strip=vec2(sin(angle),cos(angle));
    float ridge=1.-2.*abs(u-.5);
    float z=.108*sqrt(max(.0,1.-splay*splay))*(ridge-.5)*r;
    vec2 xy=strip*r;
    xy+=vec2(sin(angle+.26*k*h),cos(angle+.26*k*h))*k*(3.77+.18*h)-.59*k*abs(j/6.)*vec2(sign(j),-.32);
    xy=turn(phi)*(xy*cue.z);
    z+=xy.y*.31+xy.x*cue.x+k*(.63+r*h*.088);
    float depth=1.-z*.26;
    gl_Position=vec4((joint*depth+xy)/vec2(1.7777778,1.),-z*.21,depth);
}
