float exposure(vec2 p){
    vec2 q=rot(-cam.x)*p;
    float ha=acos(1./(1.039+cam.w)),dip=ha-atan(cam.y/.875);
    return dot(normalize(vec3(q,.875)),vec3(0.,cos(dip),sin(dip)))-sin(ha);
}
vec3 words(vec3 c,vec2 p){
    float t=f-10110.;
    vec4 a=texture(LastDe,uv);
    float cut=ss(22.,17.,t-1.8*p.x);
    if(t<26.){
        vec3 ink=mix(night,white,ss(9.,11.,t+.6*p.x)*ss(.2,-.01,p.y));
        c=over(c,mix(a,recolor(a,ink),ss(5.,9.,t))*cut);
    }
    float op=ss(138.,126.,t+5.*p.x);
    if(t<19.||op<=.0)return c;
    float k=ss(20.,45.,t);
    vec2 u=p;
    float alpha=0.;
    for(int i=0;i<6;i++){
        float x=float(i),start=float[6](20.,29.,43.,60.,84.,99.)[i];
        vec2 pos=vec2[6](vec2(-.686,-.255),vec2(-.614,-.255),vec2(-.685,-.132),vec2(-.536,-.132),vec2(-.666,.004),vec2(-.565,.023))[i];
        float w=float[6](.079,.079,.168,.164,.084,.14)[i];
        float h=ss(start-.4,start+5.,t);
        float mask=ss(-.5,-.33,h*1.5-(u.y-pos.y+(u.x-pos.x)*.34)/w-.38);
        alpha+=glyph(u,i,pos,w)*mask*step(.001,h);
    }
    float m=ss(-.072,-.049,exposure(p));
    float wind=ss(.73,.94,lum(c))*ss(.098,-.14,exposure(p));
    m=max(m,wind);
    if(t>116.)op*=ss(134.,128.,t);
    c=mix(c,mix(white,night,m),clamp(alpha*op,0.,1.));
    return c;
}
vec3 slip(vec3 c,vec2 p,float t){
    float age=air.x;
    vec2 q=rot(-cam.x)*p;
    for(int i=0;i<3;i++){
        float j=float(i);
        float z=age-(j==0?.33:(j==1?2.8:5.65));
        if(z<.055)continue;
        float s=j==1?-1.:1.;
        vec2 local=rot(.15*s)*(q*z-vec2(s*.49,.196+.061*z));
        c=mist(c,vec2(local.x*(i==1?.47:-.33),local.y*.97),i%2,vec3(.97,.985,1.));
    }
    return c;
}
vec4 lid(vec2 p,float age){
    vec2 q=rot(-pivot.w)*(p-pivot.xy)/pivot.z;
    float a=1.-yaw*q.x*.87;
    if(a<.1)return vec4(0.);
    q=q/a;
    float bend=ss(1.,3.8,age);
    float u=(q.x-.017)/.695;
    q.y-=bend*(.043-.096*u*u)-.006*air.y*ss(.25,1.3,f-10110.)*max(.0,1.-u*u);
    vec4 eye=plate(Lid,q/sz+.5);
    float j=ss(-.065,-.058,exposure(p))*ss(.6,1.5,age);
    vec3 ink=mix(night,blue,.27+.24*sin(29.*q.x+age));
    ink+=texture(Nebula,vec2(q.x*.54+.5,q.y*3.+.52)).rgb*.58;
    return mix(eye,recolor(eye,ink),j*ss(.38,.87,lum(eye.rgb)));
}
vec3 grow(vec3 c,vec2 p,float t){
    float g=ss(3.,29.,t),op=1.-ss(28.,34.,t);
    if(op<=0.)return c;
    float press=air.y*(1.-ss(4.,6.,t));
    vec3 old=texture(Loam,uv).rgb;
    float ink=ss(.53,.95,lum(old));
    float r=abs(dot(p,normalize(vec2(.41,1.)))-.057)+p.x*.065+.09*ink;
    float el=ss(3.9,18.,t);
    c=mix(old,c,ss(-.035,.09,el*1.48-r));
    for(int i=0;i<2;i++){
        float s=i==0?1.:-1.;
        vec2 l=vec2(-.5*s,.41*s);
        vec2 q=(p-l)/(1.+.8*g)+l-g*vec2(-.6,.67)*s;
        vec4 coast=plate(Coves,q/sz+.5);
        coast*=ss(-.04,.04,s*(-q.x*.55+q.y));
        c=over(c,coast*op);
    }
    for(int i=0;i<2;i++){
        float s=i==0?1.:-1.;
        float a=ss(4.,22.,t+.7*s);
        vec2 q=(p-vec2(-.42,.35)*s)/(1.+1.8*a)+vec2(-.42,.35)*s-a*vec2(-.34,.63)*s;
        vec4 branch=plate(Bloom,q/sz+.5);
        branch*=ss(-.03,.03,s*q.y);
        c=over(c,branch*op);
    }
    return c;
}
void main(){
    vec2 p=(uv-.5)*sz;
    float t=f-10110.;
    vec3 c=skyfield(p,cam,air.x,1.);
    c=slip(c,p,t);
    c=grow(c,p,t);
    vec4 eye=lid(p,air.x);
    float z=air.x;
    for(int k=0;k<2;k++){
        float side=k==0?1.:-1.;
        float d=z-(k==0?2.32:5.12);
        if(d<.025)continue;
        vec2 loc=vec2(.18*sin(air.w*.05),.055);
        vec2 offset=vec2(.39,-.135)*side;
        vec2 q=rot(-cam.x*.68)*((p-loc)*d-offset);
        vec3 behind=mist(c,q*vec2(.59*side,1.12),k,vec3(.85,.962,.998));
        c=mix(c,behind,ss(.7,1.1,d));
    }

    for(int k=0;k<3;k++){
        float d=z-float[3](1.25,3.27,5.31)[k];
        if(d<.04)continue;
        vec2 loc=pivot.xy+vec2(.0,.048);
        vec2 wind=rot(.31*d-.24)*vec2(k==1?.39:(k==2?.17:-.18),k==0?.27:-.12);
        vec2 q=((p-loc)*d-wind)/float[3](.16,.29,.22)[k];
        vec4 leaf=spinning(q,1.1-.33*d,d*1.34,k==2?0:k+2);
        float cross=ss(1.42,1.84,d);
        c=over(c,leaf*cross);
    }
    c=over(c,eye);
    for(int k=0;k<3;k++){
        float d=z-float[3](1.25,3.27,5.31)[k];
        if(d<.04)continue;
        vec2 loc=pivot.xy+vec2(.0,.048);
        vec2 wind=rot(.31*d-.24)*vec2(k==1?.39:(k==2?.17:-.18),k==0?.27:-.12);
        vec2 q=((p-loc)*d-wind)/float[3](.16,.29,.22)[k];
        vec4 leaf=spinning(q,1.1-.33*d,d*1.34,k==2?0:k+2);
        c=over(c,leaf*(1.-ss(1.42,1.84,d)));
    }
    for(int k=0;k<2;k++){
        float side=k==0?1.:-1.;
        float d=z-(k==0?2.32:5.12);
        if(d<.025)continue;
        vec2 loc=vec2(.18*sin(air.w*.05),.055);
        vec2 offset=vec2(.39,-.135)*side;
        vec2 q=rot(-cam.x*.68)*((p-loc)*d-offset);
        c=mix(c,mist(c,q*vec2(.59*side,1.12),k,vec3(.85,.962,.998)),1.-ss(.7,1.1,d));
    }
    c=flight(c,p,air.x,sin(air.w*.044),cam.x);
    c=words(c,p);
    pixel=vec4(paper(c),1.);
}
