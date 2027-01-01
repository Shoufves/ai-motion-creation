uniform bool noInk;
float slide(){return e(3532.,3597.);}
vec3 sole(){
 float t=slide();
 float z=-12.291+11.39*t;
 float height=2.482-.764*e(3558.,3570.)+1.433*e(3570.,3595.);
 return vec3(-.483-.812*e(3561.,3596.),height,z);
}
vec4 passenger(vec2 at){
 vec2 b=at*1480./1.347+vec2(581.,1501.);
 float brake=e(3571.,3593.);
 float pick=e(3536.,3561.)-.59*brake;
 float lean=.72*e(3532.,3556.)-.91*brake;
 // Pivot the shoulders above the fixed hips. In the slip the wind loses its reach.
 float head=cut(793.,409.,b.y);
 b.x+=lean*57.*head;
 float wing=cut(663.,408.,b.x)*cut(619.,362.,b.y);
 float theta=b.x*.006+f*.144;
 b.y+=wing*(58.*sin(theta)+61.*pick+.096*(603.-b.x)-133.*brake);
 b.x-=wing*(61.+42.*sin(theta+.42)+48.*brake);
 float hem=cut(629.,378.,b.x)*box(b.y,618.,1031.,34.);
 b.y+=hem*(18.*sin(f*.243+b.x*.004)+52.*pick-35.*brake);
 b.x-=hem*(65.+16.*sin(f*.23));
 return crop(reach,b/vec2(1024.,1536.));
}
vec3 saddle(vec3 c,vec2 xy){
 float sr=e(3572.,3595.);
 float close=e(3584.,3621.);
 float latch=e(3613.,3633.);
 vec2 q=xy;
 float u=q.x+.113*q.y;
 float schism=abs(u-.107+.132*q.y);
 float w=.044+.686*(1.-close);
 float m=schism-w;
 float cutdoor=cut(.09,.084,abs(m));
 vec3 soot=texture(hullMap,vec2(.614+.338*fract(.71*u+.1),.063+.817*fract(.02+q.y*.511))).rgb;
 vec3 glaze=texture(spineMap,vec2(.277+.122*u,.424-.133*q.y)).rgb;
 glaze=mix(vec3(.81,.854,.969),glaze,cut(.06,.51,lum(glaze)));
 float light=.775+.235*cut(.12,.44,q.y-.14*u);
 vec3 ceramicSkin=mix(glaze,vec3(.956,.933,.899),.45)*light;
 vec3 side=mix(soot*.863,ceramicSkin,cut(.095,.098,m));
 side=mix(side,shellBlue,box(m,.069,.081,.002));
 side=mix(side,cinnabar,box(m,.142,.178,.001)*cut(-.21,.173,q.y+.174*u));
 side*=1.-.19*cut(.68,.672,q.y-.412*u-.432*latch);
 float claw0=q.y+q.x*.148-.574*latch;
 float claw=box(claw0,.038,.183,.003);
 float heel=box(q.x,-.491,.566,.004);
 c=mix(c,side,cut(.002,.008,m));
 float frame=box(m,-.028,.037,.003);
 c=mix(c,vec3(.048,.116,.311)+soot*.247,frame);
 c=mix(c,glaze*.85,box(m,.042,.054,.002));
 c=mix(c,shellBlue,box(q.y,-.136,.016,.002));
 c=mix(c,soot*vec3(.384,.476,.781),box(q.y,.016,.159,.004));
 c*=1.-vec3(.54,.439,.196)*box(claw0,-.024,.156,.031)*heel;
 c=mix(c,shellBlue,box(claw0,.017,.165,.003)*heel);
 c=mix(c,cinnabar*(.763+.317*glaze),claw*heel);
 c=mix(c,ceramic,box(claw0,.163,.181,.001)*heel);
 for(int i=0;i<2;i++){
    float k=(i==1?1.:-1.)*(q.x-(i==1?.436:-.388));
    float insert=box(k,-.052,.116,.003)*box(claw0,-.053,.27,.003);
    c*=1.-.43*box(k,-.066,.12,.022)*box(claw0,-.12,.258,.021);
    c=mix(c,soot*.704,insert);
    c=mix(c,shellBlue,insert*box(k,.074,.125,.005));
    c=mix(c,glaze,insert*box(claw0,.151,.229,.002));
    c=mix(c,cinnabar*.751,insert*box(claw0,.046,.131,.002)*box(k,-.066,.018,.002));
 }
 return c;
}
// --
// The platform is separate from the fixed rail, with its own carriage and shoe.
 vec3 foot=sole();
 float s0=foot.z;
 float low=foot.y;
 float ab=foot.x;
 section(-1.37,.267,.51,1.878,-13.5,-11.251,1);
 section(-1.38,.311,1.861,2.283,-13.63,-11.247,0);
 section(ab-.675,ab+.655,low-.192,low-.088,s0-.667,s0+.664,1);
 section(ab-.712,ab+.683,low-.089,low,s0-.719,s0+.698,0);
 section(ab+.621,ab+.681,low-.181,low-.072,s0-.67,s0+.648,2);
 if(s0>-11.31){
    float b=s0-.214;
    section(ab-.258,ab+.254,.798,low-.171,b-.186,b+.418,3);
    section(ab-.381,ab+.369,.809,1.105,b-.217,b+.433,1);
 }
 float heat=e(3494.,3532.);
 if(heat>0.){
    float at=-1.527-8.07*heat;
    section(-.613,-.486,.804,.819,at,-1.52,2);
 }
 vec3 towards=normalize(vec3(-.932,0.,.363));
 vec3 N=cross(towards,vec3(0,1,0));
 vec3 plane=ho+hd*hullStop;
 float shadow=cut(3547.,3562.,f)*cut(3592.,3580.,f);
 float shadeLight=.58*shadow+.23*cut(3508.,3541.,f);
 if(abs(plane.y-low)<.001){
   vec2 d=plane.xz-foot.xz;
   float along=dot(d,towards.xz);
   float near=dot(d,N.xz);
   float pressure=cut(1.,.19,length(vec2((along-.04)/.463,(near-.034)/.132)));
   float boot=cut(1.,.39,length(vec2((abs(along-.032)-.098)/.09,near/.022)));
   float castUp=near*1.86;
   vec4 echo=passenger(vec2(along-.512*castUp,-castUp));
   float fac=echo.a*cut(-.012,.016,near);
   hullColor*=1.-vec3(.734,.645,.369)*max(pressure*.426+boot*.388,fac*.821);
 }
 float rear=(s0+.31-ho.z)/hd.z;
 vec2 rq=(ho+hd*rear-foot).xy;
 float cutBack=abs(rq.x+.1*rq.y);
 float rise=1.732*e(3569.,3592.);
 if(rear>0.&&rear<hullStop&&cutBack<.716&&rq.y>.0&&rq.y<rise){
    vec3 back=texture(hullMap,vec2(.621+.224*cutBack,.931-.421*rq.y)).rgb;
    hullColor=mix(vec3(.067,.112,.283)+back*.386,vec3(.559,.744,.985),cut(-.418,.893,rq.y+rq.x*.712)*.736);
    hullColor*=1.-.491*box(rq.y-.287*rq.x,.51,.994,.001);
    hullStop=rear;
 }
 float T=dot(foot-ho,N)/dot(hd,N);
 if(T>.0&&T<hullStop){
   vec3 local=ho+hd*T-foot;
   vec2 at=vec2(dot(towards,local),-local.y);
   vec4 cel=passenger(at);
   if(cel.a>.135){
      float v=lum(cel.rgb)/cel.a;
      float penumbra=cut(.012,-.03,local.y+.321*local.x-.54-1.22*shadow+.66*e(3521.,3543.));
      float facet=cut(.75,.88,v);
      vec3 tint=mix(vec3(.048,.085,.229),vec3(.399,.462,.683),cut(.12,.741,v));
      vec3 ink=mix(cel.rgb,tint*cel.a,.367+.594*e(3577.,3602.));
      ink=mix(ink,vec3(.797,.839,.954)*cel.a,facet*.819*(1.-e(3587.,3606.)));
      ink=mix(ink,ink*vec3(.309,.399,.644),shadeLight*.736+penumbra*.46);
      cel.rgb=ink;
      hullColor=over(hullColor,cel);
      hullStop=T;
   }
 }
 // Shield rises from the front edge of the same moving carriage.
 float faceZ=s0-.416;
 float Z=(faceZ-ho.z)/hd.z;
 if(Z>0.&&Z<hullStop){
    vec2 q=(ho+hd*Z-foot).xy;
    float lip=.131*e(3546.,3559.)+1.629*e(3575.,3596.);
    float depth=abs(q.x+.107*q.y);
    if(depth<.724&&q.y>-.144&&q.y<lip){
       float link=cut(3578.,3595.,f);
       vec3 panels=saddle(hullColor,q);
       hullColor=mix(hullColor,panels,cut(-.074,.011,q.y+.16));
       hullStop=Z;
    }
 }
