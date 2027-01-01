// The inked edge travels over a fixed lower lash line. No animated opacity on the girl.
const vec3 ultramarine=vec3(.024,.103,.404);
const vec3 azurite=vec3(.026,.272,.854);
const vec3 madder=vec3(.993,.172,.352);
float seam(float x){
    return 646.-203.*x*x-62.*x+25.*x*x*x;
}
float shut(){
    return .53*S(10020.,10037.)+.185*S(10032.,10046.)+.285*S(10042.,10055.);
}
vec3 bloomprint(vec3 color,vec2 p,vec2 axis,float span,float ang,float stepIn,float flip){
    vec2 flower=turn(ang)*(p-axis)*vec2(1.,1.76)/span+.5;
    vec4 blossom=sampleCut(botany,flower);
    vec3 rgb=blossom.rgb/max(.01,blossom.a);
    float w=sm(.23,.90,rgb.g+.16*rgb.r-.18*rgb.b);
    vec3 shadow=mix(ultramarine,vec3(.028,.65,.685),sm(.06,.47,rgb.g));
    vec3 col=mix(shadow,mix(madder,milk,sm(.72,.95,w)*.64),sm(.33,.67,w));
    col=mix(col,milk,sm(.84,.92,w));
    vec3 old=mix(ultramarine,milk,sm(.03,.79,w));
    return mix(color,mix(old,col,flip),stepIn*blossom.a);
}
float meshprint(vec2 p){
    vec2 q=turn(.51)*p;
    return sm(.21,.4,sin(q.x*.85)*sin(q.y*.85));
}
vec3 lastwords(vec3 c,vec2 p){
    float when[6]=float[6](10019.,10034.,10044.,10052.,10062.,10085.);
    float size[6]=float[6](179.,210.,100.,89.,190.,97.);
    float x[6]=float[6](290.,478.,643.,747.,1310.,1467.);
    float y[6]=float[6](273.,298.,333.,333.,756.,771.);
    float sway=S(10039.,10079.);
    for(int j=0;j<6;j++){
        if(f<when[j])continue;
        float side=j<4?1.:-1.;
        float t=ease(when[j],when[j]+5.);
        vec2 center=vec2(x[j]+side*(1.-t)*15.,y[j]-(j<4?129.-37.*sway:-92.*sway));
        c=addword(c,p,24+j,center,size[j],when[j]-(j==5?2.:0.),ink);
    }
    return c;
}
// A fan of reflected piers, printed onto the two opposed shores.
vec3 printland(vec3 c,vec2 p,vec2 axis,float signX,float reveal,float flip,float lean){
    if(reveal<=0.)return c;
    vec2 q=(p-axis)*signX;
    float a=atan(q.y,q.x)+lean;
    float L=length(q);
    float r=L-(548.+37.*sin(a*2.1)+197.*(1.-reveal));
    vec2 skyline=vec2(.523+a*.43,r*.0025+.021);
    vec4 rocks=sampleCut(spires,skyline);
    float b=1.-sm(.86,1.,abs(a));
    float entered=sm(-.015,.002,reveal-.508-.62*a+.12*sat(-r/39.));
    float light=sm(.09,.79,rocks.g);
    vec3 dye=mix(ink,mix(azurite,milk,light*light),.85);
    if(r<0.&&r>-40.){
        vec2 pos=vec2(.5+.33*a,.02-.0025*r);
        float score=texture(spires,pos).g;
        dye=mix(ink,azurite,score);
        float taper=1.-sm(.63,.95,a);
        rocks.a=sm(-36.*taper-1.,-36.*taper+1.,r);
        if(r< -26.)dye=mix(rose,cyan,step(.0,signX));
    }
    vec3 tint=mix(ink,milk,sm(.19,.59,light));
    c=mix(c,mix(tint,dye,flip),rocks.a*b*entered);
    return c;
}
// Splinters comb into strokes on the sky around the closing eye.
// A single large blade unrolls onto the paper at each corner.
vec3 woodcut(vec3 c,vec2 p,float orient,float it,float ma){
    vec2 u=(p-vec2(962.,562.))*orient;
    float a=atan(-u.y,u.x);
    float rad=length(u);
    float sweep=sm(-.39,.76,a+.11);
    if(a<-.24||a>1.88)return c;
    float k=sm(-.10,.25,a)*(1.-sm(1.22,1.59,a));
    float length0=(782.+163.*cos(a*3.1+1.2)+66.*sin(4.8*a+.36))*mix(1.04,.89,ma);
    float d=(rad-length0);
    float rise=ease(10054.+it,10065.+it);
    float lift=sat((f-10053.-it)*.05);
    float lead=1190.*(1.-S(10016.,10044.))-416.*(1.-S(10035.,10054.));
    float swing=ease(10030.+it,10051.+it);
    float horizon=d+lead;
    float x=.25+(.63*a+.51*(1.-swing)+.031*orient);
    vec2 ss=vec2(abs(mod(x,2.)-1.),.267+horizon/566.);
    vec4 bank=sampleCut(lattice,ss);
    float key=sm(.18,.42,bank.a);
    vec3 body=mix(ink,mix(azurite,milk,.28+.72*sm(.25,.86,bank.g)),key);
    float stone=sm(-3.,1.,horizon)*sm(-.05,.2,k);
    float printmix=mix(.86,.27,ma)*(1.-sm(195.,426.,horizon));
    vec3 reliefInk=mix(ultramarine,milk,sm(.25,.68,bank.g));
    c=mix(c,mix(body,reliefInk,ma),printmix*k*stone*bank.a);
    float t=(a+.14)*21.;
    float grooves=abs(fract(t)-.47)*2.;
    float n=floor(t);
    float leaflet=79.+58.*sin(.22*n)+29.*sin(n*1.44);
    float e=(d+26.+91.*rise)/leaflet;
    float notch=.76*pow(max(0.,1.-abs(2.*e-1.)),.53);
    float hole=(1.-sm(notch,notch+.046,grooves))*float(e>=0.&&e<=1.);
    float spread=rise*k*(1.-sm(lift*1.77,lift*1.77+.31,a));
    vec3 flax=mix(ultramarine,azurite,sm(.27,.42,grooves));
    flax=mix(flax,ma>.4?madder:cyan,1.-sm(.21,.27,abs(e-.45)+.6*grooves));
    c=mix(c,flax,hole*spread);
    float edge1=edge(d+140.,2.7)+.8*edge(d+148.,1.4);
    c=mix(c,orient>0.?madder:cyan,k*rise*min(1.,edge1));
    c=mix(c,ultramarine,k*edge(horizon,4.2));
    return c;
}

