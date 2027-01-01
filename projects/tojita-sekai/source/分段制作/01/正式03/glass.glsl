#version 330
uniform sampler2D door,platform,bloom,basin,district,morning,city,body,face,scene,site,pillars,arcade,cup,shoulder,reach,fine,lift;
layout(location=2)out vec4 sleeveLayer;
uniform vec3 eyePos;
uniform vec2 stopper;
uniform mat3 ctw;
uniform float lens;
uniform float f;
in vec2 uv;
layout(location=0)out vec4 environment;
layout(location=1)out vec4 drawing;
const vec2 A=vec2(1.7777778,1.);
const vec3 paper=vec3(.993,.992,.974),ink=vec3(.047,.115,.258),sea=vec3(.081,.328,.675),sky=vec3(.63,.80,.99);
const float TAU=6.283185307;
vec4 fg=vec4(0);
vec3 bg=paper;
float sat(float x){return clamp(x,0.,1.);}
float s(float a,float b){return smoothstep(a,b,f);}
float r(float a,float b){return sat((f-a)/(b-a));}
float rev(float a,float b,float k){return 1.-smoothstep(a,b,k);}
float band(float x,float w,float t){return rev(w-t,w+t,abs(x));}
mat2 turn(float a){return mat2(cos(a),sin(a),-sin(a),cos(a));}
vec2 spin(vec2 u,float a){return turn(a)*(u*A)/A;}
vec4 crop(sampler2D img,vec2 uv2){
  return texture(img,uv2)*float(all(greaterThanEqual(uv2,vec2(0)))&&all(lessThanEqual(uv2,vec2(1))));
}
vec3 over(vec3 base,vec4 src){return base*(1.-src.a)+src.rgb;}
void put(vec4 src){fg=fg*(1.-src.a)+src;}
void coat(vec3 c,float a){put(vec4(c,1)*sat(a));}
float luma(vec3 c){return dot(c,vec3(.25,.66,.09));}
vec3 press(vec3 c){
  float z=luma(c);
  return mix(mix(ink,sea,smoothstep(.08,.52,z)),paper,smoothstep(.49,.84,z));
}
float dots(vec2 q,float density){
  vec2 p=fract(turn(.53)*(q*A)*145.)-.5;
  return rev(density-.12,density+.12,length(p));
}
vec4 flowers(vec2 q,float wind){
  float freeEnd=smoothstep(.08,.89,q.x+.24*(1.-q.y));
  q.y+=freeEnd*(.013*sin(f*.076-4.*q.x)+.025*sin(f*.038+q.y*3.)+.066*wind);
  q.x-=freeEnd*(.016*cos(f*.047+q.x*4.)+.042*wind);
  return crop(bloom,q);
}

