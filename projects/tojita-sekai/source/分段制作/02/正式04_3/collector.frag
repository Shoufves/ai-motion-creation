#version 330
in vec3 N,U,W;
in float depth;
out vec4 result;
uniform sampler2D glaze,gorge,tree,salt;
uniform float clock;
const vec3 ash=vec3(.805,.839,.89),stone=vec3(.962,.948,.906),navy=vec3(.102,.16,.277);
float lum(vec3 c){return dot(c,vec3(.299,.587,.114));}
float light(float x){return clamp(x,0.,1.);}
float line(float x,float r){return 1.-smoothstep(.72*r,r,abs(x));}
vec2 fold(vec2 x){return abs(fract(x*.5+.5)*2.-1.);}
void main(){
 vec2 st=U.xy;
 vec3 n=normalize(N);
 float d=depth;
 int kind=int(U.z+.004);
 vec2 q=abs(n.y)>.71?W.xz:(abs(n.z)>.51?W.xy:W.zy);
 vec3 a=texture(glaze,vec2(.015,.071)+fold(q*vec2(.098,.102))*.493).rgb;
 vec3 pat=texture(gorge,.12+.67*fold(q*vec2(.048,.014))).rgb;
 vec4 painter=texture(salt,vec2(.222,.236)+vec2(.313,.313)*fold(q*vec2(.042,.071))).rgba;
 float mottling=(lum(a)-.902)+.32*(lum(pat)-.612);
 vec3 c=stone;
 float fog=.75*smoothstep(2.,34.,depth);
 vec3 smog=mix(vec3(.64,.728,.833),vec3(1.,.997,.948),smoothstep(4.,29.,depth));
 float side=abs(n.x)>.55?.44:(abs(n.y)>.57?.13:.79);
 float damp=0.;
 if(kind==15){
   vec4 sprig=texture(tree,vec2(.496+.163*st.x,.392+.126*st.y));
   if(sprig.a<.43||sprig.g-sprig.b<.068||sprig.g-sprig.r<.002)discard;
   c=mix(vec3(.093,.187,.18),vec3(.668,.713,.527),smoothstep(.19,.975,sprig.g));
 }
 if(kind==1)c=vec3(.983,.951,.846);
 if(kind>=2&&kind<8){
   float t=kind==2?.035:kind==3?.11:kind==4?.54:kind==5?.17:.89;
   vec3 alloy=texture(glaze,.55+.417*fold(q*vec2(.043,.087))).rgb;
   float hue=.92*t*side+.08*(.45+.41*n.x);
   c=mix(navy,stone,hue)+(.125+.11*t)*mottling;
   float rim=min(min(st.x,1.-st.x)*6.,min(st.y,1.-st.y));
   c+=.083*line(rim-.076,.025);
   if(kind==2||kind==5)c=mix(c,alloy,kind==5?.51:.18);
   if(kind==4||kind==6){
      c+=.13*(painter.rgb-.687)*painter.a;
      float drip=texture(gorge,.123+.67*fold(q*vec2(.661,.013))).g;
      c=mix(c,vec3(.122,.232,.271),.44*smoothstep(.58,.73,drip)*smoothstep(.43,.72,pat.g));
      if(kind==4){
         c*=.734+.23*smoothstep(-11.,4.,-W.y);
         c=mix(c,vec3(.21,.315,.40),.43*line(fract(q.y*.094)-.042,.024));
      }
   }
   if(kind==4||kind==6||kind==5){
      vec3 glazeMark=texture(gorge,.118+.79*fold(vec2(.397*q.x,.022*q.y)+.113*W.z)).rgb;
      c-=vec3(.194,.135,.076)*smoothstep(.51,.86,glazeMark.g)*smoothstep(.31,.65,pat.g);
      c+=.086*(glazeMark-.52);
   }
   if(kind==7)c=mix(vec3(.793,.364,.366),stone,.27+.38*mottling);
 }else if(kind==8){
   vec4 leaves=texture(tree,vec2(.129+.679*st.x,.071+.345*st.y));
   if(leaves.a<.42)discard;
   c=mix(leaves.rgb,vec3(.124,.288,.222),.34);
 }else if(kind==9||kind==10){
   float rip=texture(gorge,.1+.71*fold(st*vec2(.64,1.85)-vec2(0.,.019*clock))).b;
   c=mix(navy,vec3(.723,.82,.872),.17+.75*abs(n.x)+mottling*.31);
   c+=.131*line(st.x-.378,.02)+.11*line(st.x-.75,.014);
   if(kind==10){
      vec2 surf=(st-vec2(.496,.079))*vec2(3.26,15.82);
      float dist=length(surf*vec2(.665,1.58));
      float ly=texture(gorge,vec2(.12,.18)+.62*fold(st*vec2(2.63,6.91)-vec2(.0,.041*clock))).g;
      float surge=sin(33.*dist-clock*.49+ly*3.53);
      c=mix(vec3(.076,.332,.414),vec3(.548,.753,.846),rip*ly+.071*sin(131.*st.y-clock*.43+5.16*ly+1.41*rip));
      c=mix(c,stone,light(1.-smoothstep(.13,.721,dist-.36*ly)+.232*surge*step(dist,1.34)));
      c+=.288*smoothstep(.747,.881,ly);
   }
 }else if(kind==11||kind==13){
   // Fired panels: a small cel shadow across the folds, wash in the concave fields.
   float crease=fract(5.25*st.x-.311*st.y+.21*st.x*st.x);
   float z=dot(n,normalize(vec3(.18,-.74,-.52)));
   float core=abs(z);
   float k=kind==11?.67+.34*core-.59*pow(1.-st.y,2.):.25+.29*(1.-st.x)+.32*st.y;
   if(kind==13)k+=.089*line(st.y-.16,.125);
   if(kind==11)k+=.127*smoothstep(.15,.69,crease)-.09*line(crease-.04,.041);
   vec3 biscuit=mix(vec3(.932,.893,.803),vec3(1.,.998,.978),st.y);
   c=mix(vec3(.136,.234,.433),biscuit,light(k));
   vec2 clay=vec2(.206,.222)+st*vec2(.32,.295);
   vec3 stria=texture(salt,clay).rgb;
   vec3 mineral=texture(gorge,.086+fold(vec2(st.x,st.y)*vec2(1.07,1.56))*.87).rgb;
   c+=.204*mottling+.129*(mineral-.52)+.21*(stria-.765);
   float drips=texture(gorge,.17+.69*fold(st*vec2(14.,.841))).g;
   if(kind==11){
      c+=.14*smoothstep(.36,.95,drips)*smoothstep(.59,1.,st.y);
      float seam=abs(crease-.188);
      c=mix(c,vec3(.173,.273,.422),.47*line(seam,.009));
      c+=.137*line(seam-.011,.005);
   }else{
      float scale=texture(gorge,.144+.651*fold(vec2(st.x*7.,st.y*2.46))).g;
      c=mix(c,vec3(.141,.32,.353),.71*smoothstep(.51,.99,st.y+scale*.19));
      c+=vec3(.277,.26,.142)*smoothstep(.624,.893,scale);
      c+=.491*line(st.y-.962,.02);
      c+=.26*line(st.y-.397,.05);
   }
   c+=.19*(painter.rgb-.738)*painter.a;
   if(kind==11){
      float sea=texture(gorge,vec2(.163,.138)+.63*fold(st*vec2(13.7,.345))).g;
      float crack=abs(st.x-.167-.0063*sea-.023*st.y);
      float stitch=abs(st.x-.662+.0069*sea-.02*st.y);
      float chip=min(crack,.675*stitch);
      float lineW=.0034+.006*sea;
      float damaged=smoothstep(.42,.77,sea)*smoothstep(.728,.98,st.y);
      c=mix(c,vec3(.289,.355,.367),.73*line(chip,lineW)*damaged);
      c-=vec3(.272,.181,.079)*smoothstep(.74,.89,sea)*smoothstep(.086,.274,st.y);
      c+=.16*line(chip-.009,.002)*damaged;
   }
   if(kind==11){
      float ledge=.96-.12*sin(3.14159*st.x)+.005*mottling;
      c+=.151*smoothstep(ledge-.031,ledge,st.y);
      c+=.073*line(st.y-ledge+.037,.006);
      float seep=texture(gorge,vec2(.297,.161)+.5*fold(vec2(st.x*19.13,st.y*.3))).g;
      c=mix(c,vec3(.15,.361,.399),.66*smoothstep(.611,.908,seep)*smoothstep(.77,.986,st.y));
      c=mix(c,vec3(.925,.647,.596),.86*line(st.y-.939,.012)*line(st.x-.776,.111));
   }
   fog*=.41;
 }else if(kind==12){
   c=mix(vec3(.318,.408,.565),vec3(1.,.986,.932),light(.54-.5*n.y-.092*n.z));
   c+=mottling*.18;
   fog*=.63;
 }else if(kind==14){
   float s=U.z*23.+.711*clock;
   float a=sqrt(.093+st.y)*31.-s;
   float ridge=sin(4.*st.x+cos(.43*a)+.51*s);
   if(abs(st.x-.5)>.393+.085*ridge)discard;
   float pr=texture(gorge,vec2(.128+.43*st.x,.075+.718*fold(vec2(a*.035)).x)).r;
   c=mix(vec3(.32,.529,.684),stone,.29+.258*sin(a+pr*2.1)+.16*ridge+.55*pr);
   if(pr<.42&&st.x>.68&&st.y>.22)discard;
   if(st.x<.19)c=vec3(1.);
 }
 c=mix(c,smog,fog);
 result=vec4(c,1.);
}
