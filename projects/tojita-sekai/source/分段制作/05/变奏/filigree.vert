#version 330
//sky05
uniform vec4 cam,ride,wave;
uniform float num;
uniform int layer,page;
in vec2 st;
out vec2 uv;
flat out vec4 key;
void main(){
    float i=floor(st.y*num+.0001);
    vec2 p=vec2(st.x,fract(st.y*num+.0001)*2.)*2.-1.;
    float a=hash(i*2.71),b=hash(i*27.12+.3),c=hash(i*5.3+17.);
    float z=layer==0?10.+22.*a:2.71+6.73*b;
    float x=(i/num)*94.-11.8-ride.x;
    float len=layer==0?.25+1.52*b:.27+1.13*c;
    float r=layer==0?.24+.29*c:.36+.61*a;
    float y=3.4*sin(.18*(x+ride.x)+2.*a)+4.2*(c-.51)+.27*ride.z;
    y+=.067*x*x*sign(b-.5);
    float gain=1.;
    if(layer==1)y*=.76;
    if(layer==1&&mod(i,3.)==0.){
        x=(i/num)*155.-12.-2.62*ride.x;
        if(f>=5895.&&f<5925.){
            // Only the approaching edge of the first cut leads the rush.
            if(i==9.)x-=.49*max(0.,x-2.6);
            gain=i==9.?-1.:-.61;
        }
        z=1.3+.71*c;
        len=1.54+1.76*b;
        r=.22+1.25*b;
        y=1.01*sin(3.7*i)+.056*x*x;
    }
    if(layer==2){
        z=4.17-3.8*wave.w;
        x=1.14-.46*wave.z;
        y=-.25-.77*wave.z;
        len=3.72-.86*wave.z;
        r=2.19-.42*wave.z;
        gain=ss(5925.,5930.,f);
        y-=2.15*(1.-gain)+1.46*wave.w;
    }
    if(page==0){
        float wait=ss(0.,1.5,ride.z-.096*i);
        y-=12.*(1.-wait);
        z*=1.24-.36*wait;
    }
    if(layer==1&&page==2)y+=sign(b-.5)*3.24*wave.z;
    vec2 v=vec2(p.x*r,p.y*len);
    v=rot(.39*sin(1.2*i)+.32*wave.w)*v;
    vec2 pos=vec2(x,y)+v;
    gl_Position=lens05(vec3(pos,z),cam.xy,cam.z,cam.w);
    if(layer==2&&f>=5925.){
        float toGo=1.-gain;
        vec2 mark=vec2(-.075,-.03)+toGo*vec2(.52,.21);
        mark+=rot(.31-.28*toGo)*(p*vec2(.645,.97));
        gl_Position=vec4(mark.x*.5625,mark.y,0.,1.);
    }
    uv=p;
    key=vec4(a,b,c,gain);
}
