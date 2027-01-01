uniform sampler2D Fjords;
vec3 cobalt=vec3(.022,.104,.427);
float tangent(vec2 p){
    vec2 q=rot(-cam.x)*p;
    float ha=acos(1./(1.039+cam.w)),dip=ha-atan(cam.y/.875);
    return dot(normalize(vec3(q,.875)),vec3(0.,cos(dip),sin(dip)))-sin(ha);
}
vec3 ingress(vec3 c,vec2 p){
    float t=f-10110.;
    if(t>19.)return c;
    float g=ss(.0,2.22,air.x);
    vec3 b=texture(Loam,uv).rgb;
    float ink=ss(.53,.95,lum(b));
    float r=abs(dot(p,normalize(vec2(.41,1.)))-.057)+p.x*.065+.09*ink;
    float el=ss(.0,1.45,air.x);
    float pressure=ss(-.25,.0,t)*ss(6.,1.,t);
    c=mix(b,c,ss(.0,.09,el*1.55-r));
    c+=vec3(.11,.25,.29)*pressure*exp(-15.*abs(r-.05));
    for(int i=0;i<2;i++){
        float s=i==0?1.:-1.;
        vec2 l=vec2(-.5*s,.41*s);
        vec2 q=(p-l)/(1.+.82*g)+l-g*vec2(-.8,.78)*s;
        vec4 coast=plate(Coves,q/sz+.5);
        coast*=ss(-.05,.05,s*(-q.x*.55+q.y));
        c=over(c,coast*(1.-ss(1.6,2.2,air.x)));
    }
    for(int i=0;i<2;i++){
        float s=i==0?1.:-1.;
        float a=ss(.01,1.66,air.x);
        vec2 q=(p-vec2(-.42,.35)*s)/(1.+1.32*a)+vec2(-.42,.35)*s-a*vec2(-.48,.84)*s;
        vec4 branch=plate(Bloom,q/sz+.5);
        branch*=ss(-.03,.03,s*q.y);
        c=over(c,branch*(1.-ss(.91,1.48,air.x)));
    }
    return c;
}
vec3 fixedeye(vec3 c, vec2 p,float weight){
    vec4 eye=texture(Lid,uv);
    float e=ss(-.045,-.007,tangent(p));
    float l=ss(.35,.88,lum(eye.rgb));
    vec3 back=mix(cobalt,night,.57+.4*sin(10.*p.y+12.*p.x));
    back+=.47*texture(Nebula,ping(vec2(.5+.56*p.x,.53+2.6*p.y))).rgb;
    vec3 shade=mix(eye.rgb,back*eye.a,e*l*weight);
    shade=mix(shade,mix(white,ice,l)*eye.a,.26*(1.-e)*(1.-l)*weight);
    return over(c,vec4(shade,eye.a));
}
vec3 band(vec3 c,vec2 p,float d){
    // Sheared leaf of the old poster, now tangential to the sphere. Two successive reliefs.
    for(int i=0;i<2;i++){
        float z=d-(i==0?3.44:9.55);
        if(z<.0||z>4.34)continue;
        float s=i==0?-1.:1.;
        vec2 q=rot(-cam.x*.61-.43*s)*p;
        float u=q.x-.053;
        float v=q.y*s+.06-.174*u*u;
        float h=(v*(.38+z)-.323+.221*z);
        float t=u*(.32+z)+.27*z*s;
        vec2 wood=vec2(.47+.379*t,.56+.9*h);
        vec3 a=texture(Fjords,ping(wood)).rgb;
        float rough=.049*(lum(a)-.5);
        float lo=.178+.074*cos(4.2*t)+rough;
        float cover=ss(lo,lo-.012,abs(h-.025*t)) *ss(3.9,2.,z);
        float fill=ss(.297,.54,lum(a));
        vec3 print=mix(blue,vec3(.87,.97,1.),fill);
        print=mix(print,rose,ss(.565,.79,a.r-a.g+.4)*.68);
        print=mix(print,ice,ss(.32,.51,a.b-a.r)*.89);
        float echo=abs(h-.025*t);
        float st=ss(.004,.001,abs(echo-.253))+.74*ss(.003,.001,abs(echo-.269));
        float rr=ss(.12,.32,z)*ss(3.32,2.,z);
        if(i==1){
            rr*=ss(10235.,10210.,f);
            mat2 tilt=rot(.28*s);
            vec2 city=tilt*vec2(t,h);
            vec4 garden=plate(Spindle,vec2(.5+.255*city.x,.644+city.y*.59-.03*city.x*city.x));
            garden.rgb=mix(garden.rgb,blue*garden.a,.23);
            vec4 roof=plate(Spindle,vec2(.5+.15*city.x,.706+city.y*.67-.028*city.x*city.x));
            c=over(c,recolor(roof,white)*rr*.36*ss(1.55,.66,abs(q.x)));
            c=over(c,garden*rr*ss(1.62,1.38,abs(city.x)));
            continue;
        }
        vec3 neg=mix(mix(white,blue,ss(.15,.82,lum(c))),print,.64);
        c=mix(c,neg,cover*rr);
        c=mix(c,mix(ice,rose,ss(-.36,.81,t)),st*rr);
    }
    return c;
}
vec3 outriders(vec3 c,vec2 p,float d,bool front){
    vec2 center=.29*vec2(sin(.89*d),.6*cos(.61*d));
    for(int j=0;j<7;j++){
        float a=float(j);
        float z=d-float[7](1.79,2.89,4.74,7.06,8.94,10.78,12.4)[j];
        if(z<.003||z>5.)continue;
        float s=j%2==0?1.:-1.;
        vec2 q=rot(-cam.x*.64+.08*a-.21)*(p-center*.48);
        vec2 start=vec2(.21*s+.081*sin(a),.28*sin(a*3.91+.6));
        vec2 t=rot(j==6?1.02:(.15*s-a*.19))*(q*z-start);
        float k=(j==6?.56:1.)*(front?1.-ss(.7,1.03,z):ss(.7,1.03,z))*ss(4.77,2.72,z)*ss(.02,.19,z);
        if(j==1||j==3||j==6){
            vec3 m=mist(c,t*vec2(.56*s,j==6?1.86:.97),j%2,mix(white,ice,.18));
            c=mix(c,m,k);
        }else{
            int id=j==4?0:(j%3+1);
            vec4 h=spinning(t/(.31+.067*cos(a*4.1)),.9*a+z*(-.68+s*.1),a*.23+z*1.45,id);
            c=over(c,h*k);
        }
    }
    return c;
}
vec3 verse(vec3 c,vec2 p,float d){
    float t=f-10110.;
    if(t<22.){
        vec4 a=texture(LastDe,uv);
        float fade=ss(20.,15.,t-1.3*p.x);
        float e=ss(.267,.455,lum(c));
        vec3 ink=mix(white,night,e);
        c=over(c,mix(a,recolor(a,ink),ss(3.,7.,t))*fade);
    }
    if(t<18.)return c;
    float alpha=0.;
    for(int i=0;i<6;i++){
        float start=float[6](19.,27.,41.,58.,83.,94.)[i];
        vec2 pos=vec2[6](vec2(-.74,-.39),vec2(-.678,-.39),vec2(-.702,-.28),vec2(-.558,-.271),vec2(-.424,-.25),vec2(-.323,-.25))[i];
        float w=float[6](.068,.068,.153,.16,.075,.125)[i];
        float h=ss(start-1.,start+4.,t);
        float mask=ss(-.04,.06,h-(p.y-pos.y+(p.x-pos.x)*.24)/w-.42);
        alpha+=glyph(p,i,pos,w)*mask*step(.001,h)*ss(131.,125.,t-4.*p.x);
    }
    float e=ss(-.029,-.007,tangent(p));
    e=mix(e,1.,ss(10174.3,10175.,f)*ss(10185.,10183.,f));
    if(p.y<-.352&&t<89.)e=ss(.365,.51,lum(c));
    e=max(e,ss(.56,.73,lum(c)));
    vec3 ink=mix(white,night,e);
    return mix(c,ink,clamp(alpha,0.,1.));
}
void main(){
    vec2 p=(uv-.5)*sz;
    float d=air.x;
    vec3 c=skyfield(p,cam,d*.54,1.);
    float q=tangent(p);
    vec2 r=rot(-cam.x)*p;
    float u=ss(5.55,8.30,d);
    vec2 fuv=vec2(.51+.31*r.x +.043*d,.41+1.04*q);
    vec3 land=texture(Fjords,ping(fuv)).rgb;
    c=mix(c,mix(land,blue,.23),u*ss(.006,.054,q)*.69);
    float hold=ss(10174.3,10175.,f)*ss(10185.,10183.,f);
    if(hold>.0){
        float limit=.05+.076*ss(10179.36,10180.02,f);
        vec3 v=mix(night,vec3(.86,.98,1.),ss(.51,.64,lum(c)));
        c=mix(c,v,ss(limit+.002,limit,q)*ss(-.21,-.013,q)*hold*.82);
        c=mix(c,rose,ss(.003,.0,abs(limit-q))*hold*ss(.32,.016,abs(r.y)));
    }
    c=band(c,p,d);
    c=flight(c,p,d,sin(d*.52),cam.x*.57);
    c=outriders(c,p,d,false);
    c=ingress(c,p);
    c=fixedeye(c,p,ss(2.,9.,f-10110.));
    c=outriders(c,p,d,true);
    c=verse(c,p,d);
    pixel=vec4(paper(c),1.);
}
