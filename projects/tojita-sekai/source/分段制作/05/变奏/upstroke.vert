#version 330
//sky05
uniform vec4 cam,ride,wave,stroke;
in vec2 st;
out vec3 uv;
flat out float blade;
void main(){
    float n=stroke.x,frame=stroke.y,k=stroke.z,coast=stroke.w;
    float strip=floor(st.y*18.+.0001), v=fract(st.y*18.+.0001)*2.;
    float u=st.x;
    float a=hash(strip+8.1*n);
    float span=21.8+2.31*n;
    float side=n==0.||n==2.?1.:-1.;
    float x=(u-.5)*span*1.8;
    float strike=n==0.?2.74:n==2.?2.53:n==3.?2.44:0.;
    float base=-9.48+13.6*k+12.3*coast+strike*(1.-coast);
    float d=x*.058;
    float y=base+.24*side*x-2.7*d*d+1.63*sin(3.01*d+1.7*n);
    float z=14.8+.18*side*x+1.4*d*d-13.2*coast-5.01*k;
    // A single scored ridge, then an opposed fold, a fork, and the lifted crown.
    float body=2.07+n*.52;
    if(n==1.)y+=4.1*d*d+1.83*sin(2.3*d);
    if(n==2.)y-=1.67*cos(.91*d)+2.25*d;
    if(n==3.)y+=1.14-2.84*d*d;
    float branch=mod(strip,2.);
    if(strip>=1.){
        float level=fract(strip*.5)+floor(strip*.5)*.15;
        y-=level*body+.7*branch+.23*sin(6.*d+strip);
        z+=.81*level;
        if(n>=2.&&branch>.0){
            y+=d*(n==3.?-6.1:4.82)-.86-1.58*sin(d*1.82);
            z+=.43;
        }
        body=strip==1.?body*.42:strip==2.?body*.17:.041+.091*a;
    }
    float t=cos(d*1.8+n*.6);
    float pulse=clamp(.8+.26*t+.17*sin(4.4*d+n),.14,1.51);
    if(n>=2.)pulse*=.39+.86*smoothstep(.015,.91,abs(d+.1));
    float feather=(v-.69)*body*pulse;
    z+=.36*feather;
    y+=feather;
    x+=.5*feather*side;
    vec2 pos=vec2(x,y);
    gl_Position=lens05(vec3(pos,z),cam.xy*.37,.04*side+cam.z*.36,1.51);
    uv=vec3(u,v,z);
    blade=strip;
}
