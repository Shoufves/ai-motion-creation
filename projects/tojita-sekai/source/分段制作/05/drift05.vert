#version 330
//sky05
uniform vec4 cam,ride,wave;
uniform float num;
uniform int layer,page;
in vec2 st;
out vec3 local;
flat out vec3 pigment;
void main(){
    float id=floor(st.y*num+.001);
    float v=fract(st.y*num+.001)*2.-.5;
    float l=st.x-.5;
    float a=hash(id*1.214+16.),b=hash(id*2.16+43.6),c=hash(id*1.736+174.);
    float e=hash(id*3.61+28.);
    float t=ride.y;
    float u=layer==0?st.x:a;
    float r=layer==0?mix(.26,.78,b):b;
    float q=layer==0?0.:(c-.5)*sq(.4+e*.61);
    float scale=layer==0?.52:layer==1?.071:layer==2?.097:.213;
    float depth=10.+87.*u;
    vec3 w;
    float offset=0.;
    if(page==8){
        // Scattering screen: the branch is turned edge-on into a curtain of stars.
        float stretch=1.-.54*wave.z;
        float y=2.8*sin(7.31*u+.56)+19.*(r-.5)*(.84+sin(11.*u));
        float x=11.74*cos(5.31*u-.96)+.32*y+15.*q;
        w=vec3(x,y+5.6*q,depth-ride.x+7.*r);
        w.xy=rot(.29+.65*wave.x+.32*wave.z)*w.xy;
        w.y+=sin(.085*ride.x)*2.;
    }else if(page==9){
        // Two depth planes meet along a line of caustics. One is above, one below.
        float side=mod(id,2.)*2.-1.;
        float h=sin(u*5.17+.84+1.46*side);
        float x=(r-.5)*51.+6.*sin(5.41*u);
        float y=side*(1.63+9.8*h+7.1*q+.022*x*x);
        scale*=1.28;
        w=vec3(x,y,depth-ride.x+7.*q);
        w.xy=rot(-.4+side*(.54+.33*cos(4.6*u)))*w.xy;
        w.y+=.034*x*x-3.7;
    }else if(page==10){
        float side=mod(id,2.)*2.-1.;
        float zz=1.+168.*u;
        float hip=cos(7.41*u);
        float x=side*(5.6+12.*q+2.4*sin(11.*u)+1.34*hip);
        float y=(r-.5)*33.+7.*hip;
        w=vec3(x,y,zz-ride.x+4.*r);
        w.xy=rot(.91*sin(10.*u+.72)*side)*w.xy;
    }else{
        float x=(r-.5)*68.;
        float h=sin(6.*u+6.*q)*3.4;
        float top=wave.x;
        float distance=4.+61.*u;
        float y=h+16.*q+.003*x*x;
        y=mix(y,-.011*x*x+q*(9.-8.7*wave.y)+h*(1.-.97*wave.y),top);
        w=vec3(x,y,distance-ride.x);
        scale*=.37+.21*(1.-wave.y);
        if(layer==3)scale*=.079;
    }
    float width=scale*(.38+.92*c)*ss(.34,4.1,w.z);
    if(layer==3&&page==10)width*=.52;
    if(layer==0){
        width*=.28*ss(6.,21.,w.z)*sin(PI*u);
        w.xy+=v*width*vec2(b-.5,1.);
    }else{
        vec2 p=normalize(w.xy+vec2(.004,.001));
        vec2 g=vec2(-p.y,p.x);
        float shape=layer==3?3.87:layer==2?2.17:1.1;
        if(page==11)shape=1.;
        float factor=1.+.17*max(0.,12.-w.z);
        w.xy+=width*(p*l*shape*factor+g*v);
        w.z+=l*shape*width*ss(18.,2.,w.z);
    }
    pigment=vec3(b,e,c);
    local=vec3(l,v,w.z);
    gl_Position=lens05(w,cam.xy,cam.z,cam.w);
}
