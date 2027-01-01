uniform sampler2D Gorge,Fjords;
uniform int station;
uniform float t;
float seam(float x){
    float a=(1080.*x-18.)/752.;
    return (106.-203.*a*a-62.*a+25.*a*a*a)/1080.;
}
float pen(float d,float w){
    float s=max(.0007,fwidth(d));
    return ss(w+s,w,abs(d));
}
float lamp(float z){return 1./(1.+z*z);}
vec4 toned(vec4 v,vec3 dye,float fill){
    v.rgb=mix(v.rgb,dye*v.a,fill);
    return v;
}
vec3 overcast(vec2 q){
    vec2 a=vec2(.476,.54)+rot(.10)*q*vec2(.425,.77);
    vec2 b=vec2(.35,.62)+rot(-.26)*q*vec2(.36,.82);
    vec3 clouds=texture(Stratum,ping(a)).rgb;
    vec3 high=texture(Stratum,ping(b)).rgb;
    return mix(clouds,high,.47*ss(.38,.88,lum(high)));
}
vec3 ravine(vec2 q,vec2 bg,out float matte){
    vec3 c=texture(Gorge,ping(bg*vec2(.486,.76)+vec2(.42,.52))).rgb;
    c=mix(blue,c,.73+.27*ss(.07,.98,lum(c)));
    vec2 uv1=vec2(q.x<0.?min(.48,.286+.751*(q.x+.663)):max(.52,.712+.721*(q.x-.698)),
                   .486+.73*q.y+.049*q.x);
    vec4 bank=plate(Banks,uv1);
    vec2 cloud=vec2(q.x*.49+.12,q.y-.24);
    c=mist(c,cloud,1,white);
    matte=bank.a;
    return over(c,bank);
}
vec3 embankment(vec2 q,vec2 bg,out float matte){
    float h=q.y-seam(q.x);
    vec2 city=vec2(.485+q.x*.49,.65+h*.994-.089*q.x*q.x);
    vec4 roof=plate(Spindle,city);
    vec4 tier=plate(Spindle,vec2(.54-bg.x*.46,.713+h*.841-.118*q.x*q.x));
    vec4 far=plate(Spindle,vec2(.28+bg.x*.33,.801+h*.866-.123*q.x*q.x));
    vec3 c=mix(vec3(.083,.39,.77),vec3(.998,.989,.94),ss(-.46,.016,bg.y+.07*bg.x));
    vec3 cirrus=overcast(bg);
    vec3 fj=texture(Fjords,ping(vec2(.486,.644)+bg*vec2(.46,.614))).rgb;
    c=mix(c,cirrus,ss(.022,.40,h));
    c=mix(c,fj,.84*ss(.32,.127,h)*ss(-.035,.035,h)*ss(.32,-.37,q.x));
    c=mix(c,fj,ss(.065,.35,h)*ss(.15,-.35,q.x)*.34);
    c=mist(c,vec2(bg.x*.42+.28,.8*bg.y+.13),0,white);
    c=over(c,toned(far,vec3(.42,.72,.92),.85));
    c=over(c,toned(tier,vec3(.32,.76,.96),.48));
    c=over(c,roof);
    matte=max(roof.a,max(.32*far.a,.57*tier.a));
    return c;
}
vec3 estuary(vec2 q,vec2 bg,out float matte){
    float h=q.y-seam(q.x);
    vec2 u=q/vec2(2.19,1.37)+vec2(.46,.513);
    u.y+=.055*q.x*q.x;
    vec3 coast=texture(Fjords,ping(u)).rgb;
    vec3 k=texture(Stratum,ping(u*vec2(7.,12.)+bg*.318)).rgb;
    vec3 back=texture(Fjords,ping(.438+bg*vec2(.29,.42)+vec2(-.127,.177))).rgb;
    vec3 c=mix(coast,back,.52*ss(.02,.31,h));
    c+=vec3(.22,.26,.23)*sq(k.r)*(.43+.31*sin(137.*h+k.g*13.))*ss(-.13,.066,q.y);
    c+=vec3(.09,.37,.49)*exp(-13.*abs(h))*(.35+.65*ss(.32,.85,k.g));
    c=mix(c,vec3(.72,.946,1.),.34*ss(.22,.01,abs(q.y-.11))*ss(.27,.95,k.r));
    matte=ss(.106,.024,abs(h+.06*sin(q.x*5.)+.032*k.r))*ss(.79,.42,abs(q.x));
    return c;
}
vec3 whitecap(vec2 q,vec2 bg,out float matte){
    vec2 h=vec2(.5+q.x*.206,.581+.449*q.y);
    vec3 sea=texture(Fjords,ping(h+vec2(.08,.166))).rgb;
    vec3 sky=overcast(bg*vec2(1.,.86)+vec2(-.15,.184));
    vec3 c=mix(sky,mix(ice,blue,.213),ss(-.39,.0,q.y));
    c=mix(c,sea*vec3(.56,.83,1.13),ss(-.047,.25,q.y+.043*q.x));
    c+=vec3(.42,.38,.27)*exp(-13.*length(q-vec2(-.167,.03)));
    vec2 surf=vec2(q.x<0.?min(.475,.341+.579*(q.x+.413)):max(.53,.657+.587*(q.x-.379)),
                     .343+.586*(q.y+.121*q.x));
    vec4 v=plate(Wakes,surf);
    c=mist(c,vec2(q.x*.596,q.y-.316),0,white);
    c=over(c,v);
    matte=v.a;
    return c;
}
vec3 repeater(vec2 q,vec2 bg,out float matte){
    vec2 w=vec2(.5+q.x*.52,.497+(q.y+.063)*.634);
    if(q.x>.08)w+=vec2(.024,-.085);else w+=vec2(-.043,.045);
    float x=q.x/.704;
    float d=q.y-seam(q.x);
    float flare=lamp(5.*(q.x+.229))*lamp(19.*(d+.027));
    vec3 c=mix(vec3(.04,.19,.55),mix(white,ice,.14),ss(-.58,.179,bg.y-.16*bg.x));
    c=mix(c,overcast(rot(.19)*bg),.91*ss(-.23,.154,bg.y+.19*bg.x));
    float arch=max(.0,1.-x*x);
    if(abs(x)<1.01){
        float lift=d+.109*arch+.021;
        float drop=abs(fract((x+.92)*8.12+.075*x*x)-.5);
        float susp=ss(.024,.005,drop)*ss(.0,.004,lift)*ss(.005,-.009,d);
        float wire=max(susp,pen(lift,.001));
        c=mix(c,night,.9*wire);
        c+=vec3(.65,.84,1.)*lamp((lift+.002)*76.)*lamp((q.x-.32)*7.);
    }
    c+=vec3(.28,.49,.68)*flare;
    vec4 tower=plate(Needles,w);
    matte=tower.a*ss(.932,.683,w.y);
    return over(c,tower);
}
vec3 cloudbreak(vec2 q,vec2 bg,out float matte){
    float e=q.y-seam(q.x);
    vec3 cx=overcast(rot(-.13)*bg+vec2(.232,.126));
    vec3 body=texture(Stratum,ping(vec2(.42,.55)+rot(.39)*bg*vec2(.35,.59))).rgb;
    vec3 c=mix(blue,vec3(.245,.795,1.),ss(.45,.01,e));
    c=mix(c,body,ss(.067,.44,e)*.76);
    vec3 vault=mix(cx,white,.153);
    float shade=ss(-.008,-.337,e);
    c=mix(c,vault,ss(.012,-.008,e));
    c=mix(c,vec3(.024,.193,.559),.43*shade);
    c+=vec3(.44,.25,.13)*lamp((e-.03)*38.)*lamp((q.x+.46)*5.);
    c=mist(c,vec2(q.x*.425-.029,q.y-.138),1,white);
    matte=ss(.29,.247,length(q*vec2(.82,1.)));
    return c;
}
vec3 transmitter(vec2 q,vec2 bg,out float matte){
    vec3 c=texture(Nebula,ping(.49+rot(-.12)*bg*vec2(.456,.78))).rgb+night*.76;
    float h=q.y-seam(q.x);
    float x=(q.x-.012)*1.428;
    float y=h+.308*(1.-x*x);
    float bowl=ss(.007,-.002,h)*ss(.0,.007,y);
    vec3 etch=texture(Perigee,ping(vec2(.48+x*.491,.18+q.y*2.08))).rgb;
    float slice=asin(clamp(x,-1.,1.))*3.53;
    float rib=abs(fract(slice+.5)-.5);
    vec3 enamel=mix(vec3(.031,.134,.403),vec3(.122,.458,.867),ss(.34,.93,lum(etch)));
    enamel=mix(enamel,ice,ss(.022,.003,rib)*.69);
    enamel+=vec3(.33,.42,.49)*max(lamp(y*144.),lamp((h+.045)*21.));
    c=mix(c,enamel,bowl);
    vec2 feed=vec2(-.116,-.177);
    for(int j=0;j<4;j++){
        float u=float[4](-.68,-.305,.291,.681)[j];
        vec2 arm=vec2(u,seam(u))-feed;
        float k=clamp(dot(q-feed,arm)/dot(arm,arm),0.,1.);
        float d=length(q-feed-arm*k);
        c=mix(c,night,ss(.008,.003,d));
        c=mix(c,mix(white,ice,.33*k),ss(.004,.0012,d));
    }
    vec4 satellite=plate(Sail,rot(.16)*(q-feed)/vec2(.622,.351)+vec2(.224,.718));
    c=over(c,satellite);
    matte=satellite.a;
    return c;
}
vec3 perigee(vec2 q,vec2 bg,out float matte){
    vec3 c=texture(Nebula,ping(.53+rot(.32)*bg*vec2(.492,.814))).rgb+night*.57;
    float h=q.y-seam(q.x);
    // Project longitude on the illuminated surface only. Never clamp a crater to a rim.
    float R=1.38;
    float k=q.x/R;
    float v=h/R+sqrt(max(.0,1.-k*k));
    float nz=sqrt(max(0.,1.-k*k-v*v));
    vec3 n=vec3(k,v,nz);
    vec2 map=vec2(.59+.441*k+.056*nz,.157+.622*v-.095*nz);
    vec3 p=texture(Perigee,ping(map+vec2(.04,.018)*bg)).rgb;
    float lit=ss(-.016,.53,dot(n,normalize(vec3(.74,1.,-.67))));
    vec3 moon=mix(vec3(.017,.057,.164)+p*vec3(.058,.118,.263),p*vec3(.86,1.,1.31),lit);
    moon=mix(moon,ice,.51*ss(.054,.0,abs(h)));
    c+=vec3(.086,.215,.47)*exp(-23.*abs(h));
    c=mix(c,moon,ss(.003,-.002,h));
    matte=ss(.014,-.009,h);
    return c;
}
vec3 place(int i,vec2 q,vec2 bg,out float a){
    if(i==0)return ravine(q,bg,a);
    if(i==1)return embankment(q,bg,a);
    if(i==2)return estuary(q,bg,a);
    if(i==3)return whitecap(q,bg,a);
    if(i==4)return repeater(q,bg,a);
    if(i==5)return cloudbreak(q,bg,a);
    if(i==6)return transmitter(q,bg,a);
    return perigee(q,bg,a);
}
vec2 aim(int i){
    return vec2[8](vec2(.669,-.216),vec2(-.477,.164),vec2(.388,.169),vec2(-.405,-.081),
            vec2(.597,-.352),vec2(-.321,-.185),vec2(.33,-.067),vec2(-.421,.261))[i];
}
float bridge(vec2 q, int i, float alpha, float lift){
    vec3 surface=texture(Stratum,ping(.43+q*vec2(.31,.63))).rgb;
    float r=length(q);
    float hh=seam(q.x);
    float mask;
    if(i==0)mask=ss(.394,.24,abs(q.x))*ss(.067,.012,q.y-hh);
    else if(i==1)mask=ss(.29,.09,abs(q.y-hh+.028*surface.r));
    else if(i==2)mask=ss(.18,.044,abs(q.y-.097+.077*q.x));
    else if(i==3)mask=ss(.19,.079,q.y);
    else if(i==4)mask=ss(.143,.112,r);
    else if(i==5)mask=ss(.213,.116,length(q+vec2(.033,.141)));
    else mask=ss(.137,.084,length(vec2(q.x,q.y*1.82)));
    float radius=lift*lift*1.81;
    if(i==0||i==1)r=length(q*vec2(.85,1.68))+.134*(surface.r-.5);
    if(i==2||i==3)r=length(q*vec2(.88,1.21))+.176*(surface.g-.55);
    if(i==5)r=length(q*vec2(1.22,.83))+.168*(surface.r-.6);
    vec2 h=normalize(aim(i));
    float wing=dot(q,h);
    float trail=i==4||i==6?r:abs(dot(q,vec2(-h.y,h.x)))*.58-.58*wing+.16*r;
    float grain=(surface.g-.62)*.61+.051*sin(13.*q.x+.18);
    float ink=ss(radius+.075,radius-.078,trail-grain)*ss(.06,.52,lift);
    float base=alpha;
    if(i==0)base=alpha*ss(.423,-.27,q.y-.41*q.x);
    if(i==1)base=max(alpha,mask*.87);
    if(i==2)base=alpha*ss(.87,.49,abs(q.x));
    if(i==3)base=alpha*ss(.51,.28,q.y);
    if(i==4||i==6)base=mask;
    float pre=base*ss(1.19,.823,r);
    return max(pre,ink);
}
vec3 handheld(float x){
    return vec3(.0018*sin(.3289*x)+.0039*sin(.0406*x)+.0012*sin(.763*x),
                .0035*cos(.152*x)+.003*cos(.0461*x)+.00071*cos(1.013*x),
                .0043*sin(.137*x)+.0031*cos(.2464*x)+.0023*sin(.054*x));
}
void main(){
    vec2 p=(uv-.5)*sz;
    int i=station;
    vec2 point=aim(i);
    float j=f-10250.;
    vec3 wob=handheld(j);
    float step1=ss(.44,1.028,t);
    float swing=ss(.425,.926,t);
    float dz=float[8](.192,.284,.224,.314,.284,.47,.618,.543)[i];
    float scale=pow(dz,step1);
    float tilt=swing*(1.-swing)*float[8](-.243,.29,-.34,-.35,.21,.27,-.22,-.29)[i];
    vec2 dir=rot(wob.z)*p+wob.xy;
    vec2 move=rot(tilt)*dir;
    vec2 front=point*swing+move*scale/(1.+.23*sin(PI*step1)*dot(point,p));
    vec2 far=point*.48*swing+move*mix(1.,scale,.48)+wob.xy*.68;
    float alpha;
    vec3 current=place(i,front,far,alpha);
    if(i==7){
        float z=ss(.39,1.,t);
        vec2 u=vec2(front.x,seam(front.x)+(dir.y-seam(dir.x))*(1.-.33*z));
        current=perigee(u,far,alpha);
    }else{
        vec2 q=(front-point)/dz;
        float body;
        vec2 bg=q+(.76-.76*step1)*point*.22+.64*wob.xy;
        vec3 next=place(i+1,q,bg,body);
        float mask=bridge(q,i,body,ss(.515,.914,t));
        if(i==0 && t<.86){
            // The upper arcades belong behind the right planted cliff.
            float shot=ss(.43,.815,t);
            vec2 ledge=vec2(max(.58,.739+.43*(q.x+.23)),.453+.53*(q.y-.085));
            vec4 footing=plate(Banks,ledge);
            footing=toned(footing,vec3(.678,.766,.91),.42);
            current=over(current,footing*ss(.94,.45,q.y)*ss(.71,.41,q.x)*ss(.72,.57,t));
            mask*=1.-(1.-shot)*alpha;
        }
        if(i==3){
            float foam=ss(-.45,-.15,q.y)*ss(1.1,.72,abs(q.x));
            vec3 plume=mist(current,vec2(q.x*.53,q.y-.34+.07*sin(q.x*7.)),1,white);
            current=mix(current,plume,foam*(1.-ss(.45,.72,t)));
        }
        current=mix(current,next,mask);
        if(i==3&&t<.8){
            vec2 flare=vec2((q.x-.582)*.49,(q.y-.35)*.78);
            vec3 veil=mist(current,flare,0,white);
            current=mix(current,veil,ss(.8,.48,t));
            vec4 splash=plate(Wakes,vec2(max(.508,.755+.172*(q.x-.67)),.243+.76*(q.y-.275)));
            current=over(current,splash*ss(1.11,.914,q.x)*ss(.631,.448,q.y)*ss(.788,.496,t));
        }
    }
    float grain=hash(floor(vec2(1280.,720.)*uv)+floor(f)*.73)-.5;
    vec3 glaze=mix(current,vec3(.982,.898,.819),.029)+.017*grain;
    pixel=vec4(glaze,1.);
}
