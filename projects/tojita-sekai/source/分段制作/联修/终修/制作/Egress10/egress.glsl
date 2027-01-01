uniform sampler2D choir,limbus,lid,sclera,back,profile,intaglio,pilot,vault;
// A single seam folds the last sung plate over itself.
vec3 tessera(vec2 p, float t) {
 vec2 at=turn(-.26)*p*(.31-.10*t)+vec2(.29,.48-.11*t);
 float g=value(texture(district,mirrorUV(at)).rgb);
 vec3 land=ocean((turn(-.4)*p)*.39+vec2(.4,.56-t*.1));
 return mix(ceramic(land,.14),mix(indigo,ice,g),.47*ease(.57,.94,land.r));
}
vec3 imprint(vec2 p){
 float t=unit((f-11655.)/35.), b=ratchet((f-11655.)/8.78);
 float r=tooth(p);
 float bend=.32*p.x*p.x+.073*p.x;
 float e=p.y+.151-.146*t-bend*ease(.05,.94,t)+r*ease(0.,.19,t);
 float reach=(.012+.97*t+.039*b)*max(.04,1.-.32*abs(p.x));
 float face=texture(choir,uv(p)).r;
 vec3 c=vec3(face)+vec3(.005,.017,.068)*(.4+.55*field(p))*(1.-face);
 float tear=abs(e)-reach+(.13*p.x+.047*sin(3.21*p.x+1.76))*ease(.02,.55,t);
 float edge=thin(tear,.004+.009*t);
 vec2 x=p-vec2(.36*sign(e)*(1.-t),0.);
 vec3 sky=mix(indigo,dust(x,t*130.)+vec3(.01,.038,.099),.7);
 vec3 a=tessera(x,t);
 float h=e+.037*p.x-.09*p.x*p.x+r*.25;
 float fold=abs(h)-(.011+.57*t*t)*max(.1,1.-.75*p.x*p.x);
 vec4 city=crop(arcade,vec2(.5+x.x*.46,.13+abs(h)*.50+fold*.21+.14*t));
 a=mix(a,mix(ice,ceramic(city.rgb,.1),.85),city.a*.91);
 a=mix(a,mix(indigo,ivory,1.-value(a)),.91*cut(.037-abs(tear+.052)));
 a=mix(a,sky,cut(-fold));
 a+=vec3(.33,.75,.93)*thin(fold,.006)+streak(vec2(p.x-.66+.85*t,h),.12);
 c=mix(c,a,cut(-tear));
 c=mix(c,mix(milk,rose,ease(.29,.31,t)*cut(p.x)),edge);
 c=mix(c,milk-c,cut(tear+.056)*cut(.024-tear)*face);
 c+=vec3(.05,.32,.56)*thin(tear-.023,.003);
 return c;
}
// In the two shores the submerged world and the eyelid share one axis.
vec3 glassEye(vec2 p, float t, float openEye, float pupil, float foil){
 float y=1./max(.055,openEye);
 vec2 ep=p*vec2(1.,y);
 vec2 z=ep*vec2(.43,.86)+vec2(.492,.474);
 vec4 white=crop(sclera,z), eyelid=crop(lid,z);
 float j=tooth(p);
 vec3 ground=mix(indigo,blue,.2+.3*field(p*.44))+dust(p,f)*.53;
 vec3 cliff=tessera(ep*.84+vec2(.06*t,-.16*t),t*.43);
 float seam=ep.y+.07-.34*p.x*p.x+j;
 float rim=abs(seam)-.48*(1.-p.x*p.x);
 vec4 ln=crop(arcade,vec2(.49+.38*p.x-.06*t,.015+max(0.,rim*.94+.11)));
 float layer=clamp(-seam*3.,0.,1.);
 cliff=mix(cliff,ivory,ln.a*.3);
 vec3 color=mix(ground,cliff,.8*ease(-.1,.06,rim));
 color=mix(color,mix(blue,ice,1.-value(cliff)),.8*cut(.026-abs(rim-.076)));
 vec3 shell=mix(white.rgb*vec3(.84,1.,1.),milk,.62);
 vec2 a=(p-vec2(.026-.075*t,-.02+.041*t))/pupil;
 float R=length(a),phi=atan(a.y,a.x);
 vec2 v=turn(t*.76)*a;
 vec4 petals=crop(limbus,v*.5+.5);
 vec3 tissue=mix(cobalt,aquamarine,ease(.08,.51,petals.g));
 tissue=mix(tissue,milk,.9*ease(.5,.9,petals.r));
 float split=sin(phi*7.+.52+.4*R);
 vec3 land=tessera(turn(.4)*a*.66+vec2(.5*t,t*.21),t);
 tissue=mix(tissue,land,.62*cut(split-.12+.54*t));
 tissue=mix(tissue,rose,.43*ease(.21,.1,abs(split))*cut(.6-a.y));
 shell=mix(shell,mix(blue,tissue,petals.a),cut(.989-R));
 vec3 body=indigo*.6+dust(p*1.4,f);
 vec4 wall=crop(arcade,vec2(.5+a.x*.91+.16*t,.2+a.y*1.4+.22*t));
 body=mix(body,ceramic(wall.rgb,.14),wall.a*.68);
 body+=streak(a*vec2(1.,1.7)-vec2(.08,.07),.146+foil*.23);
 shell=mix(shell,body,cut(.396+foil*.04-R));
 shell+=ivory*(thin(R-.411,.009)+thin(R-.72,.004))*.66;
 shell=mix(shell,milk,cut(.085-length(a+vec2(.291,.29))));
 color=mix(color,shell,white.a);
 color=mix(color,mix(ink,ice,cut(-seam)*.24),eyelid.a);
 color+=ice*thin(rim,.004)*.6;
 return color;
}
vec3 windowPlate(vec2 p){
 float t=unit((f-11690.)/35.);
 float roll=.39*(1.-ease(0.,1.,t))-.06;
 vec2 z=turn(roll)*(p-vec2(.04,-.05+.06*t))*(.975-.21*t);
 vec3 c=glassEye(z,t,.47+.53*ease(.0,.73,t),.25+.118*t,0.);
 float edge=p.y+.22-.48*pow(abs(p.x),1.44)-.47*t+tooth(p)*.62;
 vec4 plume=crop(vault,uv(turn(.12)*p*.79+vec2(0.,.18-.48*t)));
 c=mix(c,ceramic(plume.rgb,.1),plume.a*cut(edge));
 c+=streak(vec2(p.x-.026+.12*t,p.y+.03-.07*t),.085+.038*hit(fract(t*4.)));
 return c;
}
vec3 witness(vec2 p){
 float t0=f-11725.;
 int beat=int(min(4.,floor((t0+.25)/13.17)));
 float k=unit((t0-13.15*float(beat))/13.15);
 // Keep the first five frames of the fracture. The last exposure spans 18, not 13 frames.
 if(beat==4 && f>11782.){
    float a=(f-11782.)/13.;
    k= .33460076+.66539924*a+.323193*a*(1.-a)*(1.-a);
 }
 float t=.81*ease(-.23,1.29,k)+.19*k;
 vec3 c=vec3(0.);
 if(beat==0){
   vec2 q=turn(-.38+.31*t)*p*(.69-.46*t)+vec2(.018,.014);
   c=glassEye(q,1.+t*.5,1.,.43+.07*t,t);
   vec4 g=crop(arcade,uv(turn(.28)*p*.8+vec2(-.23+.3*t,.01+.34*t)));
   c=mix(c,g.rgb,g.a*ease(.6,.1,p.y)*.79);
 } else if(beat==1){
   vec2 m=p-vec2(-.27-.11*t,-.115-.06*t);
   vec2 z=m*vec2(-.425,.755)/(1.11+t*.52)+vec2(.477,.442);
   vec3 girl=texture(profile,z).rgb;
   float mask=ease(.102,.233,girl.r);
   c=tessera(p+vec2(.8*t,0.),t);
   c=mix(c,indigo+blue*.21,ease(.73,.19,value(c)));
   vec3 cel=mix(ink,milk,ease(.26,.91,girl.g));
   cel=mix(cel,rose,.13*ease(.39,.23,m.y));
   c=mix(c,cel,mask);
   float arc=m.y-.087*m.x+.23*m.x*m.x;
   c+=.57*streak(vec2(m.x+.005,arc-.002),.023+.009*ease(.71,.99,k));
   c+=ice*thin(arc,.002)*.33*ease(.08,.28,abs(m.x));
 } else if(beat==2||beat==3){
   bool close=beat==3;
   vec2 q=p-vec2(.53-.23*t,-.075+.07*t);
   float rad=length(q);
   c=mix(indigo,cobalt,.38)+dust(p*.68,f);
   vec4 mountain=crop(billow,vec2(.5+.45*p.x,.32+.57*p.y+.08*t));
   c=mix(c,ceramic(mountain.rgb,.14),mountain.a*ease(.83,.21,p.x));
   vec3 sea=tessera(turn(-.47)*q*(close?.55:.98),t);
   float gap=q.x-.13*q.y+tooth(p);
   c=mix(c,sea,cut(gap)*(.5+.4*t));
   vec2 m=close ? (p-vec2(-.087+.078*t,-.077))*vec2(.138,.323)/(1.+.38*t)+vec2(.904,.534) :
   (p-vec2(.42-.025*t,-.043-.034*t))*vec2(.385,.90)/(1.+.16*t)+vec2(.909,.512);
   vec4 arm=crop(back,m);
   vec3 silk=mix(ink,ivory,ease(.25,.97,arm.b)*(1.-ease(.65,.699,m.x)));
   silk=mix(silk,mix(blue,rose,ease(.2,.85,arm.r)),.17*(1.-ease(.65,.716,m.x)));
   float flick=gap-.16+.057*t;
   c=mix(c,silk,arm.a);
   float line=close?.068-.104*t:.409-.034*t;
   c=mix(c,mix(rose,milk,step(0.,q.x)),cut(.009-abs(gap-line)));
   c+=streak(vec2(gap-line,q.y),.061+.049*t+.087*(close?ease(.64,.84,t):0.));
   c+=milk*.53*thin(rad-.29-.28*t,.002);
 } else {
   vec2 z=turn(-.25+.22*t)*p;
   float a=atan(z.y,z.x),sector=floor((a+pi)*1.90986);
   float delta=t*t*(.16+.62*seed(sector));
   z*=1.-delta;
   c=glassEye(z,.84+.28*t,1.,.44+t*.48,t);
   float strip=z.y+.22*z.x*z.x;
   c+=streak(vec2(z.x,strip),.144+.45*t);
 }
 return c;
}

