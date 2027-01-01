uniform vec4 reg;
uniform float feed;
float strike(float start,float spread,float duration,float rank){
    return ss(-.64,.76,(f-start-clamp(rank,0.,1.)*spread)/duration);
}
float speed(float start,float dt){
    return ss(start-1.54,start+.51,f)*ss(start+dt,start+.13,f);
}
vec2 seat(vec2 p,float time){
    float z=.626*(f-time);
    float weight=max(.183,1.-.082*z);
    vec2 a=rot(reg.w)*(p*reg.z)+reg.xy;
    vec2 s=a*weight;
    return (s-reg.xy)/reg.z;
}
vec3 flake(vec3 c,vec2 p){
    float screen=dot(p,vec2(.5,-.866));
    float g=goldleaf(p*.81);
    float r=lum(glass(p));
    float a=ss(.007,.0,abs(screen-.33-.041*r));
    float b=ss(.001,.005,screen-.336-.041*r);
    c=mix(c,alba,a*g*.67);
    return mix(c,vec3(.14,.46,.864),b*g*.41*r);
}
float hull(vec2 p){
    p.x-=.061*p.y;
    float u=ss(-.03,-.834,p.y);
    float w=sqrt(max(.0,1.-sq(p.y/.455)));
    float h=1.+p.y*1.17;
    float towards=clamp(1.+p.y/.864,0.,1.);
    float b=mix(w*(.963+.014*p.y),.02+1.13*pow(towards,1.44),ss(.003,-.412,p.y));
    float lower=.427*(length(p/vec2(.425,.455))-1.);
    return mix(max(abs(p.x)-.439*b,max(p.y-.455,-.868-p.y)),lower,ss(.115,.31,p.y));
}
vec4 lithograph(vec2 q,vec2 where){
    vec2 p=q-vec2(.0,.017);
    vec2 spill=vec2(.5,-.096)*(1.-ss(10635.,10644.,f));
    vec2 fr=rot(-.201)*(p+vec2(-.155,-.040)+spill)*vec2(1.001,1.062);
    vec3 stone=keel(fr);
    vec2 soil=rot(-.104)*(p+vec2(-.107,.042))+vec2(.0,-.15*speed(10654.,6.));
    vec3 land=polar(soil*vec2(1.101,1.021));
    vec3 darkmap=lowsea(rot(.18)*p+vec2(.11-.073*feed,-.107));
    vec2 eye=rot(.281)*p+vec2(-.049,.068);
    float tumble=ss(10685.,10724.,f);
    float propel=max(0.,hit.x-18.)*.17+.075*max(0.,hit.z-18.);
    float torque=.017*max(0.,f-10686.)+propel;
    vec2 k=rot(-.21*feed-torque+.18*tumble*length(eye))*eye/(1.+tumble*.13+.083*hit.y*tumble);
    vec4 spray=plate(Typhoon,vec2(.567,.549)+k/vec2(1.384,.746));
    float phase=lum(glass(soil));
    float bite=lum(land)*.68+lum(darkmap)*.32;
    float top=.381*p.x+p.y-.071*phase+.059*sin(p.x*13.);
    float split=ss(.014,-.008,top+.09-.107*lum(stone));
    vec3 leaf=palette(lum(stone),night,ultramarine,mix(ice,china,.55),alba);
    float ripple=lum(glass(fr*.74+.07));
    float area=hull(p);
    float scar=ss(.103,-.01,abs(top+.083)-.106*lum(land));
    vec3 cut=mix(night,vec3(.022,.286,.611),phase*.61+goldleaf(q)*.196);
    float chi=ss(.006,-.006,top-.196+.112*ripple);
    vec3 blush=mix(rose,alba,.87*ss(.33,.93,lum(stone)));
    vec3 shadow=mix(vec3(.038,.019,.232),ultramarine,.52*lum(stone));
    vec3 base=mix(shadow,blush,ss(.174,.26,lum(stone)));
    base=mix(base,ice,ss(.012,.0,abs(top-.041-.036*lum(stone))));
    float a0=strike(10636.,2.16,.95,.517+q.x+.17*lum(stone));
    float a1=strike(10641.,1.54,.73,-top+.52);
    float a2=strike(10645.,2.41,1.37,.237+q.y-.21*q.x);
    float a3=strike(10650.,1.11,.81,.76-q.x-.27*q.y-.39*phase);
    float a4=strike(10654.,3.77,.73,.42+.89*q.y-.34*lum(land));
    float a5=strike(10658.,2.03,.74,.69+top-.169*phase);
    float a6=strike(10663.,1.91,1.02,.31-q.x+.29*q.y+.17*lum(land));
    float a7=strike(10667.,3.26,.77,.42-q.y+.43*lum(darkmap));
    float a8=strike(10672.,3.73,.98,.32+k.x-.47*k.y);
    float a9=strike(10676.,2.92,.94,.53+eye.x+eye.y);
    float a10=strike(10681.,3.21,.94,.81+k.y-.51*k.x-.31*spray.r);
    float a11=strike(10685.,3.18,.76,.49+k.x+.7*k.y);
    vec3 c=mix(night,mix(rose,mix(alba,cut,.045),chi),a0);
    vec2 spiral=fr-vec2(-.333,.114);
    float whirl=atan(spiral.y,spiral.x);
    float radius=.086+.057*fract(.5+whirl/(2.*PI));
    float fossil=length(spiral)-radius-.027*(lum(stone)-.5);
    float core0=ss(.0019,-.001,fossil);
    float mark=ss(.029,.001,abs(top+.069));
    c=mix(c,base,a1*max(core0,1.-chi));
    c=mix(c,leaf,a2*max(core0,1.-split));
    c=mix(c,mix(rose,ultramarine,a2),a1*core(fossil-.008,.0018)*ss(.04,.76,core0+ss(.012,.004,fossil)));
    c=mix(c,alba,mark*a3);
    vec3 crest=mix(night,ice,ss(.18,.23,lum(land)));
    crest=mix(crest,alba,ss(.48,.96,lum(land)));
    c=mix(c,crest,a3*split);
    c=mix(c,mix(land,nitrate(land,p),.33),a4*max(split,ss(.035,.58,lum(land))*scar));
    float thread=ss(.012,.001,abs(land.r-land.b-.053))*ss(.43,.72,land.g);
    c=mix(c,rose,.62*thread*a5);
    float bank0=top+.185-.064*phase-.089*(lum(land)-.28)-.028*land.r;
    float bank1=bank0+.004+.016*lum(stone);
    float crest0=ss(.002,-.001,bank0)*ss(-.029,-.026,bank1);
    float chip=core(bank1+.039,.0034)*ss(.785,.303,lum(land));
    c=mix(c,mix(ice,china,ss(.09,.78,lum(land))),a5*max(crest0,chip)*ss(.53,.39,lum(land)));
    c=mix(c,rose,a5*core(bank0-.003,.0015)*ss(.16,.039,lum(land)));
    float sliver=ss(.008,-.003,q.x+.163+1.15*q.y-.154*lum(stone));
    c=mix(c,base,a6*sliver*.85);
    c=mix(c,darkmap*vec3(.947,1.18,1.17),a7*max(.94*sliver,ss(.262,.047,lum(c))));
    c=mix(c,alba,a7*core(q.x+.166+1.15*q.y-.154*lum(stone),.004));
    float white=ss(.34,.96,lum(spray.rgb));
    vec3 storm=mix(ultramarine,jade,white);
    storm=mix(storm,mix(china,spray.rgb,.52),a9);
    float fog=spray.a*ss(.47,.208,length(eye))*(.44+.56*white);
    c=mix(c,storm,fog*a8);
    float divide=p.y+.579*p.x-.011-.054*phase;
    c=mix(c,alba,a9*core(divide,.0033));
    c=mix(c,rose,a10*core(divide-.008,.0033));
    c=mix(c,storm,fog*a10*.45);
    c=mix(c,glass(p*.53+.096),a11*ss(.19,.02,abs(area))*ss(-.21,.02,p.y));
    float light=exp(-42.*abs(area-.017));
    c+=a10*light*vec3(.33,.72,1.);
    float quiver=p.y+.11*sin(9.*p.x-2.6*torque)-.69+.015*p.x;
    for(int j=0;j<4;j++){
        float dt=f-float[4](10689.4,10698.3,10707.0,10715.9)[j];
        float e=ss(-.85,.26,dt)*ss(12.,6.,dt);
        float front=quiver+.198+.085*dt;
        float drive=ss(.061,.007,abs(front));
        c=mix(c,j<2?ice:alba,drive*e*(.73+.27*ripple));
        c+=e*.17*vec3(.15,.79,1.)*ss(.22,.005,abs(front-.072));
    }
    return vec4(c,area);
}
vec3 underlay(vec2 p){
    float kick=hit.x-18.;
    float uplift=ss(10687.,10722.,f);
    float gust=kick*.078+.077*(hit.z-18.);
    vec3 paper=glass(rot(-.619+.292*uplift)*p*(.761-.159*uplift)+vec2(.083*feed-.31*gust,-.059*feed+.54*gust));
    vec3 fine=lowsea(rot(-.176)*p+vec2(-.06*feed,.03));
    float step0=ss(.19,.215,(f-10653.)*.171-.4*p.y+.112*p.x);
    float step1=ss(.19,.215,(f-10671.)*.21+.51*p.x-.2*p.y);
    float step2=ss(.19,.215,(f-10701.)*.153+.44*p.y-.42*p.x);
    float x=p.x-.4*p.y+.124*lum(fine)+.101+.746*gust;
    float cut=ss(-.003,.002,x);
    vec3 c=mix(ultramarine,alba,step0);
    c=mix(c,rose,cut*ss(.447,.567,paper.g)*ss(10666.,10639.,f));
    c=mix(c,mix(night,mix(ice,china,.56),cut),step1);
    c=mix(c,mix(alba,nitrate(paper,p),ss(.157,.26,lum(paper))),step2);
    c=mix(c,china,core(x-.02,.0024));
    c=mix(c,ultramarine,.41*goldleaf(p)*ss(.23,.035,abs(x)));
    return c;
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec2 q=rot(-reg.w)*(p-reg.xy)/reg.z;
    float wake=ss(10684.,10690.,f);
    q.x*=1.+wake*(hit.y*.059-.228*ss(10716.,10724.,f)+.038*sin(q.y*15.-f*.21));
    q.y*=1.-wake*hit.y*.063;
    vec4 art=lithograph(q,p);
    float clear=ss(10659.,10688.,f);
    float dist=art.a-.76*sq(1.-clear);
    float cut=ss(.004,-.002,dist);
    vec3 scene=underlay(p);
    if(f>=10684.){
        float k=ss(10684.,10692.,f);
        float dt=f-10689.;
        float horizon=.396-.106*k-.092*ss(10704.,10712.,f);
        float e=p.y+.109*p.x-horizon-.027*sin(8.*p.x-.32*dt);
        float sweep=ss(-.02,.039,e)*k;
        float churning=hit.x*.44+.09*dt;
        vec2 delta=vec2(.28*p.x-.32*churning,-2.3*e+.193*sin(churning+8.*e));
        vec3 sea=glass(delta);
        vec3 lower=polar(.18+vec2(1.05,-.749)*delta);
        vec3 reflecting=mix(sea,mix(night,lower,ss(.25,.86,lum(lower))),ss(.01,.4,sea.g));
        scene=mix(scene,mix(reflecting,nitrate(reflecting,delta),.58),sweep);
        scene=mix(scene,mix(ice,alba,ss(.1,.8,sea.b)),core(e,.009+.032*hit.y)*k);
        scene=mix(scene,rose,core(e-.026-.023*sea.g,.005)*k);
    }
    scene=mix(scene,art.rgb,cut);
    scene=mix(scene,ultramarine,core(dist,.009)*ss(10675.,10683.,f));
    scene=mix(scene,alba,core(dist-.01,.0026)*ss(10675.,10683.,f));
    if(f<10642.){
        float a=p.x+.124+.321*p.y;
        float power=(f-10635.316)*.288;
        float lip=abs(a)-power;
        scene=mix(scene,night,ss(-.008,.016,lip));
        scene=mix(scene,mix(ice,alba,step(.0,a)),core(lip,.012+.11*hit.y));
    }
    pixel=vec4(paper(scene),1.);
}
