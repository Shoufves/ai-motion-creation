#version 330
in vec2 uv;
out vec4 finalColor;
uniform float f, focal, stopX;
uniform bool master,subtitles;
uniform vec2 stopper;
uniform vec2 datum,rotunda;
uniform mat2 plane;
uniform mat3 ctw;
uniform vec3 eye;
uniform sampler2D lamp,farCar,stemPic,petalPic,cityPic,mapPic,groundPic,railPic,letterPic;
uniform sampler2D beamPic,nightPic,facePic,printPic,valleyPic,skyPic,girlPic;
const vec2 plate=vec2(1600.,900.);
const vec3 dark=vec3(.024,.047,.294);
const vec3 pink=vec3(.977,.398,.498);
const vec3 paper=vec3(.976,.972,.952);
const vec2 glassMid=vec2(557.,418.);
const vec2 heart=vec2(531.,546.);

float cut(float a,float b,float x){return smoothstep(a,b,x);}
float e(float a,float b){return cut(a,b,f);}
float lum(vec3 c){return dot(c,vec3(.299,.587,.114));}
float box(float x,float a,float b,float feather){return cut(a-feather,a+feather,x)-cut(b-feather,b+feather,x);}
float inside(vec2 pt){
 return float(min(pt.x,pt.y)>0. && max(pt.x,pt.y)<1.);
}
float dust(vec2 q){
 vec3 t=fract(vec3(q.xyx)*.1031);
 t+=dot(t,t.yzx+33.33);
 return fract((t.x+t.y)*t.z)-.5;
}
mat2 turn(float a){float s=sin(a),c=cos(a); return mat2(c,s,-s,c);}
vec3 over(vec3 rgb,vec4 ink){return rgb*(1.-ink.a)+ink.rgb;}
vec3 petal(vec3 rgb,vec2 p,vec2 center,float size,float angle,float tilt){
 vec2 q=turn(-angle)*(p-center)/vec2(size,size*.54*tilt)+.5;
 vec4 art=texture(petalPic,q)*inside(q);
 return over(rgb,art);
}
vec4 branch(vec2 pt,vec2 root,float height,float angle){
 vec2 base=vec2(150.,938.);
 vec2 q=(turn(-angle)*(pt-root)/height+base)/vec2(1672.,941.);
 return texture(stemPic,q)*inside(q);
}
float lineSeg(vec2 p, vec2 a, vec2 b,float radius){
 vec2 u=p-a,v=b-a;
 float d=length(u-v*clamp(dot(u,v)/dot(v,v),0.,1.));
 return 1.-cut(radius-.99,radius+.99,d);
}
float ring(vec2 p){return length((p-glassMid)*vec2(1.05,.94));}
float branchAngle(){
 float gust=e(153.,169.)-.46*e(169.,189.);
 return .021*sin(f*.047)+.012*sin(f*.083)-.161*gust;
}
vec2 takeoff(){
 float d=e(0.,162.),s=e(156.,185.);
 vec2 edge=vec2(343.,683.)+turn(branchAngle())*vec2(232.,-182.);
 vec2 p=edge-vec2(29.*d-11.+126.*s,-14.*d);
 p-=vec2(598.,465.)+vec2(45.*d+38.*s,-16.*d-12.*s);
 return vec2(620.,455.)+p*(1.055+.016*d+.08*s);
}
vec3 firstLight(vec2 p){
 float drift=e(0.,162.);
 float spin=e(156.,185.);
 vec2 pt=(p-vec2(620.,455.))/(1.055+.016*drift+.08*spin)+vec2(598.,465.);
 pt+=vec2(45.*drift+38.*spin,-16.*drift-12.*spin);
 vec3 base=texture(lamp,pt/plate).rgb;
 // The long lens collects the train behind the three interruptions of the arcade.
 float nx=1033.+4.15*f;
 float lift=500.8-.211*(pt.x-1295.);
 vec2 q=vec2((pt.x-nx)/359.+1.,(pt.y-lift-1.6)/34.5+1.);
 float arc=box(pt.x,1043.,1072.,.65)+box(pt.x,1160.,1228.,.65)+box(pt.x,1291.,1560.,.65);
 vec4 train=texture(farCar,q)*(arc*inside(q));
 float line=pt.y-lift;
 float sleepers=box(line,0.,3.8,.72);
 base=mix(base,vec3(.655,.700,.814),arc*sleepers);
 base=mix(base,vec3(.537,.600,.729),arc*box(line,-1.1,1.5,.74));
 base=mix(base,vec3(.491,.574,.724),arc*box(line,-2.5,2.4,1.)*box(q.x,.012,.99,.011));
 base=over(base,train);
 float r=ring(pt);
 float power=.24+.15*drift+.28*e(26.,56.)+.34*e(150.,174.);
 float stage=f-27.-floor(r*.043)*3.04;
 float hot=cut(-1.,7.,stage)*(1.-cut(9.,54.,stage));
 vec3 lower=texture(lamp,(pt+normalize(pt-glassMid+vec2(.01))*3.6)/plate).rgb;
 float ridges=clamp(.20+3.14*(base.r-lower.r),.04,.75);
 float wave=hot*(.042+.39*ridges);
 base=mix(base,mix(dark*.69,base,power)+wave*paper,1.-cut(269.,280.,r));
 float blade=pt.x+.46*pt.y+145.*drift;
 base*=1.-.24*box(blade,917.,1084.,10.)*(1.-e(29.,90.));
 float gust=e(153.,169.)-.46*e(169.,189.);
 vec2 nearP=pt+vec2(29.*drift-11.+126.*spin,-14.*drift);
 vec2 root=vec2(343.,683.);
 vec4 flower=branch(nearP,root,.408,.021*sin(f*.047)+.012*sin(f*.083)-.161*gust);
 float wire=max(lineSeg(nearP,root,vec2(282.,742.),3.1),lineSeg(nearP,vec2(282.,742.),vec2(205.,853.),3.2));
 wire=max(wire,lineSeg(nearP,vec2(205.,853.),vec2(132.,918.),3.8));
 base=mix(base,dark,wire);
 flower.rgb*=.80+.2*e(30.,76.);
 return over(base,flower);
}

