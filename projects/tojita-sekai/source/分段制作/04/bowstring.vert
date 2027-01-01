#version 330
//common
layout(location=0)in vec2 st;
uniform vec4 lean,arc,pitch,drive;
out vec4 web;
out vec3 P;
vec3 mark(vec3 a,vec3 b,vec3 c,vec3 d,float u){
    float v=1.-u;return v*v*(a*v+3.*b*u)+u*u*(3.*v*c+d*u);
}
void main(){
    float row=arc.x;
    float index=arc.y;
    float t=st.x;
    float tilt=drive.x;
    float widen=drive.y;
    float spring=drive.z;
    float comb=drive.w;
    float k=st.y-.5;
    float edge=step(7.5,index);
    float loc=arc.z;
    // A standing wave drawn out into tension: the lip bends first, the foot trails behind it.
    float a=3.14159265*t;
    float w=pow(max(.0,sin(a)),.68);
    float fall=sin(row*2.95);
    float h=(1.-.73*row);
    float height=tilt*(2.32-.33*row);
    vec3 A=vec3(2.65,-.57+.19*row,-1.12+row*.56);
    vec3 B=vec3(.46,-.54-row*.89,.05+row*.41);
    vec3 C=vec3((.25-.74*tilt)-row*.92,height+.46*tilt-1.23*row,-.4+1.4*row);
    vec3 D=vec3(-1.82+.261*row+.57*tilt, -.05+.79*tilt-.67*row,1.44*row-.3);
    vec3 E=D+(D-C)*.28;
    vec3 H=vec3(-1.42+.53*row-.06*tilt,-.39+.571*tilt-.74*row,1.42*row+.25);
    vec3 I=vec3(-1.55+.855*tilt+.46*row,-.173+.56*tilt-.81*row,1.37*row+.38);
    if(slab==1){
        A=vec3(2.93,-.52,-.64);
        B=vec3(.41,-1.11+row*.094,.12+row*.42);
        C=vec3(.06,-1.45*tilt-.33*row,.72);
        D=vec3(-2.31,-.55+.63*tilt-row*.59,-.36+row*.49);
        E=H=I=D;
    }
    float s=t;
    if(slab==0)s=t*mix(.65-.062*row,.72+.269*arc.w,tilt);
    if(slab==1)s=t*.68;
    float tt=s/.68;
    vec3 p=s<.68?mark(A,B,C,D,tt):mark(D,E,H,I,(s-.68)/.32);
    float v2=(s-.68)/.32;
    vec3 tangent=s<.68?mix(mix(B-A,C-B,tt),mix(C-B,D-C,tt),tt):
        mix(mix(E-D,H-E,v2),mix(H-E,I-H,v2),v2);
    if(slab==0){
        float up=sin(t*8.24+pitch.z-2.63*row);
        p.y+=up*spring*w*.11;
        p.x+=widen*(p.x-.21)*(.27+.24*row);
        p.z+=w*fall*.32;
    }
    float opening=(.18+.91*row)*loc*comb;
    p.y+=w*opening*(slab==0?.83:-.59);
    p.x+=opening*(.12+.37*t*t);
    vec2 normal=normalize(vec2(-tangent.y,tangent.x));
    float swell=slab==0?1.13-.56*cos(8.4*t+row):.78+.35*t;
    float width=w*lean.w*swell*(1.-.76*ramp(.51,.755,s));
    float tw=arc.w*.46+.28+.51*sin(row*3.-t*2.31)+pitch.y*row;
    vec2 add=normal*width*k*cos(tw);
    p.xy+=add;
    p.z+=k*width*sin(tw);
    p.x+=loc*comb*(.18-.43*row);
    vec3 loc0=p;
    p.yz=rot(pitch.x)*p.yz;
    p.xz=rot(pitch.w)*p.xz;
    p.xy=rot(lean.z)*p.xy*lean.y+vec2(lean.x,action.w);
    p.z+=action.x+loc*comb*.51;
    P=loc0;
    web=vec4(t,st.y,cos(tw),width);
    float d=1.-p.z*.25;
    gl_Position=vec4(p.x*.5625,p.y,d-.023,d);
}
