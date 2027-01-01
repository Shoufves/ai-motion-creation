#version 330
uniform vec3 org,rt,up,fw,org1,rt1,up1,fw1;
uniform float lens,lens1,f;
uniform vec2 shift;
in vec3 xyz,color;
in vec2 st;
in float kind;
out vec2 tc;
out vec3 pos,raw,trail;
flat out vec3 dye;
flat out float mode;
vec3 deform(float t){
    vec3 p=xyz+vec3(shift,0.);
    if(length(shift)>1000.)p.z-=28.+sin(shift.y*.077)*7.;
    if(kind>=40. && kind<=46.){
        float side=2.*color.x-1.;
        float a=st.x;
        float y=st.y;
        float age=t-(8261.+.016*(y+696.));
        float cut=smoothstep(0.,37.,age);
        float started=smoothstep(8419.,8479.,t);
        float wind=smoothstep(8421.,8473.,t-.058*(y-470.));
        float recoil=smoothstep(8508.,8556.,t-.016*(y-735.));
        float curl=.48+.45*sin(y*.0057+.77*side)+.08*sin(.026*y+1.14*side);
        float bare=1.-smoothstep(995.,2030.,abs(y-630.));
        float radius=side>0.?192.+157.*curl:99.+109.*curl;
        float power=(side>0.?2.48:1.31)+.46*curl;
        float bend=max(.0005,power*wind*bare*(1.-.91*recoil));
        float h=xyz.z-854.+.000049*pow(max(0.,y-490.),2.)+.000034*(xyz.x-180.)*(xyz.x-180.);
        float s=radius/bend;
        float q=max(0.,(radius-a)/radius)*bend;
        float leaf=exp(-a/362.);
        float crack=2.63*sin(y*.071)+1.7*sin(y*.213)+.83*sin(.347*y);
        float opening=cut*(8.+25.*curl)+started*(54.+19.*sin(y*.0064))-recoil*31.;
        opening+=wind*(11.*sin(.0063*y+side*1.2+.085*t)+15.);
        p.x+=side*(opening+cut*crack)*leaf;
        p.x+=side*(max(radius-a,0.)-s*sin(q))-h*sin(q);
        p.z+=leaf*(cut*(7.+18.*curl)+crack*.245)+h*(cos(q)-1.)-side*s*(1.-cos(q));
        p.y+=side*wind*leaf*23.;
        p.z+=wind*(side<0.?31.:-23.)*leaf*(sin(y*.013+.052*t)-.27);
    }else if(kind==50.){
        float sign0=2.*color.x-1.;
        float d=max(0.,t-8282.45);
        float crack=st.x-.071;
        float front=clamp(d*.20-abs(crack)*.76,0.,1.);
        float fire=(1.-exp(-d*.5))*front;
        float height=(.012*d+.0041*d*d+.000025*d*d*d)*fire;
        float amp=height*(.93+.28*sin(3.*crack+sign0*1.5)+.085*sin(9.*crack-sign0)+.032*sin(33.*crack));
        p-=vec3(.067,.207,.976)*sign0*amp*328.;
        p.y-=d*3.;
    }
    return p;
}
void main(){
    vec3 p=deform(f);
    vec3 a=p-org,b=deform(f-.32)-org1;
    float z=dot(a,fw);
    vec2 aspect=vec2(1.125,-2.);
    gl_Position=vec4(lens*aspect*vec2(dot(a,rt),dot(a,up)),z*1.00007-.66,z);
    trail=vec3(lens1*aspect*vec2(dot(b,rt1),dot(b,up1)),dot(b,fw1));
    pos=p;raw=xyz;tc=st;dye=color;mode=kind;
}