// --
 float drift=e(3450.,3539.);
 float swing=e(3486.,3560.);
 float rush=e(3533.,3597.);
 arc-=.271*drift+.111*swing;
 x=vec3(cos(arc),0.,-sin(arc));
 z=vec3(sin(arc),0.,cos(arc));
 ctr+=vec2(-199.*drift-27.*swing+36.*rush,-51.*drift+174.*rush);
 radius-=1.12*drift+7.28*rush;
 float lock=e(3578.,3628.);
 radius-=4.894*lock;
 lens+=213.*lock;
 y-=.471*drift+.735*swing-.919*e(3571.,3593.);
 lens-=128.*drift-217.*rush;
 vec3 shift=vec3(-.176*swing-.97*rush-.018*lock,0.,0.);
// --
void main(){
 vec2 p=uv*plate;
 // At the end of 02 roll is zero, and touch is two units above the tip.
 float touchY=801.-615.*(315.+267.+22.)/956.-2.;
 float framing=801.+(turn(.347)*(vec2(178.,-615.)*776./956.)).y;
 vec2 water=vec2(p.x,p.y-mix(touchY,framing,e(3450.,3526.))+421.);
 vec2 sea=water;
 sea.x+=58.*e(3450.,3548.)+59.*e(3531.,3595.);
 vec3 c=portScene(water,seaView(sea));
 float g=.026*dust(floor(p)+mod(floor(f/3.),31.));
 float a=noInk?0.:texture(typeMap,uv).r*(1.-e(3458.,3481.));
 color=vec4(mix(c,vec3(11.,30.,93.)/255.,a)+g,1.);
}
