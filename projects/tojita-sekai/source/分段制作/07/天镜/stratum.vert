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
        float side=color.x*2.-1.;
        float a=st.x;
        float y=st.y;
        float h=xyz.z-815.+21.*sin(.004*(y-100.))+.000012*(xyz.x-450.)*(xyz.x-450.);
        float t0=t-8283.;
        float fire=t0-smoothstep(-1160.,1050.,y)*54.-max(0.,y-914.)*.018;
        float cut=smoothstep(-14.,27.,fire);
        float run=clamp(y-690.,-590.,4800.);
        float phase=t-8388.-run/29.;
        float g=smoothstep(-11.,30.,phase);
        float slow=1.-smoothstep(59.,104.,phase);
        float west=1.-smoothstep(1004.,1652.,y);
        float sign1=side*(1.-west*2.);
        float sn=sin(y*.006+.91*side);
        float air=sin(.017*y+.037*t);
        float radius=221.+87.*sn+51.*sin(y*.0031);
        float rad=(2.17+.38*air+.21*sn)*g*slow;
        float angle=max(.002,rad*min(1.,1.-min(a,radius)/radius));
        float k=radius/max(.002,rad);
        float spring=smoothstep(2410.,3230.,y);
        float crack=(4.*sin(.059*y)+2.73*sin(.173*y)+1.6*sin(.393*y)+.9*sin(.886*y))*cut;
        float shell=exp(-max(a,0.)/475.);
        float wave=sin(.0068*y-.052*t+side);
        float gate=1.-.94*smoothstep(3240.,3850.,y);
        float open=cut*(18.+12.*wave)+g*slow*(76.+26.*air+54.*spring);
        float roll=(max(radius-a,0.)-k*sin(angle))*step(.004,rad);
        float dz=k*(1.-cos(angle))*step(.004,rad);
        p.x+=side*((open+crack)*shell+roll)*gate-h*sin(angle)*sign1*side*gate;
        p.y+=side*shell*gate*g*slow*(27.+11.*wave);
        p.z+=gate*(-sign1*dz+h*(cos(angle)-1.)+shell*(19.*cut+37.*g*slow*wave+.19*crack));
        if(kind==46.){
            p.z+=gate*g*color.z*9.*sin(.019*y+phase*.319+side);
            p.x+=side*gate*g*color.z*12.*sin(.019*y+phase*.258);
        }
    }else if(kind==50.){
        float sign0=2.*color.x-1.;
        float d=max(0.,t-8282.6);
        float crack=st.x-.071;
        float front=clamp(d*.79-abs(crack)*.97,0.,1.);
        float amp=(.026*d+.020*d*d)*front*(.88+.24*sin(2.8*crack+sign0*1.5)+.07*sin(8.*crack-sign0)+.021*sin(30.*crack));
        p-=vec3(.062,.186,.981)*sign0*amp*941.;
        p.y-=3.*d;
    }else if(kind==51.||kind==52.){
        p.x+=1.09*sin((t-8282.)*.062+xyz.x*.038)*(1.-st.y);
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