vec3 trainLight(vec2 p,float ink){
 float reveal=e(234.,300.);
 float rise=e(374.,469.);
 vec2 world=vec2((p.x-800.)*(.86+.14*reveal)+800.,p.y);
 world.x+=96.*(e(202.,426.)-.5);
 world.y-=55.*(1.-reveal);
 world.y+=704.*rise;
 world.x=(world.x-800.)*.89+800.;
 vec3 haze=texture(cityPic,world/plate).rgb;
 haze=mix(haze,vec3(.871,.894,.932),(1.-reveal)*cut(447.,553.,p.y));
 vec4 model=texture(railPic,uv);
 vec3 lit=over(haze,model);
 float value=clamp((lum(lit)-.054)*1.27,0.,1.);
 vec3 cool=mix(dark,vec3(.269,.395,.641),value);
 vec3 sun=mix(vec3(.065,.129,.373),paper,value);
 float shutter=p.x-(.23+.23*p.x/1600.)*p.y;
 float run=(f-217.)*18.;
 float slots=box(shutter+run,98.,887.,1.9)+box(shutter+run,1426.,1761.,2.2)+box(shutter+run,-622.,-438.,2.);
 vec3 near=mix(cool,sun,slots);
 float line=p.x+.49*p.y;
 float initial=mix(1760.,678.,e(242.,303.));
 float exit=e(395.,419.);
 float edge=initial-63.*e(289.,399.)-678.*exit;
 float slats=line+(f-337.)*3.55;
 float obstruction=box(slats,948.,1091.,3.4)+box(slats,1227.,1320.,2.7)+box(slats,1430.,1482.,2.2);
 float tint=cut(128.,1030.,p.y)*obstruction;
 float panel=1.-cut(edge-2.,edge+2.,line);
 vec3 district=mix(haze,mix(dark,vec3(.264,.354,.593),lum(haze)),max(panel*.9,tint*.90));
 vec3 car=over(district,model);
 car=mix(car,mix(dark,vec3(.498,.586,.847),lum(car)),obstruction*model.a*.92);
 if(f<436.)car=mix(car,paper,ink*panel);
 vec3 rgb=mix(near,car,reveal);
 if(f<360.)return rgb;
 // Inverse projection: the streets are a ground plane, with the pier and its cast shadow in register.
 vec3 ray=ctw*vec3((p.x-800.)/(1600.*focal),(450.-p.y)/(1600.*focal),1.);
 float travel=(-64.-eye.z)/min(-.01,ray.z);
 vec2 pos=eye.xy+ray.xy*travel;
 vec2 orth=plane*(pos-datum);
 vec2 tc=orth/plate;
 tc=1.-abs(mod(tc,2.)-1.);
 float tone=texture(mapPic,tc).r;
 vec3 deep=mix(dark,vec3(.48,.58,.79),clamp((tone-.047)*1.096,0.,1.));
 vec3 pale=mix(vec3(.69,.735,.793),paper,clamp((tone-.164)*1.224,0.,1.));
 float orbit=distance(orth,vec2(1260.,317.));
 float window=146.+576.*e(399.,507.)+96.*e(503.,554.);
 float exposure=1.-cut(window-1.8,window+1.8,orbit);
 vec3 map=mix(deep,pale,exposure);
 vec2 loc=((pos-vec2(44.,29.))*6.+800.)/1600.;
 float ballast=texture(groundPic,loc).r*inside(loc);
 map=mix(map,dark,ballast*mix(.74,.35,exposure));
 float aerial=cut(.08,.47,-ray.z)*e(364.,453.)*cut(-256.,6.,orth.y);
 float sweep=cut(0.,738.,p.y-1300.+2040.*e(366.,453.));
 vec3 plan=mix(district,map,aerial*sweep);
 rgb=over(plan,model);
 if(f<430.)rgb=mix(rgb,paper,ink*panel);
 if(f>=(master?434.:436.)){
   float lineY=450.-1080.*e(432.,455.);
   float m=p.x-stopX+mix(.23,0.,e(430.,475.))*(p.y-487.);
   float boundary=cut(0.,45.,p.y-lineY);
   float area=boundary;
   if(master){
     // The buffer's red enamel strikes the edge of the drum. The plate rises, then prints to the right.
     float edgeY=mix(916.,-198.,e(434.,449.));
     boundary=cut(-2.,7.,p.y-edgeY);
     area=cut(0.,65.,p.y-edgeY-.225*max(0.,m-26.));
     float travel=e(433.,438.);
     float traceY=mix(stopper.y,954.,travel);
     float ribbon=box(m,6.5,12.5,1.)*box(p.y,stopper.y-8.,traceY,2.);
     float contact=lineSeg(p,stopper,vec2(stopX+10.,stopper.y),2.2);
     float pulse=e(433.,435.)-e(438.,442.);
     rgb=mix(rgb,pink,max(contact,ribbon)*pulse);
   }
   vec3 bank=mix(vec3(.86,.895,.92),paper,tone);
   rgb=mix(rgb,bank,area*cut(26.,28.,m));
   rgb=mix(rgb,dark,boundary*box(m,14.,30.,1.2));
   rgb=mix(rgb,pink,boundary*box(m,7.,12.,.9));
   rgb=mix(rgb,dark,ink*boundary);
 }
 if(f>=498.){
   float aperture=e(519.,572.);
   vec2 q=p-rotunda;
   float radius=105.+1546.*aperture;
   float r=length(q);
   float blade=(1.-cut(1.,3.,abs(r-radius)))*e(498.,513.);
   rgb=mix(rgb,paper,blade);
   float stroke=box(r,radius-21.,radius-13.,1.2)*e(506.,524.);
   rgb=mix(rgb,pink,stroke);
   vec2 glass=q/(.21+2.91*aperture)+glassMid;
   vec3 cavity=texture(lamp,glass/plate).rgb;
   float cover=(1.-cut(radius-21.,radius-19.,r))*e(510.,534.);
   rgb=mix(rgb,mix(dark,cavity,.99-.65*e(542.,573.)),cover);
 }
 return rgb;
}

