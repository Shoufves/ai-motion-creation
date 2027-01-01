in vec2 st;
uniform vec3 loc,bx,by,bz,last;
uniform float key;
out vec2 uv;
void main(){
    float t=st.y;
    float w=st.x;
    float k=rng0(key);
    float n=rng0(key+19.);
    float side=key<6.?-1.:1.;
    float force=ease0(10767.+key*4.,10847.+key*5.,f);
    float split=ease0(10841.+key*5.,10853.+key*5.,f);
    vec3 wet;
    vec3 pt;
    if(key<11.){
        float y=float[11](-.38,-.344,-.55,.147,.253,.75,-.33,-.551,.159,.165,.184)[int(key)];
        vec3 anchor=foldPoint(y,side,.83,wet);
        float a=side*(.216+.12*cos(key)+.342*force)*t;
        float b=(k-.4)*.417*sin(1.669*t)+(.018+.021*k)*sin((3.+k)*t);
        float scale=.084+.182*force-.19*split;
        pt=anchor+vec3(-a,b,-.25*t*(.28+force))*(.36+1.68*scale);
    }else{
        side=key<17.?-1.:1.;
        float s=side<0.?-.375+.12*(key-13.)+.084*k:.21+.035*(key-20.)+.09*k;
        if(key==20.)s=-.223;
        vec3 anchor=tip(s,side,.909,wet);
        float pluck=side<0.?ease0(10804.,10844.,f):ease0(10875.,10946.,f);
        float distance=(.05+.174*n+.121*k)*t;
        vec2 run=inward(side);
        vec2 angle=vec2(-run.y,run.x);
        vec2 lift=run*(1.-.627*pluck)+angle*((k-.58)*2.6+.8*pluck+.241*sin(5.*t+key));
        pt=anchor+vec3(lift,-(.116+.66*pluck))*distance;
        if(key==20.){
            // The free end, pulled across the gap, catches the first transmitted glint.
            float tension=ease0(10912.,10948.,f);
            float tick=f-10955.;
            float pivot=exp(.147*min(3.,tick));
            float theta=.438+.0774*sin(.055*(f-10968.)+.218)+.03*ease0(-4.,8.,tick);
            float x=.128+.482*(1.-t);
            float y=.032*pivot+.159*x*x-.064*x;
            vec2 spot=vec2(.136,-.103)*ease0(11016.,10978.,f)+vec2(-.068,.135)*ease0(10992.,10959.,f);
            spot+=vec2(cos(theta)*x+sin(theta)*y,-sin(theta)*x+cos(theta)*y);
            vec3 r=spot.x*bx+spot.y*by+.91*bz;
            vec3 p=(loc-last)/24.;
            vec3 refracted=p+r*(mix(anchor.z,.126,t)-p.z)/r.z;
            pt=mix(pt,mix(anchor,refracted,ease0(.0,.654,t)),tension);
        }
    }
    float weight=(.0042+.0051*n)*(1.-.951*t);
    pt.xy+=weight*w*vec2(.43+.321*k,.96);
    vec3 q=pt*24.+last-loc;
    float depth=dot(bz,q);
    uv=st;
    gl_Position=vec4(1.02375*dot(bx,q),1.82*dot(by,q),depth-.11,depth);
}
