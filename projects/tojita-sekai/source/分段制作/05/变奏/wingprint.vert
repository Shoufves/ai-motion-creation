#version 330
//sky05
in vec2 st;
uniform vec4 ride,cam,fold,wave;
uniform float key;
out vec3 grid;
flat out vec3 detail;
void main(){
    float i=key;
    float k=st.x,t=st.y;
    float g=ss(5782.,5789.6,f);
    float on=i==0.?g:i==1.?ss(5798.12,5800.29,f):i==2.?ss(5802.12,5804.1,f):i==3.?ss(5806.12,5808.,f):ss(5809.1,5811.7,f);
    float flip=ss(5824.1+i*.43,5831.+i*1.1,f);
    float arc=i==0.?1.08:i==1.?.89:i==2.?1.52:i==3.?1.12:.77;
    float len=i==0.?1.86:i==1.?1.18:i==2.?1.38:i==3.?1.53:2.21;
    float theta=i==0.?.36:i==1.?1.58:i==2.?2.78:i==3.?-.98:.102;
    float a=k-.5;
    float lobe=1.-.26*exp(-sq((a-.11)*23.))-.058*abs(sin(PI*5.*k+.13*i))-.021*abs(sin(PI*19.*k));
    lobe*=.86+.15*sin(4.*k+i)-.19*pow(abs(2.*a),3.)+.13*k;
    float u=t*lobe;
    float l=len*(.62+.38*on)*u;
    float w=.55+.45*on+.26*flip;
    float bend=.19*sin(t*PI)-.26*a*(1.-u)+.105*(1.-t);
    vec2 q=rot(a*arc*w+bend)*vec2(l+.08,.07*(1.-t));
    float cant=i==0.?-1.:1.;
    float phi=cant*(1.41*(1.-on)+1.21*flip);
    float dist=1.+q.y*sin(phi)*.684;
    q.y*=cos(phi);
    float release=ss(5825.+i,5835.+i,f);
    dist-=1.77*release;
    float rot0=theta+.06*fold.x-.26*flip+.22*(1.-on)+.044*sin(min(f,5790.)*.14+i);
    vec2 hinge=cam.xy+vec2(.09,.12)+.2*rot(theta)*vec2(1.,0.);
    vec2 p=hinge*dist+rot(rot0)*q;
    p+=rot(theta)*vec2(.19,.27)*flip;
    gl_Position=vec4(p*vec2(.5625,1.),dist*.98-.04,dist);
    grid=vec3(k,t,lobe);
    detail=vec3(i,on,flip);
}