vec3 tram(vec2 p,float ink){
 vec3 rgb=dark;
 if(f<=190.)rgb=firstLight(p);
 if(f>=170.){
   vec3 rail=trainLight(p,ink);
   float edge=p.x+.24*p.y-(2050.-2430.*e(168.,191.));
   rgb=mix(rgb,rail,cut(48.,64.,edge));
   rgb=mix(rgb,dark,.97*box(edge,-173.,74.,12.));
   rgb=mix(rgb,vec3(.265,.334,.60),box(edge,23.,46.,4.));
 }
 if(f>=161. && f<263.){
   float s=e(161.,196.);
   float exit=e(218.,262.);
   vec2 first=mix(takeoff(),vec2(859.,357.),e(161.,181.));
   float x=first.x-614.*e(179.,201.)+410.*e(194.,224.)+1120.*exit;
   float y=first.y+138.*e(183.,216.)-166.*exit+23.*sin((f-184.)*.095)*s;
   float tilt=.19+.81*abs(cos((f-216.)*.091));
   rgb=petal(rgb,p,vec2(x,y),39.+120.*s-60.*exit,.36*sin(.119*f)-.41*exit,tilt);
 }
 return rgb;
}

float printRose(vec2 p,vec2 center,float scale,float a){
 vec2 q=(heart+turn(-a)*(p-center)/scale)/vec2(1672.,941.);
 return texture(printPic,q).r*inside(q);
}

