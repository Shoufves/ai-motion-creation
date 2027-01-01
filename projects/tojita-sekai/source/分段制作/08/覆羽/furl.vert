#version 330
uniform float f;
in vec3 source;
in vec2 st;
in vec4 leaf;
in vec4 travel;
out vec2 local;
out vec2 plane;
flat out vec4 order;
flat out float age;
mat2 rot(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
float s(float a,float b){return smoothstep(a,b,f);}
void main(){
    float t=leaf.x,k=leaf.y,i=leaf.z;
    float bend=cos(k*3.14);
    float first=travel.x;
    float hit=first+11.;
    float last=travel.y;
    float approach=1.-s(first-2.,hit);
    float beyond=max(0.,(f-last+7.)/12.);
    float leave=beyond*beyond;
    float breath=(f-hit)*.012;
    vec3 q=source;
    float u=st.x,v=st.y;
    vec2 norm=vec2(cos(travel.z),sin(travel.z));
    vec2 dir=vec2(-norm.y,norm.x);
    float height=dot(q.xy,norm);
    // Roll the leaf along its own oblique spine rather than around the camera.
    float flutter=1.43*approach+1.61*leave+.23*breath;
    q.xy+=dir*(.07*approach+.09*leave+travel.w*v*(cos(flutter)-1.)+.057*breath);
    q.xy+=norm*(.71*approach+.122*leave+.125*breath);
    q.z+=.24*approach-.96*leave-.17*breath+(height-.35)*sin(flutter)*.68+travel.w*v*sin(flutter);
    q.xy=rot(bend*(-.26*approach+.13*leave+.18*breath))*q.xy;
    float scale=1.+.71*approach+.16*cos(k*2.3);
    q.xy*=scale;
    q.z+=1.;
    vec2 center=vec2(.24,.038)+vec2(.07,-.056)*(1.-s(9899.,9925.))-vec2(.168,.074)*s(9968.,10016.);
    q.xy+=center*q.z;
    if(k==7.)q.x+=.196*q.z*max(.0,-source.x)*smoothstep(9990.,9998.,f);
    q.xy+=vec2(.024,-.32)*q.z*smoothstep(10015.,10025.,f)*float(k>9.);
    float intro=s(9973.,10016.);
    float a=clamp((f-10016.)/69.,0.,1.);
    float dt=1.-69.*(.42*a+.58*a*a)/75.32;
    float tier=1.23+.25*(t-.5);
    vec2 axis=vec2(29.,-7.)/1080.;
    float zoom=1.+intro*tier*(-.109+.505*dt);
    vec2 lift=(vec2(-62.,107.)*dt+vec2(0.,37.))*intro*tier/1080.;
    q.xy=(q.xy-axis*q.z)/zoom+(axis-lift)*q.z;
    gl_Position=vec4(q.xy*vec2(1.125,2.),q.z-.075,q.z);
    plane=source.xy;
    local=st;
    order=leaf;
    age=s(first-1.,first+4.)*(1.-s(last+5.,last+8.));
    if(age<.001)gl_Position=vec4(2.,2.,0.,1.);
}
