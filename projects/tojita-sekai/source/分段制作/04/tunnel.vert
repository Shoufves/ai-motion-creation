#version 330
//common
layout(location=0)in vec2 st;
uniform vec4 hinge;
out vec2 uv;
out vec3 W;
out float flip;
void main(){
    // Ruled girders turn inside-out: initially read as the dark ribs of the sea in section.
    float r=hinge.x;
    float z=hinge.y;
    float sweep=action.z;
    float a=st.x;
    float t=st.y;
    float weight=hinge.w;
    float direction=hinge.z;
    float angle=(t-.29)*(1.62+.63*sin(r*1.31))+.29*sin(t*2.+r);
    float open=ramp(-4.,2.3,sweep-z);
    float w=(.26+weight*(.56+.31*sin(angle+1.3*r)))*(1.-.46*open);
    w*=.36+2.14*sqrt(max(0.,t*(1.-t)));
    float band=1.17+weight*.65+(a-.28)*w;
    float radius=band*(1.-.31*t)+.94*t*t;
    vec3 p=vec3(-direction*cos(angle)*radius,1.73*sin(angle)*band-.54,z);
    p.x+=direction*(2.6*t*t+.26+3.66*sq(t-.4)*open)+.65*cos(r);
    p.y+=11.*pow(t,6.)-16.*pow(1.-t,5.);
    p.z+=3.76*(t-.29)*sin(1.63*r);
    p.z+=.51*cos(t*3.46+r)+.31*sin(angle)-a*a*.16;
    float q=sin(open*3.14159);
    p.xz=vec2(0.,z)+rot(direction*(9.*sin(r*1.6)+open*66.))*(p.xz-vec2(0.,z));
    p.xy=rot(sin(r*1.4)*36.-26.+direction*open*23.)*p.xy;
    p.x+=direction*open*2.91;
    p.y-=open*(1.28+r*.11);
    p.z+=q*(t-.5)*3.8;
    W=p;flip=q;uv=st;
    gl_Position=project(p);
}