// Folded cross-sections of the printed firmament. Texture coordinates follow each rim.
vec3 sidePlate(vec2 st, float i,float t){
 vec3 pigment=textureLod(intaglio,mirrorUV(st),clamp(log2(3.4*1920./W)-1.24,0.,2.3)).rgb;
 
 float l=clamp(.02+.83*pigment.r+.13*field(st*2.),0.,1.);
 float negative=mod(i,2.);
 
 vec3 c=mix(indigo,cobalt,ease(.12,.63,l));
 c=mix(c,ice,.68*ease(.47,.74,l));
 c=mix(c,milk,ease(.62,.9,l));
 if(negative>.5)c=mix(ivory,blue,ease(.08,.77,pigment.r+.16));
 if(i==3.||i==6.)c=mix(indigo,rose,ease(.29,.77,l));
 c=mix(c,mix(milk,cobalt,.87*negative),ease(.15,.62,pigment.g));
 c=mix(c,mix(blue,ivory,ease(.134,.95,pigment.b)),ease(.04,.32,pigment.b)*(.75+.24*step(2.,i)));
 return c;
}
vec3 shutters(vec2 p){
 float n=(f-11795.)/13.16;
 float travel=.74*ratchet(n)+n*.26;
 float t=unit(n/5.35);
 vec2 pole=vec2(.26*sin(t*2.*pi),.18*sin(t*2.*pi-.4));
 vec2 z=turn(.53*t-.92*sin(pi*t))*(p-pole);
 vec3 c=indigo+dust(z+vec2(.08*t,0.),f);
 vec4 cliffs=crop(vault,uv(z*.55+vec2(-.34+.57*t,.16)));
 c=mix(c,ceramic(cliffs.rgb,.3),cliffs.a*.8);
 for(int i=7;i>=0;--i){
  float u=float(i);
  float depth=.88+u-travel;
  if(depth<.042)continue;
  float side=mod(u,2.)*2.-1.;
  float tilt=(i==1?1.32:(i==2?-.41:(i==4?.78:(i==6?-.73:.19))));
  vec2 q=turn(tilt+.17*depth)*z*depth;
  q.y*=side;
  float l=q.x;
  vec2 view=q*vec2(.268,.37)/(.71+.88*depth);
  vec2 brush=vec2(.49+.041*sin(u+.32),.49)+view;
  vec3 trace=textureLod(intaglio,brush,1.15).rgb;
  float j=tooth(q)*1.65;
  float ridge=.154+.095*seed(u+.1)+.34*l*l/(1.+l*l)+.046*sin(l*3.+u)+j;
  if(i==0||i==5)ridge+=.24-.60*sqrt(l*l+.02);
  if(i==2||i==4)ridge+=.065+.18*l-.155*l*l;
  float d=q.y-ridge+.104*trace.b+.034*trace.g;
  float k=q.y-ridge;
  vec2 st=brush;
  vec2 ast=vec2(.51,.53)+turn(.19*u)*view*vec2(1.,1.21);
  vec3 top=texture(skerry,clamp(ast,vec2(.002),vec2(.998))).rgb;
  vec3 photosilk=mix(indigo,cobalt,ease(.11,.84,trace.r));
  photosilk=mix(photosilk,mix(aquamarine,milk,ease(.3,.79,trace.g)),ease(.14,.54,trace.g));
  photosilk=mix(photosilk,ice,trace.b*.56);
  vec3 print=photosilk;
  if(i==0||i==2||i==5)print=mix(ceramic(top,.06),photosilk,ease(.28,.06,top.r)*.72);
  if(i==7||i==3)print=mix(photosilk,rose,.82*ease(.32,.71,trace.g));
  vec4 cumulus=crop(billow,ast+vec2(-.028,.24));
  vec3 foam=mix(cobalt,mix(aquamarine,milk,ease(.37,.78,cumulus.g)),ease(.22,.72,cumulus.g));
  print=mix(print,foam,cumulus.a*(.29+.52*step(0.,side)));
  print=mix(print,rose,cut(trace.g-.54)*.31*step(.5,side));
  float backWidth=.048+.066*seed(u+.2)+.05*sin(l*1.57+.3);
  float face=cut(k-backWidth+.06*trace.b);
  vec3 nocturne=mix(indigo,aquamarine,trace.g);
  vec3 flip=mix(nocturne,ice,ease(.29,.69,trace.b)*(.79-.18*side));
  vec3 fill=mix(flip,print,face);
  fill=mix(fill,ivory,cut(.007-d)*.95);
  fill+=mix(rose,ivory,step(0.,side))*thin(k-.021,.005);
  c*=1.-.6*ease(-.065,.001,d)*ease(4.,2.,depth);
  c=mix(c,fill,cut(d)*ease(4.,2.45,depth));
 }
 float gleam=1.-ease(0.,.41,t);
 c+=gleam*streak(z,.168+.06*hit(fract(n)));
 return c;
}
vec3 departure(vec2 p){
 float t=unit((f-11866.)/70.);
 // Each kick buys travel, not a transient displacement. The two banks are at different depths.
 const float attack[13]=float[13](11866.,11871.,11879.,11892.,11897.,11904.,11907.,11913.,11916.,11919.,11925.,11928.,11931.);
 const float weight[13]=float[13](.97,.72,1.43,1.67,.89,1.04,.82,1.28,.86,1.04,1.44,.56,1.48);
 float run=0.,late=0.;
 for(int j=0;j<13;++j){
   float dt=f-attack[j];
   run+=weight[j]*ease(-.86,2.25,dt);
   late+=weight[j]*ease(.08,3.94,dt);
 }
 float lock=.22*ease(11865.,11904.,f)+.78*unit(run/6.72);
 float climb=unit((run-7.54)/6.66);
 float soar=.28*ease(11908.,11937.,f)+.72*climb;
 vec2 q=turn(.63-.53*lock+.26*soar)*(p-vec2(-.17+.21*lock,.14-.21*lock));
 float dy=q.y+.049*q.x*q.x;
 float gap=.45*(1.-lock)+.092-.064*ease(11902.,11913.,f)+.89*pow(soar,2.);
 float index=dy<0.?-1.:1.;
 float absY=abs(dy);
 float seedGap=gap-.18*q.x*q.x;
 float rim=absY-seedGap+tooth(q)*1.1;
 vec3 c=indigo*.78+dust(q,f);
 float sweep=.20*unit((f-11865.)/34.)+.8*unit(run/5.68);
 float reach=.9-.42*lock+.23*soar;
 float bearing=-.14-.085*sin(t*pi)-.18*soar*soar;
 vec2 fingertip=vec2(-.365+.353*sweep+.118*unit((run-5.)/3.82)+1.93*pow(soar,3.),
                     -.043+.08*(1.-sweep)-.42*soar*soar);
 vec2 z=turn(bearing)*(q-fingertip);
 vec2 m=z*vec2(1.,1.776)/reach+vec2(.947,.316);
 m.y+=.013*ease(.49,.185,m.x)*sin(13.*t+6.*m.x);
 float silhouette=texture(pilot,m).r*inside(m);
 vec3 fire=mix(ice,milk,.66+.25*ease(.36,.91,m.x));
 c=mix(c,fire,silhouette);
 vec2 a=vec2(q.x,index*(dy-index*gap));
 float l=.49+q.x*.33+(.22+run*.062+t*.085)*index;
 vec3 tex=textureLod(intaglio,mirrorUV(vec2(l,.48-.61*a.y)),.38).rgb;
 vec3 shore=sidePlate(vec2(l,.62-.71*a.y),index>0.?0.:1.,t);
 vec4 cloud=crop(billow,vec2(a.x*.46+.46+.019*late*index,.30+absY*.64-.207*lock));
 shore=mix(shore,ceramic(cloud.rgb,.05),cloud.a*.72*ease(.01,.22,absY));
 float scar=rim+.029*tex.b;
 vec3 rock=mix(ink,ivory,ease(.18,.72,tex.g+tex.b*.73));
 shore=mix(rock,shore,cut(rim-.067+.013*tex.r));
 // Rapid cuts are struck into the moving sky sheets, never into the central negative.
 float drive=.061*max(0.,run-5.68);
 vec3 design=textureLod(intaglio,vec2(.36+.28*q.x+.06*index+.097*sin(drive*5.),
                       .69-.67*rim-.19*index+.105*cos(drive*3.)),.8).rgb;
 for(int i=0;i<13;i++){
   float strike=float(i),dt=f-attack[i];
   if(dt<0.||dt>9.)continue;
   float side=mod(strike,2.)*2.-1.;
   float trail=.69*ease(-.8,2.8,dt)+.31*ease(-.5,8.6,dt);
   float w=.2+.122*mod(strike,3.);
   float r=scar+.18*q.x*side-.87*trail+tooth(q*2.)*.64;
   float v=unit(.12+design.g*.84+design.b*.56+design.r*.31);
   vec3 tint=(i==0||i==3||i==6)?vec3(.043,.15,.65):
               ((i==1||i==4||i==8)?vec3(.024,.67,.83):vec3(.9,.194,.344));
   float coat=cut(w-abs(r))*cut(side*dy)*ease(9.,5.,dt)*(i<5?.63:1.);
   vec3 reverse=mix(tint,indigo,ease(.31,.74,v));
   reverse=mix(reverse,milk,ease(.47,.82,design.g+.26*design.r));
   reverse+=ice*.31*thin(r-w*.82,.011);
   shore=mix(shore,reverse,coat*.94);
 }
 float ridgeInk=mix(.009,.018,ease(11903.,11918.,f));
 shore=mix(shore,mix(ice,ivory,step(0.,dy)),cut(ridgeInk-scar));
 shore=mix(mix(indigo,blue,.43+tooth(q)*21.),shore,ease(.001,.065,absY));
 c=mix(c,shore,cut(scar));
 if(f>11908.)c=mix(c,fire,silhouette*ease(11908.,11917.,f));
 float s=ease(11882.,11894.,f)*(1.-ease(11900.,11912.,f));
 float flare=ease(11927.,11936.,f);
 c+=s*streak(q-vec2(.054,0.),.086);
 c+=flare*streak(q,.74);
 return mix(c,ivory,ease(.82*flare+.003,.002,length(q*vec2(.68,1.))));
}
void main(){
 vec2 p=gl_FragCoord.xy*2./W-vec2(1.,.5625);
 vec3 a;
 if(f<11690.)a=imprint(p);
 else if(f<11725.)a=windowPlate(p);
 else if(f<11796.)a=witness(p);
 else if(f<11866.)a=shutters(p);
 else a=departure(p);
 a+=vec3(.029)*paper(p*3.75);
 col=vec4(clamp(a,0.,1.),1.);
}
