// F1575 and F1830 use the exact lens, receptor plane and pier of 04_4.
uniform vec3 eye05,focus05,lens05,seed05;
uniform mat3 axes05;
uniform sampler2D aqueduct,zbuffer,petal05,rock05,flower05;
uniform vec4 drift05;
vec3 abyss(vec2 p){
 float breath=e(1551.,1584.);
 float close=e(1564.,1679.);
 float scan=e(1487.,1537.);
 float plan=e(1575.,1644.);
 float arc=e(1667.,1763.);
 float changes=e(1579.,1606.)-e(1794.,1825.);
 float veer=e(1615.,1665.)-e(1710.,1765.);
 vec3 cam=eye05,center=focus05;
 float far=lens05.z;
 vec3 ray=vec3((p-lens05.xy)/far,1.)*axes05;
 vec2 art=vec2(.415+.092*scan+.032*close,.49+.037*breath)+turn(.063-.079*breath)*(p-plate*.5)/vec2(2490.-524.*breath,1510.-399.*breath);
 art=mix(art,vec2(.513+.073*arc,.56-.096*arc)+turn(.28*plan-.405*arc)*(p-plate*.5)/vec2(2380.,1566.),plan);
 vec3 background=texture(organ,fold(art)).rgb;
 background=mix(background,print(background,vec3(.044,.124,.419),vec3(.424,.585,.858)),(.768*plan-.462*arc));
 vec3 c=mix(background,print(background,vec3(.015,.064,.314),pale),.43);

 vec2 gorgeUV=.5+(p-plate*.5)/vec2(2260.,1390.)+vec2(.09*(arc-plan)+.054*cam.z/9.,-.057*cam.x/10.);
 vec3 distancePaint=texture(rock05,gorgeUV).rgb;
 vec3 abyssBlue=mix(vec3(.024,.065,.23),vec3(.45,.59,.877),lum(distancePaint));
 vec3 horizon=mix(background,distancePaint,.70*veer);
 horizon=mix(horizon,abyssBlue,.66*(1.-cut(173.,1189.,p.x)));
 c=mix(c,horizon,changes);
 background=mix(background,horizon,changes);
 vec3 inv=1./ray;
 float nearest=1.e4;
 float deepMist=e(1586.,1598.)-e(1643.,1663.);
 const vec3 base=vec3(3.89,0.,15.73);
 const float gauge=.371;
 const float shaft=3.11*gauge;
 int landing=-1;
 // At most two partial layers overlap: the walk + nursery, or the mural + overpass.
 // Keep the nearest surface of each, without punching through the opaque pass.
 vec4 bridge=vec4(0.,0.,0.,1.e4),veil=bridge;
 float bridgeA=0.,veilA=0.;
 for(int i=0;i<27;i++){
   vec3 ll,ur;
   if(i==0){ll=vec3(-18.,.0,-.36);ur=vec3(.36,.33,.36);}
   if(i==1){ll=vec3(-.36,.0,-.36);ur=vec3(.36,.33,4.13);}
   if(i==2){ll=vec3(-.36,.0,3.41);ur=vec3(3.42,.33,4.13);}
   if(i==3){ll=vec3(2.7,.0,3.41);ur=vec3(3.42,.33,8.61);}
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
   // The lower deck joins the pier at the downstream face, not through its shaft.
   if(i==25){ll=vec3(2.7,.0,4.04);ur=vec3(3.42,.33,16.);}
   if(i==26)continue;
   if(i==0||i==1||i==2||i==3||i==5||i==6||i==7){ll.y-=3.25;ur.y-=3.25;}
   bool overpass=i>=9&&i<=22&&i!=15&&i!=16;
   float opacity=i==24?e(1696.,1738.):(overpass?e(1726.,1761.):
                   (i==4||i>=8?e(1586.,1612.):1.));
   if(opacity<=0.)continue;
   vec3 t0=(ll-cam)*inv,t1=(ur-cam)*inv;
   vec3 st=min(t0,t1),en=max(t0,t1);
   float t=max(st.x,max(st.y,st.z));
   if(t>min(en.x,min(en.y,en.z))||t>=nearest||t<0.)continue;
   vec3 hit=cam+t*ray;
   float dist=length(hit-center);
   float grain=lum(texture(cliff,fold((hit.xy+hit.zy)*.31)).rgb)-.69;
   float stripe=step(.85,fract((hit.x+hit.z)*6.));
   vec3 side=mix(vec3(.03,.06,.278),vec3(.28,.425,.75),float(t==st.x));
   side+=grain*.28+.041*stripe;
   if(i<5 || i==9 || i==12 || i>16 && i<20 || i==21||i==23||i>=25){
     float u=(i==1||i==3||i==25||i==17||i==18)?hit.z:hit.x;
     float v=mod(i,2)==0.?hit.z-ll.z:hit.x-ll.x;
     float seam=band(fract(.45*u+.75)-.5,.004,.006);
     side=mix(side,pale,.76*band(hit.y-ll.y-.048,.024,.006));
     if(t==st.y && ray.y>0.){
       side=vec3(.973,.979,.991)+grain*.114;
       side-=vec3(.15,.124,.056)*seam;
       side-=vec3(.19,.15,.062)*band(v-.063,.048,.007);
       if(i==3) {
         float danger=cut(8.285,8.302,hit.z);
         side=mix(side,vec3(.941,.293,.421),danger);
         side=mix(side,paper,.88*band(hit.z-8.42,.026,.007));
         side-=vec3(.24,.216,.13)*box(hit.z-.49*(hit.x-3.),6.9,7.16,.026);
       }
       if(i==25||i==26){
          float q=hit.z-.393*hit.x;
          float shadow=box(q,6.75,7.961,.021);
          shadow=(shadow+.6*band(q-8.13,.036,.01))*changes;
          float obliqueShade=1.-box(hit.z+.42*(hit.x-3.),7.98,9.78,.09);
          side*=1.-vec3(.47,.35,.096)*shadow;
          side-=.06*obliqueShade*changes;
       }
       if(abs(seed05.y-ll.y)<1.8){
          vec2 pr=hit.xz-seed05.xz-vec2(-.69,.203)*(ll.y-seed05.y);
          float shade=cut(.41,.20,length(pr*vec2(1.26,2.29)))*changes;
          side*=1.-vec3(.29,.31,.175)*shade*cut(1.06,.065,ll.y-seed05.y);
       }
       float red=box(hit.x,-.03,.36,.01)*box(hit.z,-.36,.04,.01);
       red=max(red,box(hit.x,2.7,3.095,.007)*box(hit.z,15.62,16.,.007));
       side=mix(side,vec3(.986,.231,.365),red);
       if(i==9||i==21){
         side=mix(side,vec3(.969,.348,.439),band(hit.x-3.06,.88,.01));
       }
       if(i==25||i==4){
         float shade=box(hit.z+.389*hit.x,12.76,13.91,.074);
         side*=1.-vec3(.57,.45,.216)*shade;
         float path=hit.z+max(0.,hit.x-3.06);
         float distToTurn=path-(5.+12.*e(1739.,1845.));
         side=mix(side,vec3(1.,.72,.54),.76*band(distToTurn,.3,1.11)*e(1739.,1749.));
       }
     }else if(i==3&&hit.z>8.277)side=mix(vec3(.541,.116,.282),pink,cut(-3.,-3.25,hit.y));
     else if(i==4&&hit.x<3.1&&hit.z>15.59)side=pink;
     else if(max(abs(hit.x),abs(hit.z))<.37 && hit.z<.04 && hit.x>-.03)side=pink;
   }
   if(i==24){
      vec2 puv=vec2(.706,.401)+vec2(hit.x-3.89,hit.y+.84)*vec2(.019,.031);
      side=mix(pigment(puv),stone(hit.xy*173.,.45),.72*cut(3.52,3.42,hit.x));
   }
   float air=.6*cut(2.,16.,dist);
   if(i>8&&i!=25)air=max(.63*air,cut(8.,26.,dist));
   air=max(air,deepMist*cut(4.2,14.4,hit.y));
   vec3 material=mix(side,background,air);
   if(opacity<1.){
     if(i==24){veil=vec4(material,t);veilA=opacity;}
     else if(t<bridge.w){bridge=vec4(material,t);bridgeA=opacity;}
     continue;
   }
   nearest=t;
   landing=i;
   c=material;
   portEdge=(t==st.y&&ray.y>.0)?-1.:1.;
 }
 float waterway=texture(zbuffer,uv).r;
 vec4 foreground=texture(aqueduct,uv);
 float planted=e(1586.,1609.)-e(1805.,1828.);
 if(waterway<.99998&&planted>0.){
    float near=.042/max(.000001,1.-waterway);
    if(near<nearest){
       // Only deep shafts disappear into the gorge; keep the old foreground pier intact.
       foreground.rgb=mix(foreground.rgb,background,deepMist*cut(3.7,17.1,cam.y+ray.y*near));
       if(planted<1.){veil=vec4(foreground.rgb,near);veilA=planted;}
       else{
         c=foreground.rgb;
         portEdge=.485-lum(c);
         nearest=near;
       }
    }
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
 if(f>=1590.&&tHead>.001&&tHead<nearest){
    vec2 pt=(toBase+ray*tHead).xy/gauge;
    float screenScale=gauge*far/tHead;
    if(pt.y< -2.38&&pt.y> -4.04&&abs(pt.x)<1.01)
       c=mix(c,vane(c,pt*screenScale,vec2(0.),screenScale,0.,-.468,2.11),e(1590.,1612.));
 }
 // Resolve translucent solids over the actual farther color, back to front.
 if(bridge.w<veil.w){
    if(veil.w<nearest)c=mix(c,veil.rgb,veilA);
    if(bridge.w<nearest)c=mix(c,bridge.rgb,bridgeA);
 }else{
    if(bridge.w<nearest)c=mix(c,bridge.rgb,bridgeA);
    if(veil.w<nearest)c=mix(c,veil.rgb,veilA);
 }
 // Oblique sun falls on physical surfaces in two stages, through a floral aperture.
 float lobe=e(1666.,1690.)-e(1750.,1779.);
 if(nearest<48. && lobe>0.){
    vec3 at=cam+ray*nearest;
    vec2 d=at.zx-vec2(8.13,3.25)-(at.y+3.25)*vec2(.444,-.132);
    d.x+=.824-.914*e(1679.,1707.)-.433*e(1710.,1748.);
    d.y+=.2-.101*e(1667.,1711.);
    vec2 motif=(vec2(531.,546.)+turn(.295)*d*263.)/vec2(1672.,941.);
    float flower=texture(flower05,clamp(motif,.002,.998)).r;
    float sun=1.-cut(.77,1.22,abs(d.x-d.y*.385));
    float beam=1.-cut(.91,1.09,abs(d.x-d.y*.385-1.36));
    vec3 cool=c*vec3(.714,.804,.993)+vec3(.012,.009,.044);
    vec3 lit=c*vec3(1.04,1.043,1.055)+vec3(.135,.118,.087);
    vec3 shadow=c*vec3(.44,.553,.741)+vec3(.006,.025,.113);
    float receipt=1.-cut(1.87,3.2,abs(d.y));
    c=mix(c,mix(mix(cool,lit,max(sun,beam*.18)),shadow,.81*flower*receipt),lobe);
 }
 // A cobalt cast runs along the outside of the road. It gives the letters one field.
 float mantle=e(1574.,1580.)-e(1629.,1653.);
 float counter=e(1630.,1647.)-e(1768.,1789.);
 float gate=max(mantle*cut(939.,695.,p.x+.173*p.y),
                counter*cut(777.,573.,p.x-.084*p.y));
 float rise=e(1757.,1771.)-e(1803.,1828.);
 gate=max(gate,rise*cut(748.,514.,p.x+.046*p.y));
 c=mix(c,vec3(.014,.049,.232)+vec3(.181,.237,.394)*c,gate*.932);
 float pass=e(1774.,1847.);
 vec2 tip=vec2(132.+1568.*pass,784.-593.*pass);
 float w=filament(p,tip,vec2(1505.,179.),.225+.13*pass);
 if(landing==22)w*=cut(.61,1.15,nearest);
 c=mix(c,paper,w*e(1771.,1793.));
 // A single painted petal curls around a fold and casts onto the deck below.
 vec3 h=axes05*(seed05-eye05);
 vec2 heart=lens05.xy+far*h.xy/h.z;
 vec2 q=turn(-drift05.y)*(p-heart)/(drift05.x*far/h.z);
 float bend=sin(3.14*(q.x+.5))*.071*cos(.146*f);
 q.y=(q.y+bend)/(.54*drift05.z);
 vec2 at=q+.5;
 if(f<1830.&&h.z>0.&&h.z<nearest+.021&&min(at.x,at.y)>0.&&max(at.x,at.y)<1.){
    vec4 painted=textureLod(petal05,at,drift05.w);
    float flick=cut(.08,-.028,q.y+.087*sin(5.*q.x-.086*f));
    vec3 glaze=mix(painted.rgb,vec3(1.,.945,.93)*painted.a,.66*flick);
    glaze=mix(glaze,painted.rgb*vec3(.985,.39,.63),.49*(1.-flick));
    c=c*(1.-painted.a)+glaze;
 }
 return c;
}
vec3 scene(vec2 p){return abyss(p);}
