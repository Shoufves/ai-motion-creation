#version 330
//common
layout(location=0) in vec2 st;
out vec3 xyz,flow;
out vec2 local;
out float coam,stream;

vec3 section(float x,float v,float side){
    // The moving tip is the origin. Increasing x is aft. The free surface folds over itself at the lip.
    float d=max(0.,x+.31);
    float speed=wake.x, k=wake.y;
    float u=x-speed;
    float b=S(-.26,.73,x);
    float R=k*(.17+.365*d+.3*sqrt(d+.001))*(.98+.048*sin(.77*u+side)+.049*sin(1.08*x+side));
    float depth=b*k*(.65+sqrt(d)*.62);
    float ridge=k*b*(.15+sqrt(d)*.4+.068*d);
    float r=sin(u*.92+side*15.)*.19+.077*sin(4.7*u+side*4.);
    float a=textureLod(foil,vec2(u*.132+side*.25,v*.293+side*.11),2.).b;
    float cut=textureLod(foil,vec2(u*.48+side*.32,v*.42+side*.7),1.).b;
    float h=ridge*(.79+.39*a+.16*cut+r);
    float t=v/.46;
    float z=(R+.18)*(.07*t+.93*smoothstep(0.,1.24,t))+.046*min(t,1.);
    float y=-depth*(1.-S(.15,1.04,t));
    if(t>1.)z=R+.089+.12*R+(.75+.4*R)*pow(t-1.,1.68)+228.*pow((v-.46)/.54,5.);
    else z=(R+.079)*(.59*t+.53*S(.1,.95,t))-.155*h*sin(t*PI)*S(.42,.77,t);
    float e=S(.4,1.,t)*(1.-S(1.,1.62,t));
    y+=h*e;
    float surf=(a-.5)*.044+(cut-.5)*.021;
    y+=surf*min(1.,v*3.)+.012*sin(1.91*(x-speed)+z*3.+.04*f);
    y+=.025*sin(3.76*u-2.2*z+.31*a)*sin(1.57*u+4.*z+.4*a);
    z+=S(.17,.44,v)*b*(.085*sin(.95*u+side)*R+(.075*a+.11*cut)*h);
    coam=e;
    stream=b*k;
    return vec3(x,y,side*z);
}
void main(){
    vec3 q;
    local=st;
    float side=wake.w;
    coam=0.;stream=0.;
    if(part==0){
        float s=(st.x-.39)*2.;
        float x=s*(5.9+18.*s*s+58.*pow(abs(s),6.));
        q=section(x,st.y,side);
        flow=vec3(x-wake.x,st.y,side);
    }else if(part==1){
        // The porcelain is a single rounded blade, not an aircraft.
        float u=.5-.5*cos(st.x*PI);
        float v=st.y*6.2831853;
        float b=pow(max(0.,sin(PI*pow(u,.577))),.74)*(.94-.46*u);
        float h=.233*b;
        float rise=.194*(1.-u)-.246*b+.071*b*sin(u*4.19);
        vec3 m=vec3(u-.5-.089*b*sin(v),h*sin(v)+rise,
                    b*(.125*cos(v)*(.96+.43*sin(v))-.176*sin(v)*sin(v)-.03*sin(v)));
        m.yz=turn(glide.z)*m.yz;
        m.xy=turn(glide.w)*m.xy;
        q=m*glide.x+vec3(0.,glide.y,0.);
        flow=vec3(u,sin(v),cos(v));
    }else if(part==2){
        float n=floor(st.y*2.+.5);
        float t=st.x;
        float x=.38*glide.x+pow(t,1.33)*(edition==2?min(.63,lens.x*.31):11.);
        float w=(.012+.006*t+.017*sqrt(t))*(1.+.47*sin(7.*t-.12*f));
        if(edition==2)w=.009*(1.-t);
        q=vec3(x,glide.y+(-.029+.5*sin(glide.w))*glide.x-t*t*(edition==2?.072:.078)+(.5-st.y)*w,.006+.004*sin(t*31.));
        q.y+=w*.36*sin(9.*t+.1*f);
        flow=vec3(x-wake.x,t,0.);
    }else{
        // Each crest feeds a different flight of long tapered spray and lithographic chips.
        float index=floor(st.y*300.+.01);
        float r=hash(index+side*8.);
        float b=hash(index*7.4+side);
        float c=hash(index*3.2+side*22.);
        float s=fract(.011*wake.x+index*.618);
        float x=-.7+41.*s;
        float life=fract(wake.x*(.115+.045*c)+b+side);
        vec3 base=section(x,.46,side);
        float l=st.x;
        float A=pow(life,1.14)*.84+.16*l;
        float width=.026+.106*pow(b,3.);
        float scale=max(0.,min(x*.53,1.))*(.68+.16*min(x,11.))*wake.y;
        float strength=S(0.,.18,life)*S(1.,.65,life)*scale;
        float dist=(.18+1.46*r*r)*A;
        float g=fract(st.y*300.+.01);
        float edge=(g-.26)*width*strength*sin(PI*l);
        q=base+vec3((.34+.93*c)*dist,(A-A*A*.88)*(.4+1.64*r),side*dist*(.3+.83*c))*scale;
        q.y+=edge+.086*strength*l;
        q.z+=edge*side*.93;
        flow=vec3(l,g,r);
    }
    xyz=q;gl_Position=project(q);
}
