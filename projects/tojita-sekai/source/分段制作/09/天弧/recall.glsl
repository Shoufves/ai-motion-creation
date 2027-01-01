uniform sampler2D Gorge,Fjords,Seracs;
float since(int i){
    return f-float[8](10250.,10268.,10285.,10303.,10321.,10338.,10356.,10373.)[i];
}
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
    vec2 cloud=vec2(q.x*.49+.167-.019*since(0),q.y-.199-.004*since(0));
    c=mist(c,cloud,1,white);
    matte=bank.a;
    c=over(c,bank);
    float wind=.032*since(0);
    return mist(c,vec2(.54*q.x+wind-.26,q.y-.065-.081*q.x-.25*wind),0,china);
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
    float dusk=q.y-.298*q.x+.067*sin(12.*q.x)-.037*since(1);
    float walk=ss(.104,.034,abs(dusk+.194));
    roof.rgb*=mix(1.,.63,walk);
    roof.rgb+=roof.a*vec3(.64,.511,.313)*ss(.025,.005,abs(dusk+.303));
    c=over(c,roof);
    matte=max(roof.a,max(.32*far.a,.57*tier.a));
    return c;
}
vec3 estuary(vec2 q,vec2 bg,out float matte){
    float h=q.y-seam(q.x);
    vec2 u=q/vec2(2.19,1.37)+vec2(.46,.513);
    u.y+=.055*q.x*q.x;
    vec3 coast=texture(Fjords,ping(u)).rgb;
    vec3 k=texture(Stratum,ping(u*vec2(7.,12.)+bg*.318+vec2(-.017,.016)*since(2))).rgb;
    vec3 back=texture(Fjords,ping(.438+bg*vec2(.29,.42)+vec2(-.127,.177))).rgb;
    vec3 c=mix(coast,back,.52*ss(.02,.31,h));
    c+=vec3(.22,.26,.23)*sq(k.r)*(.43+.31*sin(137.*h+k.g*13.))*ss(-.13,.066,q.y);
    c+=vec3(.09,.37,.49)*exp(-13.*abs(h))*(.35+.65*ss(.32,.85,k.g));
    c=mix(c,vec3(.72,.946,1.),.34*ss(.22,.01,abs(q.y-.11))*ss(.27,.95,k.r));
    matte=ss(.106,.024,abs(h+.06*sin(q.x*5.)+.032*k.r))*ss(.79,.42,abs(q.x));
    float shallows=ss(.48,.23,coast.r)*ss(-.13,.05,h);
    float sun=ss(.219,.028,abs(h+.21*q.x-.023*since(2)+.06*k.r));
    c=mix(c,china,sun*shallows*ss(.69,.86,k.b)*.92);
    return c;
}
vec4 scarp(vec2 q){
    float x=q.x<0.?min(.405,.293+.453*(q.x+.541)):max(.614,.715+.515*(q.x-.516));
    vec2 loc=vec2(x,.545+.766*q.y-.049*abs(q.x)+.026*ss(-.31,-.681,q.x));
    return plate(Seracs,loc);
}
vec3 frost(vec2 q,vec2 bg,out float matte){
    float dt=since(3);
    vec3 high=overcast(rot(-.25)*bg+vec2(.19+.003*dt,.115));
    float cut=q.y+.015+.083*q.x;
    vec3 c=mix(lapis,mix(china,high,.83),ss(-.39,-.03,cut));
    c=mix(c,vec3(.015,.067,.273),ss(.017,.267,cut));
    vec4 wall=scarp(q);
    float reflection=ss(.046,.002,abs(q.x-.62*q.y+.355-dt*.032));
    wall.rgb+=wall.a*reflection*vec3(.301,.379,.476);
    matte=wall.a;
    c=over(c,wall);
    c=mist(c,vec2(.59*q.x+.12+.018*dt,.9*q.y-.259),1,ice);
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
    float wind=since(4);
    float freeTip=w.x>.5?ss(.841,.968,w.x):ss(.116,.207,w.x);
    float pennant=w.x>.5?ss(.337,.265,w.y):ss(.607,.521,w.y);
    w.y+=.049*sin(29.*w.x-.69*wind)*freeTip*pennant;
    w.x+=.024*cos(w.y*9.+.43*wind)*freeTip*pennant;
    vec4 tower=plate(Needles,w);
    matte=tower.a*ss(.932,.683,w.y);
    return over(c,tower);
}
vec3 cloudbreak(vec2 q,vec2 bg,out float matte){
    float e=q.y-seam(q.x);
    vec3 cx=overcast(rot(-.13-.009*since(5))*bg+vec2(.232-.015*since(5),.126));
    vec3 body=texture(Stratum,ping(vec2(.42,.55)+rot(.39)*bg*vec2(.35,.59))).rgb;
    vec3 c=mix(blue,vec3(.245,.795,1.),ss(.45,.01,e));
    c=mix(c,body,ss(.067,.44,e)*.76);
    vec3 vault=mix(cx,white,.153);
    float shade=ss(-.008,-.337,e);
    c=mix(c,vault,ss(.012,-.008,e));
    c=mix(c,vec3(.024,.193,.559),.43*shade);
    c+=vec3(.44,.25,.13)*lamp((e-.03)*38.)*lamp((q.x+.46)*5.);
    c=mist(c,vec2(q.x*.425-.029+.026*since(5),q.y-.138-.004*since(5)),1,white);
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
    float glint=ss(.123,.005,abs(q.x+.201+.413*q.y-.071*since(6)));
    satellite.rgb=mix(satellite.rgb,china*satellite.a,.92*glint);
    c=over(c,satellite);
    float signal=ss(.025,.004,abs(y+.062-.032*since(6)))*bowl;
    c+=vec3(.37,.53,.54)*signal;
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
    float fire=ss(.26,.0,abs(q.x-.542+.079*since(7)))*exp(-24.*abs(h));
    c+=vec3(.98,.64,.611)*fire*ss(10385.,10382.,f);
    matte=ss(.014,-.009,h);
    return c;
}
vec3 place(int i,vec2 q,vec2 bg,out float a){
    if(i==0)return ravine(q,bg,a);
    if(i==1)return embankment(q,bg,a);
    if(i==2)return estuary(q,bg,a);
    if(i==3)return frost(q,bg,a);
    if(i==4)return repeater(q,bg,a);
    if(i==5)return cloudbreak(q,bg,a);
    if(i==6)return transmitter(q,bg,a);
    return perigee(q,bg,a);
}
vec2 aim(int i){
    return vec2[8](vec2(.739,-.174),vec2(-.477,.164),vec2(.388,.169),vec2(-.363,-.134),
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
    if(i==0)base=alpha*ss(.204,.029,q.y+.019*q.x);
    if(i==1)base=max(alpha,mask*.87);
    if(i==2)base=alpha*ss(.87,.49,abs(q.x));
    if(i==3)base=alpha*ss(.48,.37,q.y);
    if(i==4||i==6)base=mask;
    float pre=base*ss(1.19,.823,r);
    return max(pre,ink);
}
vec3 lunarHold(float x){
    return vec3(.0018*sin(.3289*x)+.0039*sin(.0406*x)+.0012*sin(.763*x),
                .0035*cos(.152*x)+.003*cos(.0461*x)+.00071*cos(1.013*x),
                .0043*sin(.137*x)+.0031*cos(.2464*x)+.0023*sin(.054*x));
}