vec3 electricSun(vec2 p,float ink){
 float open=e(569.,601.);
 float bow=.021*sin(.122*f)+.084*e(592.,644.)-.158*e(642.,680.);
 vec2 pt=(p-vec2(348.,550.))/(1.12-.119*e(565.,635.)+.059*e(641.,687.))+vec2(348.,550.);
 vec3 base=texture(beamPic,pt/plate).rgb;
 vec2 u=pt-vec2(351.,552.);
 float shell=max(0.,u.x);
 float slot=abs(u.y+.365*shell);
 float sector=1.-cut(67.+.273*shell,73.+.273*shell,slot);
 float glass=cut(338.,365.,pt.x)*cut(.34,.92,base.r)*sector;
 float reach=1.-cut(0.,32.,length(u*vec2(1.,.84))-1420.*e(565.,584.));
 float gate=reach*(1.-cut(3.,6.,slot-68.-.314*shell*open));
 vec3 evening=texture(nightPic,pt/plate).rgb;
 base=mix(evening,base,gate);
 // Both edges of the penumbra originate in the calyx. Its angular velocity follows the branch.
 float dx=pt.x-423.;
 float drift=dx*(.190+.081*sin(.048*f)+bow*.76+.327*e(640.,674.));
 float dy=pt.y-527.+drift;
 float spread=21.+max(0.,dx)*(.155+.013*sin(f*.094));
 float cone=(1.-cut(spread-1.,spread+1.,abs(dy)))*cut(-6.,30.,dx);
 cone*=gate*glass;
 base=mix(base,vec3(.061,.160,.512),cone*.42);
 vec2 top=vec2(381.,571.);
 float wire=max(lineSeg(pt,top,vec2(365.,612.),1.55),lineSeg(pt,vec2(365.,612.),vec2(400.,660.),1.6));
 wire=max(wire,lineSeg(pt,vec2(400.,660.),vec2(397.,733.),1.7));
 float a=length(turn(.69)*(pt-vec2(384.,650.))/vec2(8.,20.));
 float b=length(turn(-.88)*(pt-vec2(414.,701.))/vec2(7.,23.));
 wire=max(wire,1.-cut(.95,1.1,min(a,b)));
 base=mix(base,dark,wire);
 vec4 flower=branch(pt,top,.111,bow);
 flower.rgb*=.63+.36*e(566.,584.);
 base=over(base,flower);
 float exit=cut(0.,29.,1480.*e(647.,682.)-pt.x+181.);
 if(f>=578.)base=mix(base,dark,ink*(1.-exit));
 return base;
}

