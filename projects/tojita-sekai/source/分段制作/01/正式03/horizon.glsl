void printSky(vec2 u){
  float k=s(535.,650.),l=s(554.,672.),g=s(612.,745.);
  bg=texture(scene,u).rgb;
  bg=mix(press(bg),bg,.31+.69*s(520.,546.));
  vec2 q=(u-vec2(.5,1.))/vec2(1.16,.58)+vec2(.435+.081*l+.038*g,1.13-1.24*(1.-k)-.038*g);
  if(f>=667.)q=(u-vec2(.5,1.))/vec2(2.12,1.034)+vec2(.565+.038*g,.731+.07*g);
  vec2 farUV=(q-.5)*vec2(1.21,.89)+vec2(.732,.514);
  vec4 farTown=crop(city,vec2(fract(farUV.x),farUV.y));
  farTown.rgb=mix(farTown.rgb,vec3(.852,.879,.916)*farTown.a,.90);
  bg=over(bg,farTown);
  vec4 town=texture(city,clamp(q,vec2(.001),vec2(.999)))*smoothstep(-.024,.0,q.y);
  town.rgb=mix(town.rgb,vec3(.855,.878,.908)*town.a,.62+.30*smoothstep(.12,.85,q.y));
  bg=over(bg,town);
  if(f>=667.){
    float chill=.18+.56*s(677.,738.);
    vec3 mist=texture(arcade,u*vec2(.854,.85)+vec2(.018,.036)).rgb*vec3(.92,.945,.997);
    mist=mix(mist,vec3(.889,.903,.932),.47);
    bg=mix(bg,mist,chill*(.71+.29*u.y));
  }
  if(f<596.)return;
  if(f>=667.)return;
  
  float arrival=s(596.,642.);
  vec2 foot=vec2(578.+36.*s(603.,667.),991.+466.*(1.-arrival));
  float scale=.152-.036*s(601.,667.);
  {
    float y0=.876+.43148*(1.-arrival);
    float d=u.y-y0;
    vec2 ice=(u-vec2(.5,y0))*vec2(.79,.36)+vec2(.555,.276);
    vec3 floorColor=mix(texture(basin,ice).rgb,paper,.73);
    float seam=abs(fract((u.x-.5)*4.7/(1.+d*2.26)+.18)-.5);
    floorColor*=1.-.15*rev(.001,.005,seam);
    floorColor=mix(ink,floorColor,smoothstep(-.001,.004,d));
    vec2 shade=u-foot/vec2(1920,1080);
    floorColor=mix(floorColor,vec3(.25,.44,.72),.78*band(shade.y-.21*shade.x,.004,.005)*band(shade.x-.040,.061,.01));
    floorColor=mix(floorColor,ink,.48*rev(.006,.022,length(shade*vec2(1.,3.))));
    bg=mix(bg,floorColor,smoothstep(-.003,.0,d));
  }
  vec2 pt=(u*vec2(1920,1080)-foot)/scale+vec2(815.,2017.);
  float silk=rev(548.,792.,pt.x)*smoothstep(193.,401.,pt.y)*rev(676.,809.,pt.y);
  float gust=s(688.,723.)-.72*s(726.,774.);
  pt.x+=silk*(21.*sin(.069*f+.009*pt.y)+35.*gust);
  pt.y+=silk*(34.*sin(.073*f+.011*pt.x)+42.*gust);
  float pleat=smoothstep(747.,1260.,pt.y)*rev(1350.,1517.,pt.y)*rev(775.,933.,pt.x);
  pt.x+=pleat*(25.*sin(.08*f-.009*pt.y)+33.*gust);
  float breath=rev(307.,708.,pt.y);
  pt.x-=breath*5.*sin(.043*f);
  vec2 neck=vec2(810.,226.);
  pt=neck+turn(-.327*rev(159.,310.,pt.y))*(pt-neck);
  vec4 girl=crop(body,pt/vec2(1536,2048));
  if(f<667.){
    vec4 rim=crop(body,(pt+vec2(9.,8.))/vec2(1536,2048));
    coat(ink,rim.a*.61);
  }
  girl.rgb=mix(girl.rgb,ink*girl.a,.04);
  put(girl);

  if(f<667.){
    float a=s(623.,664.);
    put(flowers((u-vec2(-.064-.08*a,1.105-.034*a+.43*(1.-arrival)))/.298+vec2(0,1),.13));
  }
}

