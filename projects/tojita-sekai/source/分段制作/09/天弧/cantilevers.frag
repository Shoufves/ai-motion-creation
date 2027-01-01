uniform float phase;
uniform int beat;
uniform sampler2D Fjords,Gorge;
// All forward crossings refer to the same bow: on a parapet its end pins are physical,
// at sea it cuts the reflection, in orbit it is the part of the lunar limb left in sunlight.
float yold(float x){
    float a=(x-978.)/752.;
    return 646.-203.*a*a-62.*a+25.*a*a*a;
}
vec4 inkbow(float u,float h,float v,float vein,float body,vec3 color,float turn){
    float x=u*815.+968.;
    float y=yold(x)+(h*833./max(v,.1));
    vec4 k=plate(Lid,vec2(x,y)/vec2(1920,1080));
    float mask=ss(1.07,.99,abs(u))*ss(-115.,-72.,y-yold(x));
    float a=ss(.31,.71,lum(k.rgb));
    vec3 c=mix(k.rgb,color*k.a,body*a);
    float shade=ss(.4,.62,lum(k.rgb))*ss(.032,.015,abs(h));
    c+=mix(rose,ice,turn)*k.a*.31*shade*ss(.45,.07,abs(u-.27+turn*.48));
    return vec4(c,k.a)*mask*mix(vein,1.,ss(.071,.022,abs(h)));
}
float smoothcut(float x){return ss(.003,-.003,x);}
vec3 porcelain(vec3 c,float u,float h,float w,float alpha){
    vec4 a=inkbow(u,h,w,.85,.19,ice,.23);
    return over(c,a*alpha);
}
float sel(float n){return fract(sin(n*9.247)*382.16);}
float tstep(float lo,float hi,float t){return clamp((t-lo)/(hi-lo),0.,1.);}
vec3 skybase(vec2 p,int n,float time){
    vec4 view=vec4[8](vec4(.21,.12,-.1,.12),vec4(-.16,.40,.56,.036),vec4(-.04,-.10,.12,.064),
             vec4(-.215,.04,-.57,.05),vec4(.15,.33,.26,.05),vec4(.32,.08,-.38,.05),
             vec4(-.29,.37,-.58,.16),vec4(-.17,.58,-.41,.12))[n];
    float u=ss(-.17,.99,time);
    view.x+=u*float[8](-.31,.36,-.05,.31,.24,-.31,.37,-.35)[n];
    view.y+=u*float[8](-.09,-.56,.23,.12,.14,.29,-.07,-.04)[n];
    vec3 a=skyfield(p,view,8.6+(.91*time+float(n))*1.48,.54);
    vec3 b=mix(white,vec3(.035,.38,.91),ss(.34,-.33,p.y+.15*p.x));
    if(n==0){
        vec2 q=rot(.045-.134*time)*p*(.858-.161*u)+vec2(.027*u,-.055*u);
        a=texture(Gorge,q/sz+.5).rgb;
        a=mix(blue,a,ss(.06,.99,lum(a))*.32+.68);
    }else if(n==1||n==3||n==4){
        vec2 q=rot(view.x)*p;
        vec2 sc=vec2(.398,.68);
        vec3 str=texture(Stratum,ping(sc*q+vec2(.41+.24*u,.49-.13*u))).rgb;
        if(n==1){
            a=mix(white,vec3(.09,.42,.86),ss(.40,-.43,q.y)*.91);
            a=mix(a,str,ss(.07,.48,q.y-.13*u)*.89);
            a=mist(a,vec2(q.x*.4+u*.54,.76*q.y+.10),0,white);
        }else if(n==3){
            vec3 surface=texture(Fjords,ping(q*vec2(.43,.36)+vec2(.4+.1*u,.8))).rgb;
            a=mix(vec3(.07,.23,.66),vec3(.34,.93,1.),ss(.37,-.13,q.y));
            vec3 overhead=texture(Stratum,ping(rot(.04-.13*time)*q*vec2(.55,.96)+vec2(.43,.573)+vec2(u*.077,-.174*u))).rgb;
            a=mix(a,mix(overhead*vec3(.44,.76,.97),white,.25),ss(.046,-.24,q.y)*.93);
            a=mix(a,surface*vec3(.37,.75,1.),ss(-.08,.4,q.y)*.71);
            a=mix(a,str,ss(-.195,-.41,q.y+.21*u));
            a+=vec3(.53,.42,.35)*exp(-14.*length(q-vec2(-.21,.08)));
        }else{
            a=mix(blue,white,ss(-.48,.36,q.y+.065));
            a=mix(a,str,.79*ss(-.18,.41,q.y+.08*u));
            a=mist(a,vec2(.39*q.x-u*.33,q.y-.08),0,white);
        }
    }
    if(n==5){
        vec2 q=rot(.18-.38*time)*p;
        vec3 air=texture(Stratum,ping(vec2(.63,.51)+q*vec2(.67,.868)+vec2(-.27,.07)*u)).rgb;
        a=mix(vec3(.05,.195,.612),vec3(.1,.65,.981),ss(.51,.04,q.y));
        a=mix(a,air,.67*ss(.23,.53,q.y+.21*u));
        a+=vec3(.11,.17,.22)*exp(-4.*length(p-vec2(-.58,.13)));
    }
    if(n==6||n==7){
        vec4 low=vec4(-.156+.093*u,.51+.14*u,-.59,.0);
        a=skyfield(p,low,16.+.25*u,.63);
    }
    if(n==6||n==7)a+=texture(Nebula,ping((rot(.5)*p)*vec2(.46,.91)+.5)).rgb*.35;
    return a;
}
float scaleInv(int i,float t){
    float age=max(0.,t);
    float hit=.994+(1.-ss(-.138,.115,t))*.134;
    if(i==7)return mix(hit,1.,ss(.092,.32,t))-.315*ss(.18,.68,t)+.278*ss(.69,1.02,t);
    float dist=hit-float[7](.228,.19,.381,.263,.212,.31,.24)[i]*age;
    if(i==3||i==0)dist-=.096;
    if(i==4)dist+=.02;
    float fall=ss(.439,1.21,t);
    if(i==2)return max(.076,dist-.628*ss(.48,1.13,t));
    if(i==6)return max(.059,dist-.806*ss(.41,1.12,t));
    return max(.044,dist-.822*fall);
}
vec2 localPlane(int i,vec2 p,float t,float sc,out float z){
    // Project across an off-axis vanishing point; hold one pin of the arc for the turn.
    vec2 pin=vec2[8](vec2(-.182,.334),vec2(.438,-.358),vec2(.517,.244),vec2(-.381,.184),
                     vec2(.45,-.239),vec2(.378,-.33),vec2(-.21,.152),vec2(.03,.24))[i];
    float roll=float[8](-.093,.167,-.263,.105,-.054,.28,-.33,.06)[i];
    float pull=ss(.26,1.19,t);
    float tilt=float[8](.13,-.18,.23,-.15,.055,-.25,.33,.07)[i];
    float lean=roll+pull*float[8](.082,-.236,-.175,-.345,.28,-.224,.14,-.18)[i];
    vec2 pos=vec2[8](vec2(.0,.015),vec2(.02,.048),vec2(.02,-.12),vec2(-.09,.045),
                      vec2(.025,.035),vec2(-.09,.00),vec2(-.07,-.055),vec2(.0,-.07))[i];
    vec2 r=rot(-lean)*p;
    float d=1.+tilt*r.x;
    z=sc/d;
    return (r*z+pin*(1.-sc)-pos);
}
vec3 bridge(vec3 b,vec2 q,float t){
    vec2 uvb=q/vec2(2.52,1.423)+vec2(.493,.434);
    float x=(uvb.x-.5)/.237;
    float dy=q.y-.156*(1.-x*x)-.006;
    float load=ss(-.125,.0,t);
    vec4 bridge=inkbow(x,dy,.865,.87,.49,vec3(.06,.25,.6),.4);
    vec3 shine=texture(Stratum,ping(uvb*2.77-.042*t)).rgb;
    float on=ss(-.02,.022,t);
    bridge.rgb*=mix(white,mix(white,shine,.64),.69*on);
    float fore=ss(-.63,-.18,x)*ss(.59,.25,x);
    float fil=ss(.002,0.,abs(dy+.033*fore))*fore;
    b=mix(b,ice,fil*load);
    vec4 a=plate(Banks,uvb);
    vec2 ca=vec2(.5+(uvb.x-.5)*1.49+(t-.12)*.09,.21+uvb.y*.78);
    vec4 remote=plate(Spindle,vec2(.5+(uvb.x-.5)*.82,.447+(uvb.y-.5)*.71+t*.14));
    b=mix(b,mix(remote.rgb,vec3(.56,.77,1.),.8),ss(.46,.55,uvb.y)*remote.a*.62*ss(.65,.2,abs(x)));
    b=mist(b,vec2((uvb.x-.55)*1.04,1.83*(uvb.y-.714)),1,white);
    b=mix(b,night,.33*ss(.074,.052,abs(dy-.019))*ss(.031,.048,dy)*ss(.93,.68,abs(x)));
    b=over(b,bridge*load);
    b=over(b,a);
    return b;
}
vec3 city(vec3 b,vec2 q,float t,float z){
    float x=q.x/1.27;
    float y=.097-.244*x*x;
    vec2 city=vec2(.5+x*.404,.659+(q.y-y)*.97-.059*sq(x*.808));
    float h=q.y-y;
    vec2 skyline=vec2(city.x,max(city.y,0.));
    vec4 a=plate(Spindle,skyline);
    vec4 tier=plate(Spindle,vec2(.56-(skyline.x-.5)*.82-.084*t,.714+(skyline.y-.576)*1.07));
    vec4 tier2=plate(Spindle,vec2(.54+(skyline.x-.5)*.72-.13*t,.703+(skyline.y-.567)*.712));
    tier2.rgb=tier2.a*vec3(.39,.8,.99);
    tier.rgb=mix(tier.rgb,ice*tier.a,.47);
    b=over(b,tier2*.72);
    b=over(b,tier*.89);
    b=over(b,a);
    b=over(b,inkbow(x,h,1.09,.94,.18,ice,.51));
    return b;
}
vec3 shoal(vec3 b,vec2 q,float t){
    float u=q.x/.982;
    float h=q.y-.164*(1.-u*u);
    float l=.0026*sin(q.x*11.+f*.33);
    vec2 m=q/vec2(2.91,1.7)+vec2(.5,.56);
    vec3 shore=texture(Fjords,ping(m+vec2(.023*t,-.053*t))).rgb;
    float mask=ss(.06,.22,lum(shore));
    b=shore;
    float r=texture(Stratum,ping(m*12.+vec2(t*.08,.25))).r;
    b+=vec3(.08,.125,.091)*sq(r)*(.38+.61*sq(sin(143.*q.y+r*7.)));
    float below=-h-.036;
    b+=vec3(.24,.64,.77)*ss(.16,0.,abs(h))*(.33+ss(.45,.96,r)*.65);
    vec4 k=inkbow(u,h+l,.94,.57,.29,ice,.81);
    k.rgb=mix(k.rgb,k.a*(shore+ice)*.56,ss(.0,.112,h)*.52);
    k*=1.-ss(.62,.76,lum(shore))*ss(-.17,.21,q.x);
    b=over(b,k);
    return b;
}
vec3 crest(vec3 b,vec2 q,float t){
    float h=ss(-.2,.82,t);
    vec2 fl=vec2(q.x*sign(q.x),q.y);
    vec2 s=q/vec2(2.97,1.56)+vec2(.5,.279);
    s.x+=.007*t*sin(21.*s.y);
    s.y+=.01*t*cos(19.*s.x);
    float x=(s.x-.5)/.201;
    float a=q.y-.189*(1.-x*x)-.016;
    vec4 edge=inkbow(x,a,.65,.86,.57,vec3(.046,.30,.62),.47);
    vec3 shine=texture(Stratum,ping(s*vec2(2.6,5.3)+vec2(.19*t,0.))).rgb;
    float crest=ss(.044,.012,abs(a+.007*(shine.g-.3)));
    b+=vec3(.24,.46,.56)*crest*(1.-h*.48)*shine.g;
    edge.rgb=mix(edge.rgb,white*edge.a,.46*ss(.14,.77,shine.g));
    b=over(b,edge);
    b=mist(b,vec2(q.x*.62+.137,t*.29-1.55*a+.24),1,white);
    vec4 v=plate(Wakes,s);
    b=over(b,v);
    return b;
}
vec3 relay(vec3 b,vec2 q,float t){
    vec2 m=q/vec2(2.35,1.56)+vec2(.485,.39);
    if(m.x>.5)m.x+=.105;
    else m.x-=.095;
    float x=(q.x+.026)/.619;
    float d=q.y-.193*(1.-x*x)+.222*x+.012;
    float w=1.-x*x;
    float light=ss(.4,.25,abs(x+1.-2.1*t));
    vec2 u=m;
    if(abs(x)<1.15){
        float cables=abs(d+.091*w+.011);
        float glint=abs(d+.102*w+.015);
        float drop=abs(fract((x+.92)*8.12+.075*x*x)-.5);
        float susp=ss(.016,.004,drop)*ss(-.091*w-.014,-.091*w+.001,d)*ss(.019,-.01,d);
        float wire=max(susp,max(ss(.004,.001,cables),ss(.002,.0007,glint)));
        b=mix(b,mix(night,white,light),wire*.97);
        b+=ice*.37*exp(-47.*cables)*light;
    }
    b=over(b,inkbow(x,d,.70,.94,.28,vec3(.8,.94,1.),.13));
    vec4 a=plate(Needles,u);
    return over(b,a);
}
vec3 solar(vec3 b,vec2 q,float t){
    q+=vec2(.0,.02);
    float a=q.x/.688,r=length(q+vec2(.0,.583));
    float y=q.y+.583-sqrt(max(0.,.784*.784-q.x*q.x));
    float glare=ss(.2,.0,abs(r-.784));
    vec3 gold=mix(vec3(1.,.66,.68),white,.72);
    b=mix(b,gold,.71*glare);
    vec3 cloud=texture(Stratum,ping(q*vec2(.57,1.8)+vec2(.479,.62+t*.17))).rgb;
    b=mix(b,mix(white,cloud,.28),smoothcut(r-.784));
    b=over(b,inkbow(a,y,.92,.83,.82,blue,.68));
    vec2 u=q*vec2(.45,1.6)+vec2(t*.29,-.179);
    b=mist(b,u,1,white);
    return b;
}
vec3 orbital(vec3 b,vec2 q,float t,float z){
    float a=q.x/.568;
    float h=q.y-.283*(1.-a*a);
    vec2 feed=vec2(-.026,-.228);
    float face=ss(.003,-.002,h)*ss(-.078+.346*a*a,-.073+.346*a*a,q.y);
    vec3 foil=texture(Perigee,ping(vec2(.335+.389*a,q.y*2.9+.18))).rgb;
    float facet=asin(clamp(a*.95,-.99,.99))*2.7;
    float fracture=abs(fract(facet+.5)-.5);
    vec3 sheath=mix(blue,vec3(.14,.79,.98),ss(.17,.87,lum(foil))*.76+.14*sin(facet*4.));
    vec3 sense=mix(sheath,white,.82*ss(.017,.004,fracture));
    float cone=q.y+.078-.346*a*a;
    sense=mix(sense,white,.8*ss(.009,.001,abs(cone)));
    sense=mix(sense,white,ss(.0,.027,h+.06)*.7);
    b=mix(b,sense,face);
    for(int j=0;j<4;j++){
        float u=float[4](-.93,-.46,.49,.88)[j];
        vec2 arm=vec2(u*.568,.271*(1.-u*u))-feed;
        float m=clamp(dot(q-feed,arm)/dot(arm,arm),0.,1.);
        float v=length(q-feed-arm*m);
        b=mix(b,night,ss(.009,.005,v));
        b=mix(b,mix(white,ice,m),ss(.005,.0017,v));
    }
    vec2 anchor=vec2(.296,.612);
    vec2 c=rot(.28)*(q-feed)/vec2(.89,.501);
    b=over(b,plate(Sail,c+anchor));
    b=over(b,inkbow(a,h,.85,.84,.36,ice,.59));
    return b;
}
vec3 lunar(vec3 b,vec2 q,float t){
    float x=q.x,rad=.881;
    vec2 o=q+vec2(0.,.64);
    float d=length(o);
    float zz=sqrt(max(0.,sq(rad)-d*d));
    vec3 n=vec3(o,zz)/rad;
    float v=dot(n,normalize(vec3(.57,.92,-.37)));
    vec2 sap=vec2(atan(n.x,max(.001,n.z)),asin(n.y))*.307+vec2(.49+t*.09,.27);
    vec3 p=texture(Perigee,sap).rgb;
    vec3 moon=mix(vec3(.02,.045,.19)+p*vec3(.065,.104,.24),p*vec3(.93,1.04,1.24),ss(-.014,.43,v));
    moon=mix(moon,ice,.46*ss(.044,.0,abs(d-rad)));
    b+=vec3(.08,.24,.47)*exp(-36.*abs(d-rad));
    b=mix(b,moon,smoothcut(d-rad));
    float edge=q.y+.64-sqrt(max(0.,rad*rad-x*x));
    vec4 cord=inkbow(x/.723,edge,1.18,1.,.04,white,.9);
    return over(b,cord);
}
vec3 station(vec3 b,vec2 p,int i,float t){
    float z;
    vec2 q=localPlane(i,p,t,scaleInv(i,t),z);
    if(i==0)return bridge(b,q,t);
    if(i==1)return city(b,q,t,z);
    if(i==2)return shoal(b,q,t);
    if(i==3)return crest(b,q,t);
    if(i==4)return relay(b,q,t);
    if(i==5)return solar(b,q,t);
    if(i==6)return orbital(b,q,t,z);
    // The lower tangent of the moon bows onto the exact seam from the end of 08.
    // Keep the lunar engraving moving until the very last beat.
    float turn=ss(.59,1.015,t);
    float m=ss(.5,.95,t);
    float x0=(uv.x*1920.-968.)/815.;
    float d0=(uv.y*1080.-yold(uv.x*1920.))/833.;
    float eh=q.y+.64-sqrt(max(.0001,.881*.881-q.x*q.x));
    float gap=mix(eh,d0,turn);
    float k=mix(q.x/.723,x0,turn);
    vec2 pivot=vec2(.723*k,sqrt(max(.00001,.881*.881-.723*.723*k*k)));
    vec2 v=pivot+vec2(0.,gap);
    float len=length(v);
    vec3 N=vec3(v,sqrt(max(0.,.881*.881-len*len)))/.881;
    vec2 cloud=vec2(atan(N.x,max(.001,N.z)),asin(clamp(N.y,-1.,1.)))*.307+vec2(.49+t*.128+.16*m,.27-.09*m);
    vec3 stone=texture(Perigee,cloud).rgb;
    float lit=dot(N,normalize(vec3(.55,.97,-.37)));
    vec3 col=mix(night+stone*vec3(.1,.18,.33),stone*vec3(.87,1.,1.22),ss(-.01,.44,lit));
    col=mix(col,mix(ice,white,.43),.77*ss(.028,.0,abs(gap)));
    b+=vec3(.13,.23,.51)*exp(-32.*abs(gap));
    b=mix(b,col,smoothcut(gap)*ss(1.236,1.212,abs(k)));
    float xL=k*815.+968.;
    vec4 lash=plate(Lid,vec2(xL,yold(xL)+gap*mix(694.,833.,turn))/vec2(1920.,1080.));
    return over(b,lash);
}
void main(){
    vec2 p=(uv-.5)*sz;
    int i=beat;
    float t=phase;
    int a=max(i-1,0);
    vec3 b=skybase(p,i,t);
    b=station(b,p,i,t);
    // A passing lip exposes the next picture, without leaving a blended double horizon.
    if(t<.087&&i>0){
        float x=float[8](0.,.73,-.5,-.42,.46,-.78,.26,.63)[i];
        float r=dot(p,vec2(x,-.93));
        float gate=ss(-.015,.014,t+.080*r+.035);
        if(gate<.999){
            vec3 old=skybase(p,a,t+1.);
            if(a!=2)old=station(old,p,a,t+1.);
            else old=shoal(old,vec2(p.x*.19+.506,p.y*.22+.306),1.);
            b=mix(old,b,gate);
        }
    }
    if(i==0&&t<.32)b=flight(b,p,8.6-t*2.59,-.18,.21);
    pixel=vec4(paper(b),1.);
}