vec3 portrait(vec2 p,float ink){
 float gust=sin(.088*f-p.y*.006);
 vec2 q=p;
 q.x+=5.91*gust*(1.-cut(31.,433.,p.x))*cut(10.,577.,p.y);
 q.x+=1.66*sin(.093*f-.024*p.x)*cut(26.,170.,p.y)*(1.-cut(172.,228.,p.y))*box(p.x,388.,893.,39.);
 // One glint tracks the moving light; preserve the painted upward gaze.
 float eyeArea=box(p.x,522.,658.,15.)*box(p.y,201.,262.,9.);
 q.xy+=vec2(-2.4,2.7)*eyeArea*e(738.,782.);
 vec3 base=texture(facePic,q/plate).rgb;
 float filament=389.+396.*e(689.,760.);
 float pearl=1.-cut(.5,5.5,length((p-vec2(604.,221.))*vec2(1.,1.6)));
 base+=vec3(.118,.130,.092)*eyeArea*(1.-cut(2.,29.,abs(p.x+.25*(p.y-209.)-filament)));
 base=mix(base,paper,.82*pearl*e(693.,736.));
 float lift=e(678.,752.);
 float launch=e(761.,808.);
 float rise=e(664.,807.);
 float strand=p.x-331.+.38*(p.y-301.);
 vec2 lens=vec2(p.x+7.*exp(-pow(abs(strand+4.)/13.,2.))+35.*pow(max((p.x-695.)/195.,0.),2.),
                p.y+18.*exp(-pow(abs(strand+13.)/21.,2.))-27.*pow(max((p.x-718.)/228.,0.),2.));
 float feather=dust(floor(p))*2.1;
 vec2 center=vec2(-250.+379.*lift+73.*rise+133.*launch,
                  873.-165.*lift-59.*rise-55.*launch);
 float bend=max(0.,p.x-center.x-196.);
 lens+=vec2(.94,-.17)*bend*cut(0.,171.,bend)*(1.-e(768.,797.));
 lens.y+=.285*min(0.,lens.y-center.y+135.)*(1.-.73*e(772.,799.));
 float density=printRose(lens+vec2(feather,.8*feather),center,1.08+.16*rise+.088*launch,-.043+.146*rise-.114*launch);
 density*=(1.-.24*cut(781.,886.,p.x))*cut(.07,.29,base.r);
 density*=.85+.14*exp(-pow(abs(p.y-670.)/251.,2.));
 float pigment=texture(skyPic,(q+vec2(219.,-41.))/plate).r;
 vec3 shadow=base*vec3(.075,.178,.429)+vec3(.019,.025,.063)*feather;
 shadow+=vec3(.092,.094,.173)*(pigment-.46);
 base=mix(base,shadow,density);
 float blade=p.x-.61*p.y;
 float lampOn=1.-cut(0.,35.,blade+574.-2230.*e(661.,716.));
 float alum=1.-cut(.0,155.,abs(blade+470.-2230.*e(661.,716.)));
 base*=.46+.54*lampOn;
 base+=vec3(.036,.067,.092)*alum;
 float exit=cut(0.,156.,p.x-977.-840.*e(785.,803.));
 return mix(base,paper,ink*exit*float(f>=710.));
}