const vec2 px=vec2(1920.,1080.);
const vec2 cel=vec2(1672.,941.);
const vec2 pupil=vec2(621.,366.);
vec4 glove=vec4(0);
float front=0.;
void liftArm(vec2 u){
  float t=s(667.,731.);
  float up=s(695.,743.);
  float angle=1.28*(1.-up)+.036*sin(3.14159*up);
  float size=1.215+.037*t;
  vec2 p=(u*px-vec2(-288.-44.*t,-44.-7.*t))/size;
  // The original painted elbow overlaps the cuff. The upper sleeve follows the shoulder.
  vec2 joint=vec2(949.-33.*(1.-up),845.+9.*(1.-up));
  vec2 q=p;
  float sleeve=smoothstep(630.,838.,q.y)*smoothstep(725.,889.,q.x);
  q-=sleeve*(joint-vec2(949.,845.));
  float flap=rev(336.,661.,q.x);
  q.y+=flap*(19.*sin(f*.088+.01*q.x+.003*q.y)+44.*s(677.,717.));
  q.x+=flap*15.*sin(.006*q.y+f*.073);
  float bend=rev(257.,431.,q.y)*smoothstep(466.,714.,q.x);
  vec2 neck=vec2(690.,330.);
  q=neck+turn(bend*(.225*(1.-s(680.,731.))+.02))*(q-neck);
  q.y+=rev(4.,21.,length(q-vec2(815,228)))*2.4*(1.-s(689.,722.));
  vec4 girl=texture(shoulder,vec2(q.x,abs(q.y))/cel);
  vec2 at=p-joint;
  float radius=length(at);
  // Remap both sides of the elbow crease continuously between the two sleeve axes.
  float phi=mod(atan(at.y,at.x)+1.88,TAU);
  float sector=1.+angle;
  float fold=phi<sector?smoothstep(0.,sector,phi):rev(sector+.08,TAU-.16,phi);
  float inside=sin(3.1415926*min(1.,phi/sector));
  float relax=1.+.27*angle*inside*inside;
  vec2 folded=turn(-fold*angle)*at*relax+vec2(949.,845.);
  float elbow=rev(91.,125.,radius);
  girl*=1.-rev(62.,81.,radius);
  put(girl);
  vec2 lower=turn(-angle)*(p-joint)+vec2(949,845);
  vec4 arm=crop(reach,lower/cel);
  arm=mix(arm,texture(lift,folded/cel),elbow);
  vec2 wr=vec2(1165.,539.);
  vec2 v=lower-wr;
  float along=dot(v,vec2(.59,-.807));
  vec2 hand=turn(-.08-.08*(1.-s(713.,740.)))*v/.643+vec2(1086.,735.);
  vec4 fingers=crop(cup,hand/cel);
  glove=mix(arm,fingers,smoothstep(-29.,-8.,along));
}
void veilSky(vec2 u){
  float rise=s(812.,939.);
  vec2 w=(u-.5)*(.856-.106*rise)+vec2(.428+.032*r(731.,939.),.47-.184*rise);
  vec3 stone=texture(arcade,w).rgb;
  vec3 haze=vec3(.848,.862,.904);
  vec3 fog=stone*vec3(.87,.90,.96);
  vec2 q=(u-.5)*(.71-.17*rise)+vec2(.596+.056*rise,.645-.16*rise);
  vec3 wall=texture(morning,q).rgb;
  float edge=.943-.076*rise+.059*(u.y-.5);
  wall=mix(wall,ink,.78*band(u.x-edge,.004,.0006));
  wall=mix(wall,paper,.88*band(u.x-edge-.012,.009,.0008));
  float depth=rev(.01,.75,w.y+.14*(w.x-.43));
  bg=mix(mix(fog,haze,.59)+vec3(.058,.055,.053),wall,depth*(.33+.64*rise));
}
void witness(vec2 u){
  float phase=r(731.,849.);
  float air=s(799.,857.);
  float follow=.38*s(815.,862.)+.62*s(849.,924.);
  float gaze=s(798.,848.);
  float gust=air-.73*s(870.,949.);
  float glance=s(971.,1018.);
  float closer=s(849.,940.);
  float push=r(941.,1024.);
  float angle=.274*(1.-s(731.,780.))+.106*air+.657*follow+.021*glance;
  vec2 pin=vec2(659.-38.*phase,378.+35.*s(732.,779.)-52.*air);
  float size=1.244+.071*phase;
  if(f>=849.){
    pin=vec2(916.+235.*closer,502.-37.*closer);
    size=1.94+.57*closer;
  }
  if(f>=941.){
    pin=vec2(1139.+42.*push,487.-18.*glance);
    size=5.33+.57*push;
  }
  vec2 raw=(u*px-pin)/size;
  float neck=rev(180.,500.,raw.y);
  vec2 p=pupil+turn(angle*neck)*raw;
  float hair=rev(295.,572.,p.x);
  p.y+=hair*(19.*sin(.083*f+.009*p.x+.003*p.y)+54.*gust);
  p.x+=hair*(9.*sin(.058*f+.009*p.y)+17.*gust);
  float fringe=band(p.x-746.,50.,42.)*rev(167.,286.,abs(p.y-222.));
  p.x+=fringe*(2.5*sin(f*.092+p.y*.015)+7.*gust);
  vec2 d=p-pupil;
  float lid=band(d.y-.35*d.x+9.,6.,7.)*rev(19.,45.,abs(d.x));
  float blink=s(746.,775.)-s(792.,822.);
  float open=s(802.,833.)-.37*s(894.,922.)+.42*s(958.,989.);
  p.y+=lid*(3.0*open-2.2*blink);
  float shift=rev(10.,21.,length(d*vec2(1.,.76)));
  p.y+=(gaze*1.5+.68*glance-.89*blink+.9*(1.-s(733.,768.)))*shift;
  p.x-=1.0*gaze*shift;
  vec4 person=texture(face,vec2(p.x,abs(p.y))/cel);
  if(f>=849.){
    vec2 inner=(p-vec2(300.,160.))/vec2(586.,434.);
    float detail=rev(.4,.498,max(abs(inner.x-.5),abs(inner.y-.5)));
    person=mix(person,texture(fine,inner),detail);
  }
  // Keep the painted lashes in front of the reflected wall.
  vec2 lens=(p-pupil)/vec2(9.,14.);
  float glass=rev(.85,1.32,length(lens))*smoothstep(.018,.167,person.b-person.r);
  vec2 sc=vec2(.65,.51)+turn(-.63)*lens*.35+vec2(.076*push,-.193*push);
  vec3 reflected=texture(morning,sc).rgb;
  float rib=band(sc.x-.79,.041,.012)+band(sc.x-.73,.012,.006);
  reflected=mix(reflected,paper,min(1.,rib));
  float beam=rev(.025,.059,length(sc-vec2(.789,.49)));
  person.rgb=mix(person.rgb,reflected,glass*(.10+.13*follow+.18*rib));
  person.rgb+=beam*glass*vec3(.45,.56,.59)*follow;
  person.rgb+=rev(.68,1.6,length(p-vec2(623.,362.)))*vec3(.71,.77,.77);
  put(person);
  if(f>=849.)return;
  float roll=1.-s(732.,770.);
  float take=s(772.,785.)-s(785.,801.);
  float release=s(799.,841.);
  float theta=.286*roll+.014*take-.131*release;
  vec2 wrist=vec2(1200.-23.*roll+51.*release,833.-71.*roll+4.*take-59.*release);
  vec2 w=turn(-theta)*(u*px-wrist)/1.04+vec2(1086.,735.);
  float tip=smoothstep(1330.,1502.,w.x);
  float thumb=rev(1270.,1363.,w.x)*rev(590.,626.,w.y);
  w.y+=tip*(15.*take+16.*release-18.*roll);
  w.y+=thumb*(7.*take-5.*release);
  w.x+=tip*(8.*take-8.*release);
  float extension=max(0.,w.y-939.);
  w.x+=(.63-.17*smoothstep(915.,1072.,w.x))*extension;
  w.y-=extension;
  w.x-=max(0.,w.y-775.)*.159*roll;
  glove=texture(cup,w/cel);
  front=glove.a*rev(1325.,1337.,w.x)*rev(577.,594.,w.y+.27*(w.x-1310.));
}
void main(){
  if(f<246.)stationShot(uv);
  else if(f<520.)journey(uv);
  else if(f<731.){
      printSky(uv);
      if(f>=667.)liftArm(uv);
  }else{
      veilSky(uv);
      witness(uv);
  }
  environment=vec4(bg,1.-front);
  drawing=vec4(fg.rgb/max(.001,fg.a),fg.a);
  sleeveLayer=glove;
}
