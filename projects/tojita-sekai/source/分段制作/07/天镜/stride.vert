#version 330
uniform vec3 org,rt,up,fw,org1,rt1,up1,fw1;
uniform float lens,lens1,beat,f;
in vec3 xyz,color;
in vec2 st;
in float kind;
out vec2 tc;
out vec3 pos,trail;
flat out vec3 dye;
flat out float mode;
vec2 R(vec2 p,float a){float c=cos(a),s=sin(a);return vec2(p.x*c-p.y*s,p.x*s+p.y*c);}
vec3 displaced(float b){
    vec3 a=xyz;
    if(kind==30.){
        float train=b+.145*sin(6.283*(b-.122));
        float dt=st.x-train;
        float side=color.x;
        float s=color.z;
        float slide=sin(st.x*1.27+side*1.86);
        float away=1.-smoothstep(-.12,2.98,dt);
        float q=st.y;
        float a0=abs(2.*fract(st.x*.19+side*.15)-1.);
        float amp=.07+smoothstep(1.8,2.5,st.x)*(.36+.77*a0);
        float width=s*amp*(1.+slide*.58)*(15.+8.*cos(.97*st.x));
        float outer=side*(away*(6.1+2.1*slide)*s+width*q);
        float turn=color.y+1.06*side*away*away+sin(st.x*.73)*q*.91;
        vec2 xz=R(vec2(outer,width*(sin(q*3.14)*.21+.43*q*slide)),turn);
        a.xz+=xz;
        a.y+=width*(q*q*.24-.34*q+.12);
    }else if(kind==1.){
        float dt=max(0.,b*8.78048+.95);
        float g=(.33*dt+.51*dt*dt)*smoothstep(-.1,.95,dt-.33*abs(st.x));
        a.z-=g*color.r*(.95+.19*sin(st.x*5.+color.r)+.062*sin(st.x*21.+color.r));
        a.x+=g*.29*color.x;
    }else if(kind==2.){
        float d=b-1.06;
        float tear=smoothstep(-.09,2.76,d+.79*st.x+.16*sin(st.x*8.));
        float r=sin(tear*1.5708);
        a.x+=color.x*(4.*tear+1.6*r*st.x);
        a.z+=color.x*(8.*tear+2.71*st.x*r);
        a.y+=tear*st.y*12.+r*3.*sin(st.x*3.61);
    }else if(kind==3.){
        a.z-=b*b*1.8;
        a.y+=b*25.+7.*b*b;
        a.x-=b*6.5;
    }else if(kind<12.){
        float d=b-color.x;
        float catch=smoothstep(-1.25,.064,d);
        float flick=smoothstep(.062,.56,d+.12-st.x*.23);
        float k=1.+.058*color.x;
        float sway=sin(st.x*4.5-color.x*2.3);
        a.x+=color.y*k*(2.64-2.64*catch+flick*2.2)*(.81+.27*sway);
        a.z+=k*mix(-.92,.18,catch)*sway+k*1.6*flick*(.38+sway*.32);
    }else if(kind<20.){
        float p=mix(color.x,color.y,st.x);
        float dt=p-b;
        float q=exp(-abs(dt-1.3)*.66);
        float k=(1.-st.y)*(1.-st.y);
        a.z+=k*(2.7+color.x*.29)*sin(p*1.1+.4*b)*q;
        a.x+=k*(1.+color.x*.13)*cos(.96*p+1.44*b)*q;
    }
    return a;
}
void main(){
    vec3 p=displaced(beat);
    vec3 a=p-org,b=displaced(beat-.03986)-org1;
    float z=dot(a,fw);
    vec2 aspect=vec2(1.125,-2.);
    gl_Position=vec4(lens*aspect*vec2(dot(a,rt),dot(a,up)),z*1.00003-.084,z);
    if(kind==1.)gl_Position.z=0.;
    trail=vec3(lens1*aspect*vec2(dot(b,rt1),dot(b,up1)),dot(b,fw1));
    pos=p;tc=st;dye=color;mode=kind;
}