vec3 projectedSky(vec2 p,float ink){
 vec4 valley=texture(valleyPic,uv);
 float screen=valley.a;
 float race=e(796.,839.);
 float swell=e(837.,882.);
 float flush=e(860.,899.)-e(933.,970.);
 float rev=e(889.,948.);
 float pull=e(930.,997.);
 float negative=e(867.,897.)-e(930.,963.);
 float finish=e(1007.,1017.);
 float clear=cut(0.,49.,2245.*finish-p.x-.22*p.y);
 // The wall's three physical ribs break the contour but leave cloud pigment in place.
 float line=p.x+.044*(800.-p.y);
 float a=box(line,483.,515.,1.0);
 float b=box(line,832.,929.,1.0);
 float c=box(line,1318.,1387.,1.0);
 float fold=(-25.*a+88.*b+43.*c)*(1.-negative)*(1.-clear);
 vec2 mapped=p+vec2(fold,-fold*.49);
 vec2 center=vec2(318.,610.)+vec2(627.,-312.)*race+vec2(116.,-41.)*swell;
 center+=vec2(335.,463.)*flush+vec2(76.,-58.)*rev+vec2(247.,75.)*pull;
 float scale=1.146+.173*race+.039*swell+1.413*flush-.087*rev;
 float rotation=-.023*race+.051*sin(.043*f)-.095*flush;
 float shape=printRose(mapped,center,scale,rotation);
 float lampRadius=1045.+79.*race+283.*swell+178.*pull;
 float spot=1.-cut(lampRadius-5.,lampRadius+5.,distance(p,vec2(1370.,226.)));
 spot=mix(spot,1.,clear);
 vec3 cotton=texture(skyPic,uv).rgb;
 float t=lum(cotton);
 vec3 bright=mix(cotton,mix(vec3(.525,.619,.889),paper,t),.49);
 vec3 royal=mix(vec3(.011,.021,.243),vec3(.091,.209,.540),t);
 vec3 normal=mix(bright,royal,shape*(1.-clear));
 normal*=1.-.32*(a+b+c)*(1.-negative)*(1.-clear);
 vec3 restored=mix(cotton,mix(vec3(.071,.194,.52),paper,t),.41);
 normal=mix(normal,restored,clear);
 vec3 day=mix(valley.rgb,normal,spot*screen);
 vec3 unexposed=mix(vec3(.945,.938,.905),vec3(.132,.202,.404),lum(valley.rgb));
 vec3 silver=mix(unexposed,mix(dark,vec3(.20,.296,.568),cut(.39,.98,t)),shape);
 float terrace=texture(groundPic,uv).g;
 vec3 slab=mix(dark,vec3(.39,.51,.76),lum(valley.rgb));
 slab=mix(slab,paper,cut(.74,.93,lum(valley.rgb)));
 slab=mix(slab,pink,cut(.061,.19,valley.r-valley.g));
 silver=mix(silver,slab,terrace);
 vec3 rgb=mix(day,silver,negative);
 // Wind bends only the free hair and skirt. Foot contacts never move during either exposure.
 vec2 v=(p-vec2(641.,760.))*(911./125.)+vec2(1184.,931.);
 float reach=1.-cut(40.,1170.,v.x);
 float gust=sin(.101*f+.0061*v.x);
 float hair=1.-cut(323.,489.,v.y);
 v.y+=reach*gust*(29.+27.*hair)+reach*21.*sin(.061*f+.009*v.x);
 v.x+=reach*12.*sin(.076*f-.014*v.y);
 vec2 st=v/vec2(1672.,941.);
 vec4 girl=texture(girlPic,st)*inside(st);
 float ground=1.-cut(.16,1.,length((p-vec2(639.,760.))/vec2(19.,2.1)));
 rgb=mix(rgb,dark,.42*ground);
 // Open the skyline just under her windblown hair. Edges are sampled from the same deformed matte.
 vec2 edge=vec2(10.,10.)/vec2(1672.,941.);
 float rim=max(texture(girlPic,st+vec2(edge.x,0.)).a,texture(girlPic,st-vec2(edge.x,0.)).a);
 rim=max(rim,max(texture(girlPic,st+vec2(0.,edge.y)).a,texture(girlPic,st-vec2(0.,edge.y)).a));
 float shoulders=1.-cut(655.,734.,p.y);
 float burn=cut(0.,24.,365.*(e(868.,888.)-e(937.,955.))-p.x+434.-.37*(p.y-609.));
 float shade=exp(-dot((p-vec2(577.,667.))/vec2(158.,74.),(p-vec2(577.,667.))/vec2(158.,74.)));
 rgb=mix(rgb,vec3(.055,.153,.364),(.27*shade+.68*rim*inside(st))*shoulders*(1.-negative)*cut(.39,.81,lum(rgb)));
 vec3 silhouette=mix(dark,paper,cut(.27,.66,shape));
 silhouette=mix(silhouette,vec3(.38,.52,.79),.58*(1.-cut(.04,.34,lum(girl.rgb))));
 girl.rgb=mix(girl.rgb,silhouette*girl.a,burn);
 rgb=over(rgb,girl);
 if(f>=802. && f<954.){
   float width=e(864.,897.)-e(922.,949.);
   float rule=box(p.y,443.5,446.5,.87)*box(p.x,414.,414.+1051.*width,1.);
   if(subtitles)rgb=mix(rgb,pink,rule);
   float retire=1.-cut(0.,119.,p.x-1660.+1810.*e(928.,951.));
   float shadow=1.-cut(.46,.54,mix(spot*screen,1.,negative)*(1.-shape));
   vec3 color=mix(dark,paper,shadow);
   rgb=mix(rgb,color,ink*retire);
 }else if(f>=954.){
   rgb=mix(rgb,dark,ink);
 }
 return rgb;
}