void stationShot(vec2 u){
  float outwards=s(27.,110.);
  float open=s(61.,139.)-.98*s(174.,227.)-.02*s(227.,232.);
  float t=r(30.,233.);
  float slide=.008*(s(54.,61.)-s(61.,70.))+.413*open;
  float z=.495+.49*outwards-.075*s(139.,198.);
  z-=.195*s(226.,249.);
  vec2 p=spin(u-.5,.022*(1.-outwards))*z+mix(vec2(.446,.503),vec2(.5),outwards);
  p.y-=.053*s(226.,250.);
  vec2 q=p-vec2(sign(p.x-.5)*slide,0);
  vec2 seats=(u-.5)*(.971-.088*s(74.,171.))+vec2(.5,.498+.020*s(76.,173.));
  bg=texture(platform,seats).rgb;
  // Three different depths: the sash and vine, snow basin, then the monolith.
  float mullion=max(max(band(seats.x-.1651,.0061,.0009),band(seats.x-.3498,.0050,.0008)),
                    max(band(seats.x-.6582,.0043,.0010),band(seats.x-.8413,.0100,.0008)));
  float jamb=rev(.058,.060,seats.x)+smoothstep(.940,.943,seats.x);
  float leaf=band(seats.x-.842,.044,.012)*max(rev(.52,.697,luma(bg)),smoothstep(.008,.083,bg.r-bg.g));
  vec2 drift=(u-.5)*vec2(.864-.016*s(81.,191.),1.062)+vec2(.491,.571);
  vec3 farCity=texture(pillars,vec2(drift.x,clamp(drift.y,.008,.622))).rgb;
  vec3 snow=mix(bg,vec3(luma(bg)),.53);
  vec3 veil=mix(vec3(.841,.875,.925),farCity,.856);
  float base=rev(.322,.536,seats.y);
  float glassMask=rev(.477,.503,seats.y)*(1.-sat(max(max(jamb,leaf),mullion)));
  bg=mix(bg,mix(snow,veil,.22+.702*base),glassMask);
  bg=mix(bg,mix(snow,vec3(.88,.90,.94),.365),rev(.493,.622,seats.y)*(1.-glassMask)*.13);
  // Empty seats reply to the second chime. Their insets stay on the seat backs.
  for(int i=0;i<3;i++){
    float delay=169.+float(i)*3.;
    vec2 socket=(seats-vec2(.370+.136*float(i),.551))*A;
    float rr=length(socket);
    float on=s(delay,delay+2.)-.82*s(delay+9.,delay+26.);
    bg=mix(bg,ink,rev(.011,.013,rr));
    bg=mix(bg,sky,band(rr-.0102,.0012,.0006));
    bg=mix(bg,vec3(.18,.42,.85),rev(.007,.008,rr));
    bg=mix(bg,paper,rev(.006,.007,rr)*on);
    bg+=vec3(.43,.79,.97)*on*exp(-rr*57.);
  }
  vec3 c=texture(door,q).rgb;
  vec2 sensor=(q-vec2(.4368,.495))*A;
  float h=length(sensor);
  float lit=s(29.,32.)-s(169.,172.);
  float lock=s(227.,230.);
  vec3 glass=texture(morning,.5+sensor*(4.5+length(sensor)*40.)+vec2(.083*t,-.05)).rgb;
  vec3 lamp=mix(glass*vec3(.14,.35,.59),vec3(.026,.345,.87),lit*.85);
  lamp=mix(lamp,paper,band(h-.03,.00235,.0007)*lit);
  lamp+=vec3(.44,.74,.92)*lit*exp(-h*76.);
  lamp=mix(lamp,vec3(.89,.253,.297),lock);
  lamp=mix(lamp,paper,rev(.009,.011,h)*(lit+lock));
  c=mix(c,lamp,rev(.037,.039,h));
  c+=vec3(.07,.18,.255)*exp(-h*24.)*lit;
  float tw=q.x+.405*q.y-.067-.82*s(12.,98.);
  float frost=step(q.y,.646)*max(band(q.x-.264,.101,.003),band(q.x-.739,.101,.003));
  c+=frost*(band(tw,.043,.006)*.18+band(tw-.062,.004,.001)*.19);
  float edge=abs(p.x-.5)-slide;
  c=mix(c,ink,band(edge,.005,.0009));
  c=mix(c,sky,band(edge-.008,.001,.0005)*.65);
  c*=1.-.15*rev(.008,.032,edge);
  coat(c,smoothstep(-.0006,.0006,edge));
  vec2 flowersAt=(u-vec2(-.064-.136*outwards-.267*open,1.088-.013*t))/mix(.603,.414,outwards)+vec2(0.,1.);
  put(flowers(flowersAt,s(66.,121.)-.86*s(129.,211.)));
}
void journey(vec2 u){
  vec3 ray=ctw*vec3(u.x-.5,(.5-u.y)/A.x,lens);
  vec2 ground=eyePos.xy+ray.xy*(-64.-eyePos.z)/min(ray.z,-.01);
  vec2 mapUV=(ground-vec2(47.,62.))*vec2(1.,-1.77778)/305.+.5;
  float t=r(246.,432.);
  vec2 q=vec2(.412+.206*t,.514-.093*t)+spin(u-.5,-.028+.042*t)*(.71+.062*sin(t*4.));
  q.x+=(.5-u.y)*.045*t;
  // Occlusion lives in painting coordinates; atmospheric path length follows the real camera.
  float reach=distance(vec3(ground,-64.),eyePos);
  float nearBldg=smoothstep(.275,.505,abs(q.x-.485))*smoothstep(.19,.76,q.y);
  float depth=.47*smoothstep(127.,336.,reach)+.53*rev(.152,.831,q.y);
  depth=sat(depth-.20*nearBldg);
  vec3 c=texture(basin,q,1.07*smoothstep(.34,.86,depth)).rgb;
  c=mix(c,vec3(luma(c)),.40+.16*depth);
  vec3 mist=vec3(.863,.887,.927)+.17*(texture(pillars,vec2(.04,.72)+q*vec2(.39,.242)).rgb-.9);
  c=mix(c,mist,.275+.568*depth);
  float push=s(389.,454.);
  float reveal=rev(.0,.04,length((u-stopper)*A)-push*1.79+.04)*s(397.,415.);
  vec3 map=texture(district,1.-abs(mod(mapUV,2.)-1.)).rgb;
  vec3 plate=mix(vec3(.056,.24,.51),paper,smoothstep(.19,.79,luma(map)));
  plate=mix(plate,sea,.19*reveal);
  vec4 siteColor=crop(site,(ground-vec2(47,43))/192.+.5);
  // Introduce the district on the datum before inking it. Footings and deck shadow never move.
  float contact=s(318.,389.)*.58;
  vec3 faint=mix(mist,map,.34);
  faint=mix(mist,faint,smoothstep(.0,.22,mapUV.y));
  c=mix(c,faint,.87*s(376.,415.)*(1.-nearBldg));
  c=over(c,mix(siteColor,vec4(mist*siteColor.a,siteColor.a),.34)*contact);
  plate=over(plate,siteColor);
  plate=mix(plate,sea,.34*dots(u,.218));
  c=mix(c,plate,reveal);
  float boundary=stopper.x+.009;
  float paperEdge=s(433.,458.);
  c=mix(c,paper,paperEdge*smoothstep(-.0005,.0005,u.x-boundary));
  c=mix(c,ink,paperEdge*band(u.x-boundary,.002+.004*s(493.,520.),.0005));
  bg=c;
  vec4 car=texture(scene,u);
  car.rgb=mix(car.rgb,mix(ink,paper,smoothstep(.22,.705,luma(car.rgb/max(.001,car.a))))*car.a,reveal*.50);
  float stamp=s(506.,521.);
  car.rgb=mix(car.rgb,ink*car.a,.12*stamp);
  put(car);
}