vec3 reverseplate(vec2 px,float fade){
    vec2 p=projectPage(px,.58);
    float teal=step(10085.,f);
    float a=apex()-.896;
    vec2 u=(p-vec2(963.,554.))/1080.;
    vec2 distanceUV=(projectPage(px,.15)-vec2(963.,554.))/1080.;
    float g=sm(.1,.8,texture(snow,.5+.48*tanh(u*1.65)).r);
    vec3 cc=texture(tide,.5+.48*tanh(turn(-.44)*distanceUV*vec2(1.38,1.84))).rgb;
    vec3 grain=texture(cloud,.5+.47*tanh(turn(.32)*u*vec2(1.68,1.6)-vec2(a*.031,0.))).rgb;
    vec3 c=mix(milk,cc,.14+.16*(1.-g));
    float crest=u.y+.33*u.x;
    float level=u.x-.18*u.y;
    float liner=crest-.28*level*level;
    float distanceX=(p.x-978.)/752.;
    float lip=seam(distanceX);
    float dy=p.y-lip;
    float rise=S(10059.,10075.);
    // On ma the former shaded side becomes the ink. The eye never opens again.
    vec3 tonality=mix(ultramarine,azurite,sm(.1,.86,grain.r));
    vec3 land=texture(city,.50+turn(-.16)*u*.456).rgb;
    float wash=sm(.22,.77,.64*grain.r+.29*land.g+.2*cc.r);
    vec3 printblue=mix(vec3(.018,.047,.238),tonality,wash);
    printblue=mix(printblue,vec3(.04,.64,.88),.77*sm(.69,.76,grain.r+.16*land.g));
    printblue=mix(printblue,cyan,sm(.76,.83,grain.r+.13*land.g)*.75);
    float base=u.y+.405*u.x-.285*u.x*u.x+.027*cc.r;
    float b=sat(1.-abs(u.x));
    float cover=sm(-.21-.08*b,-.18-.08*b,base-.05*grain.g)*(1.-sm(.134+.15*b,.157+.15*b,base));
    float seamzone=1.-sm(91.,226.,abs(dy));
    float bank1=dy+174.+65.*sin(u.x*6.)+119.*(cc.g-.74);
    float bank2=dy-161.+74.*sin(u.x*5.)+74.*(cc.g-.72);
    float channel=step(0.,bank1)*step(bank2,.0);
    float flood=max(cover,channel);
    flood*=1.-sm(1.,1.23,(p.x-960.)/1120.);
    float floorcut=p.y+203.*u.x-305.*pow(u.x,2.);
    float rr=length((p-vec2(955.,493.))*vec2(.83,1.17));
    float pulse=step(10085.,f);
    if(teal>0.){
        c=mix(milk,vec3(.81,.978,1.),.31*cc.r);
        c=mix(c,printblue,sm(.003,.23,flood));
        c=mix(c,mix(milk,cyan,.45),.07*meshprint(p)*cover);
    }
    // The broken headland curves around the two opposed corners, never the pupil.
    c=woodcut(c,p,1.,0.,teal);
    c=woodcut(c,p,-1.,5.,teal);
    float heel=ease(10052.,10066.);
    float wing=ease(10062.,10076.);
    vec2 arcP=projectPage(px,1.34);
    c=printland(c,arcP,vec2(579.,432.),1.,heel,teal,.42+.33*(1.-heel)-.016*a);
    c=printland(c,arcP,vec2(1326.,741.),-1.,wing,teal,.28-.66*(1.-wing)-.009*a);
    float etching=(1.-sm(.08,.72,abs(level)))*sm(.03,.32,abs(crest));
    float blue=sm(.38,.72,land.r+.27*grain.r);
    // Two strokes from the original cut shore join through the composition.
    float line=liner-.192-.286*(1.-heel);
    if(abs(line)<.074&&heel>0.){
        vec3 plate=mix(ultramarine,mix(milk,cyan,.71),blue);
        float amount=sm(.35,.8,-u.x+.48)*heel;
        c=mix(c,plate,amount*(1.-sm(.016,.056,abs(line))));
        c=mix(c,madder,edge(1080.*line+38.,2.7)*amount);
    }
    if(f>10061.){
        float stage=sm(.0,.89,wing);
        float band=u.y+.39*u.x+.11*u.x*u.x+.247-.6*(1.-stage);
        float wide=.038+.071*cc.r;
        if(abs(band)<wide){
            float cuff=stage*sm(.19,.69,u.x+.32);
            vec3 structure=mix(ink,mix(cyan,milk,.56),sm(.35,.69,land.g));
            c=mix(c,structure,cuff*.93);
            c=mix(c,teal>0.?rose:cyan,edge(1080.*band+19.,5.)*cuff);
        }
    }
    float paper1=1.-sm(.78,.82,length((p-vec2(368.,32.))/vec2(742.,343.))+.096*(cc.g-.75));
    float paper2=1.-sm(.78,.83,length((p-vec2(1517.,1056.))/vec2(663.,394.))+.076*(cc.r-.81));
    c=mix(c,mix(milk,cc,.057),max(paper1,paper2));
    if(teal>0.){
        c=bloomprint(c,projectPage(px,1.82),vec2(1667.,226.),1174.,-.38,1.,1.);
        c=bloomprint(c,projectPage(px,1.62),vec2(242.,906.),1435.,2.79,1.,1.);
    }else{
        c=bloomprint(c,projectPage(px,1.67),vec2(1718.+(1.-wing)*312.,199.),793.,-.39,wing*.77,0.);
        c=bloomprint(c,projectPage(px,1.81),vec2(83.-(1.-heel)*313.,941.),882.,2.84,heel*.73,0.);
    }
    return c;
}
vec3 cusp(vec2 px){
    vec2 p=projectPage(px,.94);
    float press=shut();
    float recede=ease(9968.,10026.);
    vec2 center=vec2(1211.-184.*recede-42.*S(10023.,10048.),563.-48.*recede-9.*press);
    float size=.266-.155*recede+.026*S(10016.,10052.);
    float u=(p.x-978.)/752.;
    float floorY=seam(u);
    float lobe=1.-u*u;
    float room=(1.-press)*(605.-106.*u*u)*max(0.,lobe);
    float upper=floorY-room;
    float vent=p.y-upper;
    float dusk=S(10016.,10033.);
    float early=S(10016.,10023.);
    vec3 c=reverseplate(px,dusk);
    if(f<10063.){
        vec2 x=(p-vec2(978.,550.))/1080.;
        float t=1.4*ease(10016.,10035.)+.61*ease(10034.,10046.)+.84*ease(10043.,10058.);
        float a=p.y<upper?-1.:1.;
        vec2 slope=turn(.08-.24*press)*x*a;
        vec2 page=vec2(slope.x+.25*t,slope.y-.59*slope.x*slope.x+.29*t);
        vec2 coast=vec2(.48+.46*page.x-.43*t,.06+abs(page.y-1.13)*1.45);
        vec4 side=sampleCut(spires,vec2(abs(mod(coast.x,2.)-1.),coast.y));
        float mask=sm(.21,.38,slope.x)*S(10016.,10024.)*(1.-S(10047.,10063.));
        mask*=1.-sm(.78,.82,coast.y);
        vec3 printed=mix(ultramarine,milk,sm(.02,.8,side.g));
        c=mix(c,printed,.86*side.a*mask);
    }
    if(f<10056.){
        vec2 a=(p-center)/1080.;
        vec2 uv0=.5+.488*tanh(turn(.41)*a*vec2(2.3,2.37)+vec2(.0,.29-.63*press));
        vec3 strata=texture(cloud,uv0).rgb;
        vec3 night=mix(ultramarine,azurite,sm(.0,.91,strata.r)*.61+.39);
        vec2 iris=(projectPage(px,.69)-vec2(1009.,494.))/343.;
        float ring=length(iris);
        vec3 skyblue=texture(tide,.5+.5*tanh(a*3.3)).rgb;
        vec3 lake=texture(city,.5+.168*turn(-.48+.96*press)*iris).rgb;
        vec3 stone=mix(azurite,cyan,.72*sm(.18,.93,lake.g));
        night=mix(night,stone,sm(.72,.77,ring)*(1.-sm(.95,.97,ring)));
        night=mix(night,skyblue,.48*sm(1.01,1.96,ring));
        night+=vec3(.026,.11,.18)*exp(-ring*ring*3.6);
        night+=cyan*.59*edge((ring-1.)*343.,1.7);
        vec3 world=night;
        if(f<10033.){
            vec3 pass=cutview(p,center,size);
            vec4 fans=texture(objects,uv);
            pass=mix(pass,fans.rgb,fans.a*(1.-S(10021.,10025.)));
            pass=windward(pass,p,center,size,false);
            world=mix(pass,night,dusk);
        }
        vec4 girl=sentinel(p,center,size,.30-.24*recede-.151*press,1.);
        vec3 dye=girl.rgb/max(girl.a,.002);
        vec3 bright=mix(vec3(.49,.8,1.),milk,sm(.23,.79,dye.r));
        bright=mix(bright,mix(rose,milk,.45),sm(.14,.25,dye.r-dye.g));
        girl.rgb=mix(girl.rgb,bright*girl.a,.84+.16*dusk);
        if(opts==18)girl=vec4(0.);
        world=put(world,girl);
        vec2 s=arc(vec2(1138.,226.),vec2(1255.,258.),vec2(1287.,484.),vec2(803.,678.),S(10016.,10055.));
        vec2 pt=turn(-.75-(f-9899.)*.077)*(p-s)/vec2(38.,23.+10.*sin(.091*f));
        world=put(world,sampleCut(petal,pt+.5));
        float visible=step(.0,vent)*step(p.y,floorY)*step(.001,room);
        c=mix(world,c,early*(1.-visible));
    }
    float brushRise=(1.-press)*(605.-106.*u*u)*lobe/(1.+max(0.,-lobe)*2.);
    vec4 brush=sampleCut(eyelash,(p+vec2(0.,brushRise))/frame);
    float ma=step(10085.,f);
    float overprint=S(10054.,10078.);
    vec3 ink1=mix(ink,ultramarine,.47);
    vec3 lash=mix(ink1,milk,ma);
    float centre=(1.-sm(97.,240.,abs(p.x-993.)))*(1.-S(10050.,10055.));
    float pin=1.-centre*sm(18.,20.,vent);
    brush*=pin;
    vec4 bleed=sampleCut(eyelash,(p+vec2(4.2,brushRise-6.))/frame);
    vec4 dry=sampleCut(eyelash,(p+vec2(-2.3,brushRise+3.))/frame);
    c=mix(c,mix(cyan,madder,sm(580.,1333.,p.x)),.90*bleed.x*overprint);
    c=mix(c,mix(ink,cyan,ma),dry.y*overprint*.85);
    c=mix(c,ultramarine,ma*max(dry.x,bleed.x*sm(1310.,1450.,p.x)));
    c=mix(c,azurite,.64*dry.x*(1.-ma)*early*pin);
    c=mix(c,lash,max(brush.x,brush.y*.88*S(10043.,10055.))*early);
    c=mix(c,mix(milk,ultramarine,ma),brush.z*S(10036.,10053.)*.92);
    c=mix(c,mix(cyan,azurite,ma),brush.w*overprint*.72);
    if(ma<.5&&f>=10061.){
        // The three strikes press a tip, shadow and lower rail into the same eyelid.
        float wing=pump(10062.,5.);
        float hook=pump(10068.,5.);
        float root=pump(10074.,5.);
        float receive=sm(495.,578.,p.x)*sm(-1460.,-1210.,-p.x);
        float h=p.y-floorY;
        float h1=13.+16.*sin(u*4.8-.81);
        float h2=35.+29.*cos(u*3.8-.86);
        float k=sm(-.87,-.61,u)*sm(-.26,.1,-u+.16);
        float rake=sm(933.-wing*449.,997.-wing*449.,p.x);
        c=mix(c,cyan,receive*rake*edge(h-h1,2.4)*wing);
        c=mix(c,madder,receive*edge(h+h2*.22,2.1)*sm(-1190.,-1140.,-p.x-562.*(1.-hook))*hook);
        c=mix(c,milk,receive*k*edge(h-5.,3.)*root);
    }
    c=liftword(c,px);
    return lastwords(c,px);
}
