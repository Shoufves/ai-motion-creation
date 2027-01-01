#version 330
//sky05
uniform vec4 cam,ride,wave;
uniform int layer,page;
uniform float num;
in vec2 st;
out vec3 inkpos;
flat out vec3 type0;
void main(){
    float i=floor(st.y*num+.0001),u=st.x,v=fract(st.y*num+.0001)*2.;
    float a=hash(i+32.),b=hash(i*1.73+23.),d=hash(i*2.24+float(layer));
    float z=2.8+i*94./num;
    float w=layer==0?2.8+6.38*d:.027+.2*a;
    float phi=.24*z+8.6*b;
    float q=pow(max(.0,sin(PI*u)),.78);
    float span=15.+20.*a;
    float side=mod(i,2.)*2.-1.;
    float r=6.6+5.*b;
    float x=span*(u-.43);
    float arc=(x*x*.042-2.74*sin(u*5.86+phi))*.85;
    float y=(v-.16)*q*w+arc+r;
    if(layer==1)y-=2.57*d;
    vec2 p=rot(.27+.33*sin(.043*z)+.17*side)*vec2(side*y,x);
    z+=.37*x+.24*v*w;
    if(page==9){
        vec2 b0=rot(.167-.37*side+.26*sin(.12*z))*vec2(x,y*side);
        p=b0+vec2(2.24*sin(z*.113),.32*cos(.13*z));
        z-=.43*y;
    }
    float leap=layer==1?ss(.0,.37,ride.y)*ss(1.,.68,ride.y)*9.42:0.;
    if(layer==2){
        // Close folds inherit the two banks. Each spine and its two cut leaves
        // cross the near plane separately; the distant sheet keeps its bearing.
        float id=floor(i/3.),leaf=i-id*3.;
        float on=page==8?(id==0.?6606.:id==1.?6615.:6626.):
                         (id==0.?6674.:id==1.?6685.:6695.);
        float dt=f-on-.51*leaf;
        float extent=ss(-9.,-3.7,dt);
        x=(u-.5)*29.;
        float m=id==1.?-1.:1.;
        float broad=(leaf==0.?1.86:leaf==1.?.48:.172)*q;
        float h=4.5+.021*x*x+1.38*sin(.29*x+id*2.)+.76*leaf;
        float tooth=(v-.51)*broad*extent;
        vec2 bank=vec2(x,m*(h+tooth));
        p=page==8?rot(-1.04-.13*id)*bank:rot(-.39+.34*id)*bank;
        float depth=10.36-.38*m*x+.012*x*x+.17*tooth-2.95*dt;
        gl_Position=lens05(vec3(p,depth),cam.xy,cam.z,cam.w);
        inkpos=vec3(u,v,depth);
        type0=vec3(id*.32,leaf*.41,extent);
        return;
    }
    gl_Position=lens05(vec3(p,z-ride.x-leap),cam.xy,cam.z,cam.w);
    type0=vec3(a,b,d);
    inkpos=vec3(u,v,z-ride.x);
}
