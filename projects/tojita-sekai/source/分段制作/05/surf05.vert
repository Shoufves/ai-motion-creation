#version 330
//sky05
in vec2 st;
uniform vec4 ride,lift;
uniform int job;
uniform float side;
out vec3 flow;
out vec4 web;
vec3 surf(float z,float t){
    float zz=z-ride.x;
    vec2 tc=vec2(z*.053+side*.317,t*.296);
    vec4 a=textureLod(paint,tc,1.7);
    vec4 b=textureLod(foil,tc*1.8,1.);
    float mouth=ss(2.,42.,z);
    float h=1.18+.47*cos(z*.7+side)+.68*sin(z*.24)+.62*a.r+.377*b.b;
    float roll=ss(.06,.41,t)*ss(.93,.41,t);
    float crest=roll*(2.4+3.2*mouth)*(1.+.46*side*sin(z*.185));
    float w=(2.35+.92*cos(.35*z+side)+.61*mouth);
    float x=t*3.61*w+9.*sq(ss(.57,1.,t))*(1.+w);
    x+=-.72*roll+.34*h*roll+.082*b.g*t;
    float y=-.82-.003*z+.123*(a.r+b.g-1.)+.032*sin(z*3.21+t*16.);
    y+=crest*(.36*h+.27*a.g+.17*b.g);
    x-=.26*y*roll;
    web=vec4(t,roll,z,h);
    return vec3(x*side,y,zz);
}
void main(){
    float z=0.;vec3 p;
    if(job==0){
        float j=st.x;
        z=ride.x-8.+j*24.+j*j*j*56.;
        p=surf(z,st.y);
        flow=vec3(p.xy,z);
    }else{
        float n=job==1?470.:210.;
        float i=floor(st.y*n+.001);
        float v=fract(st.y*n+.001)*2.-.5;
        float a=hash(i+7.*side),b=hash(i*2.7+side),c=hash(i*5.31+8.);
        z=-2.+a*76.;
        p=surf(z,.337+.084*c);
        float len=.3+2.84*b;
        float k=st.x;
        p.z-=k*len;
        p.y+=(len*(1.-k)*(.48+c)+(.67-.47*k)*sin(k*PI)*.53)*(.49+.6*lift.z);
        p.x-=side*((.44*b+1.)*(.42+c)*(1.-k)+.32*c);
        p.y+=v*(.012+.051*c)*sin(k*PI);
        if(job==2){
            z=a*50.;
            p=vec3(side*(.53+3.74*b),.4+10.4*c,z-ride.x);
            p.y+=st.x*(.077+1.36*b);p.z+=st.x*(1.32-1.55*lift.z);
            p.x+=v*(.019+.117*pow(c,7.))*sin(PI*k);
        }
        flow=vec3(k,v,b);
    }
    p.y-=1.6*lift.z*lift.z+2.85*lift.w;
    p.z+=2.7*lift.w;
    p.yz=rot(ride.y)*p.yz;
    gl_Position=lens05(p,lift.xy,ride.z,ride.w);
}