void main(){
 vec2 p=uv*plate;
 float ink=texture(letterPic,uv).r;
 vec3 rgb=dark;
 if(f<556.)rgb=tram(p,ink);
 if(f>=549. && f<690.){
   vec3 ray=electricSun(p,ink);
   // The glass turns edge-on in the housing. Retain the Fresnel rings through the rotation.
   if(f<574.){
     float side=e(555.,572.);
     float enter=e(548.,555.);
     vec2 center=mix(rotunda,vec2(346.,550.),side);
     vec2 scale=mix(vec2(.21+2.91*e(519.,572.)),vec2(.042,.252),side);
     vec2 q=(p-center)/scale+glassMid;
     float r=ring(q);
     float pupil=mix(472.,271.,e(552.,567.));
     float disk=(1.-cut(pupil-2.5,pupil+2.5,r))*(1.-e(568.,574.));
     vec3 optic=texture(lamp,q/plate).rgb;
     optic=mix(dark,optic,.85-.42*e(552.,563.)+.57*e(562.,571.));
     optic+=vec3(.16,.15,.12)*(1.-cut(2.,25.,abs(r-258.)))*e(559.,567.);
     rgb=mix(rgb,mix(ray,optic,disk),enter);
   }else rgb=ray;
 }
 if(f>=662. && f<797.){
   vec3 face=portrait(p,ink);
   float knife=p.x-.61*p.y+582.-2260.*e(662.,690.);
   rgb=mix(face,rgb,cut(-3.,3.,knife));
 }
 if(f>=797.)rgb=projectedSky(p,ink);
 if(f>=661. && f<854.){
   float pass=e(657.,708.);
   float slow=e(707.,801.);
   float rise=e(758.,841.);
   float fall=e(797.,818.);
   vec2 pt=vec2(429.+626.*pass+379.*slow+227.*rise+29.*sin(f*.051),
                519.+218.*e(662.,696.)-180.*e(696.,735.)-229.*slow-294.*rise+27.*sin(f*.084));
   float size=12.+54.*pass-47.*fall;
   float angle=-.63+.49*sin(.073*f);
   float turn=.21+.79*abs(cos(f*.072));
   vec3 flying=petal(rgb,p,pt,size,angle,turn);
   float knife=p.x-.61*p.y+582.-2260.*e(662.,690.);
   float body=cut(.06,.46,texture(facePic,uv).r)*(1.-cut(-3.,3.,knife))*(1.-e(704.,712.));
   rgb=mix(flying,rgb,body);
 }
 float grain=.027*dust(floor(p)+mod(floor(f/3.),31.));
 finalColor=vec4(rgb+grain,1.);
}
