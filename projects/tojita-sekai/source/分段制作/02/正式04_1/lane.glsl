vec3 abyss(vec2 p){
 // This vanishing point is fixed to the far side of the first landing.
 float breath=e(1551.,1584.);
 float close=e(1564.,1679.);
 float scan=e(1487.,1537.);
 vec2 marker=mix(vec2(244.+949.*scan,418.),vec2(790.,444.),e(1545.,1572.))+vec2(-169.,132.)*close;
 float plan=e(1575.,1644.);
 float lift=e(1613.,1678.);
 float arc=e(1667.,1763.);
 float level=e(1679.,1762.);
 float run=.17*e(1710.,1775.)+.83*e(1775.,1859.);
 marker+=vec2(439.,201.)*plan+vec2(-108.,-350.)*lift+vec2(-144.,100.)*arc+vec2(205.,-20.)*run;
 float roll=-.046+.103*close-.277*plan+.393*arc-.264*run;
 vec2 screen=turn(roll)*(p-marker);
 vec2 art=vec2(.415+.092*scan+.032*close,.49+.037*breath)+turn(.063-.079*breath)*(p-plate*.5)/vec2(2490.-524.*breath,1510.-399.*breath);
 art=mix(art,vec2(.513+.073*arc,.56-.096*arc)+turn(.28*plan-.405*arc)*(p-plate*.5)/vec2(2380.,1566.),plan);
 vec3 background=texture(organ,fold(art)).rgb;
 background=mix(background,print(background,vec3(.044,.124,.419),vec3(.424,.585,.858)),(.768*plan-.462*arc));
 vec3 c=mix(background,print(background,vec3(.015,.064,.314),pale),.43);
 float len=96.+55.*breath+41.*close;
 len*=1.+.265*plan-.662*lift+.154*level+1.042*run;
 float far=2120.-574.*lift-512.*arc;
 float heading=.76-.25*breath-.15*close-.597*plan-.535*arc+.214*run;
 float pitch=.636-.133*close+.827*plan-1.127*level+.036*run;
 float si=sin(heading),co=cos(heading),a=sin(pitch),b=cos(pitch);
 vec3 X=vec3(co,0.,-si),Y=vec3(-si*a,b,-co*a),Z=vec3(si*b,a,co*b);
 vec3 center=vec3(3.06*lift,0.,1.33*plan+8.28*lift+1.25*arc+4.68*run);
 vec3 cam=center-Z*far/len;
 vec3 ray=Z+(X*screen.x+Y*screen.y)/far;
 // The corner is at the origin in both views. Check vertical sides and the walkway surface.
 vec3 inv=1./ray;
 float nearest=1.e4;
 const vec3 base=vec3(3.89,0.,15.73);
 const float gauge=.371;
 const float shaft=3.11*gauge;
 int landing=-1;
 for(int i=0;i<25;i++){
   vec3 ll,ur;
   if(i==0){ll=vec3(-18.,.0,-.36);ur=vec3(.36,.33,.36);}
   if(i==1){ll=vec3(-.36,.0,-.36);ur=vec3(.36,.33,4.13);}
   if(i==2){ll=vec3(-.36,.0,3.41);ur=vec3(3.42,.33,4.13);}
   if(i==3){ll=vec3(2.7,.0,3.41);ur=vec3(3.42,.33,16.);}
   if(i==4){ll=vec3(2.7,.0,15.28);ur=vec3(14.,.33,16.);}
   if(i==5){ll=vec3(-.28,.33,-.27);ur=vec3(.26,18.,.28);}
   if(i==6){ll=vec3(2.83,.33,3.5);ur=vec3(3.31,18.,4.04);}
   if(i==7){ll=vec3(-4.45,.33,-.23);ur=vec3(-3.97,18.,.23);}
   if(i==8){ll=vec3(2.83,.33,9.48);ur=vec3(3.31,18.,9.96);}
   // Upper deck passes above the walk; the white galleries below stop at a different level.
   if(i==9){ll=vec3(-15.,-1.86,11.24);ur=vec3(2.49,-1.604,11.93);}
   if(i==10){ll=vec3(-.86,-1.604,11.32);ur=vec3(-.34,28.,11.84);}
   if(i==11){ll=vec3(1.3,-1.604,11.32);ur=vec3(1.81,28.,11.84);}
   if(i==12){ll=vec3(-17.,1.25,13.71);ur=vec3(11.,1.58,14.43);}
   if(i==13){ll=vec3(1.25,1.58,13.78);ur=vec3(1.78,24.,14.36);}
   if(i==14){ll=vec3(6.09,1.58,13.78);ur=vec3(6.62,24.,14.36);}
   if(i==15){ll=vec3(2.83,.33,15.43);ur=vec3(3.31,24.,15.89);}
   if(i==16){ll=vec3(7.73,.33,15.43);ur=vec3(8.21,24.,15.89);}
   if(i==17){ll=vec3(-.96,-1.86,11.93);ur=vec3(-.24,-1.604,128.);}
   if(i==18){ll=vec3(-.96,-1.86,6.73);ur=vec3(-.24,-1.604,11.24);}
   if(i==19){ll=vec3(-23.,-1.86,6.01);ur=vec3(-.24,-1.604,6.73);}
   if(i==20){ll=vec3(-.86,-1.604,6.11);ur=vec3(-.34,20.,6.63);}
   if(i==21){ll=vec3(3.63,-1.86,11.24);ur=vec3(23.,-1.604,11.93);}
   if(i==22){ll=vec3(4.16,-1.604,11.32);ur=vec3(4.67,28.,11.84);}
   if(i==23){ll=vec3(3.42,.0,14.32);ur=vec3(7.4,.33,15.28);}
   if(i==24){ll=vec3(3.42,-8.,16.);ur=vec3(7.4,21.,16.53);}
   if(i>8&&f<1600.)continue;
   vec3 t0=(ll-cam)*inv,t1=(ur-cam)*inv;
   vec3 st=min(t0,t1),en=max(t0,t1);
   float t=max(st.x,max(st.y,st.z));
   if(t>min(en.x,min(en.y,en.z))||t>=nearest||t<0.)continue;
   nearest=t;
   landing=i;
   vec3 hit=cam+t*ray;
   float dist=length(hit-center);
   float grain=lum(texture(cliff,fold((hit.xy+hit.zy)*.31)).rgb)-.69;
   float stripe=step(.85,fract((hit.x+hit.z)*6.));
   vec3 side=mix(vec3(.03,.06,.278),vec3(.28,.425,.75),float(t==st.x));
   side+=grain*.28+.041*stripe;
   if(i<5 || i==9 || i==12 || i>16 && i<20 || i==21||i==23){
     float u=(i==1||i==3||i==17||i==18)?hit.z:hit.x;
     float v=mod(i,2)==0.?hit.z-ll.z:hit.x-ll.x;
     float seam=band(fract(.45*u+.75)-.5,.004,.006);
     side=mix(side,pale,.76*band(hit.y-ll.y-.048,.024,.006));
     if(t==st.y && ray.y>0.){
       side=vec3(.973,.979,.991)+grain*.114;
       side-=vec3(.15,.124,.056)*seam;
       side-=vec3(.19,.15,.062)*band(v-.063,.048,.007);
       float red=box(hit.x,-.03,.36,.01)*box(hit.z,-.36,.04,.01);
       red=max(red,box(hit.x,2.7,3.095,.007)*box(hit.z,15.62,16.,.007));
       side=mix(side,vec3(.986,.231,.365),red);
       if(i==9||i==21){
         side=mix(side,vec3(.969,.348,.439),band(hit.x-3.06,.88,.01));
       }
       if(i==3||i==4){
         float shade=box(hit.z+.389*hit.x,12.76,13.91,.074);
         side*=1.-vec3(.57,.45,.216)*shade;
         float path=hit.z+max(0.,hit.x-3.06);
         float distToTurn=path-(5.+12.*e(1739.,1845.));
         side=mix(side,vec3(1.,.72,.54),.76*band(distToTurn,.3,1.11)*e(1739.,1749.));
       }
     }else if(i==4&&hit.x<3.1&&hit.z>15.59)side=pink;
     else if(max(abs(hit.x),abs(hit.z))<.37 && hit.z<.04 && hit.x>-.03)side=pink;
   }
   if(i==24){
      vec2 puv=vec2(.706,.401)+vec2(hit.x-3.89,hit.y+.84)*vec2(.019,.031);
      side=mix(pigment(puv),stone(hit.xy*173.,.45),.72*cut(3.52,3.42,hit.x));
   }
   float air=.6*cut(2.,16.,dist);
   if(i>8)air=max(.63*air,cut(8.,26.,dist));
   if(i>8)air=max(air,1.-e(1600.,1621.));
   c=mix(side,background,air);
   portEdge=(t==st.y&&ray.y>.0)?-1.:1.;
 }
 // The red bars on 9/21 are painted dead ends. The only vane is bolted to 4.
 // Use the camera ray at every fragment, including the head, not the depth of the foot.
 vec3 toBase=cam-base;
 if(landing==4&&ray.y>.0){
    vec3 here=toBase+nearest*ray;
    vec2 light=vec2(.64,.226);
    float h=sat(dot(here.xz,light)/dot(light,light));
    float line=distance(here.xz,h*light);
    float shade=band(line,.011,.008)+.71*band(length((here.xz-light)*vec2(.27,1.)),.022,.024);
    if(abs(here.y)<.001)c=mix(c,vec3(.252,.407,.727),.309*sat(shade));
 }
 // Cylindrical shoe and pole, including both upper faces when looking down.
 for(int k=0;k<2;k++){
    float radius=gauge*(k==0?.132:.034);
    float height=k==0?.102*gauge:shaft;
    vec2 h=ray.xz;
    float m=dot(h,h);
    float axis=-dot(h,toBase.xz)/m;
    vec2 sep=toBase.xz+h*axis;
    float chord=radius*radius-dot(sep,sep);
    if(chord<0.)continue;
    vec2 shell=axis+vec2(-1.,1.)*sqrt(chord/m);
    vec2 cap=(vec2(-height,0.)-toBase.y)/ray.y;
    float t=max(shell.x,min(cap.x,cap.y));
    if(t<.001||t>=nearest||t>min(shell.y,max(cap.x,cap.y)))continue;
    vec3 at=toBase+ray*t;
    float rim=cut(.0,.83,at.x/radius);
    c=mix(vec3(.063,.125,.326),vec3(.373,.471,.752),rim);
    if(t>shell.x)c=mix(c,pale,k==0?.79:.32);
    else if(k==0)c=mix(c,paper,band(at.y+.031,.004,.002));
    nearest=t;
 }
 // Planar enamel front keyed to the same true hub. The hub overlaps the shaft by its radius.
 float tHead=(-.014-toBase.z)/ray.z;
 if(tHead>.001&&tHead<nearest){
    vec2 pt=(toBase+ray*tHead).xy/gauge;
    float screenScale=gauge*far/tHead;
    if(pt.y< -2.38&&pt.y> -4.04&&abs(pt.x)<1.01)
       c=vane(c,pt*screenScale,vec2(0.),screenScale,0.,-.468,2.11);
 }
 float pass=e(1774.,1847.);
 vec2 tip=vec2(132.+1568.*pass,784.-593.*pass);
 float w=filament(p,tip,vec2(1505.,179.),.225+.13*pass);
 return mix(c,paper,w*e(1771.,1793.));
}
vec3 scene(vec2 p){return abyss(p);}
