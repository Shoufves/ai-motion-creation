float bays(vec2 p,float pitch,float post,float top){
 vec2 a=vec2(mod(p.x,pitch)-.5*pitch,min(p.y-top,0.));
 float r0=.5*pitch-post;
 return cut(r0-.95,r0+.95,length(a));
}
vec3 mirrorGarden(vec2 p){
 float t=r(1645.,1751.);
 float sweep=e(1652.,1747.);
 vec2 d=p/plate;
 vec2 look=vec2(.113+.158*t,.126-.076*t)+d*.714;
 vec3 b=texture(chamber,look).rgb;
 b=mix(b,vec3(.75,.831,.965),.46);
 vec2 w=look*1.23+vec2(-.22+.05*t,-.084);
 vec3 plume=texture(far,fold(w)).rgb;
 b=mix(b,plume,.45*cut(.39,.81,look.y));
 float height=126.-16.*t;
 vec2 at=vec2(372.+605.*t-243.*sweep,633.+20.*sin(pi*t));
 float here=travel-1.18;
 // Place camera on a carriage travelling with the figure.
 vec3 c=road(b,p,at,height,.066,431.,14.,-15.,26.,1.96,-here*.18);
 c=stand(c,p,at,height,.066,431.,14.,here,.15,1.);
 // A bright, open garden before the crowded interchange.
 vec2 grove=vec2(.07+.266*t,.22)+d*.61;
 vec3 stoneGarden=texture(gorge,grove).rgb;
 c=mix(c,mix(stoneGarden,paper,.24),.8*cut(518.,420.,p.y));
 // In silhouette a buttress splits off to become the diagonal of the next bridge.
 float foot=p.x+.4*p.y-2220.+1336.*e(1701.,1764.);
 float girder=box(foot,0.,191.,.83);
 c=mix(c,stone(vec2(foot,p.y),.14),girder);
 c=mix(c,pale,box(foot,8.,14.,.95));
 return c;
}
vec3 junction(vec2 p){
 float t=r(1751.,1962.);
 float hit=e(1810.,1889.);
 float drift=t*.47+hit*.53;
 float tilt=-.123+.203*drift;
 vec2 q=turn(tilt)*(p-vec2(800.,450.))+vec2(800.,450.);
 vec2 u=q/plate;
 vec3 b=texture(gorge,fold(u*.693+vec2(.045+.206*drift,.224-.17*drift))).rgb;
 b=mix(b,vec3(.875,.884,.932),.52);
 float vx=-458.;
 float glide=e(1856.,1952.);
 float across=212.*drift;
 vec2 mid=vec2(573.-across+98.*glide,597.-66.*glide);
 float h=83.+18.*glide;
 float path=travel-3.4;
 vec3 c=road(b,q,vec2(803.-68.*drift,521.),56.,-.41,vx,28.,-22.,26.,2.58,-1.36+.87*drift);
 c=road(c,q,vec2(430.-131.*drift,283.),72.,.214,vx,25.,-22.,18.,2.18,-1.93+drift);
 c=road(c,q,mid,h,.52,vx,21.,-18.,22.,2.1,-.018-.23*path);
 c=stand(c,q,mid,h,.52,vx,21.,path,.083,1.);
 // A service carriage on the underside of the rail. Deliberately no passenger windows.
 vec2 car=q-vec2(1106.-440.*drift+138.*cos((f-1813.)*.043),0.);
 float track=102.-.105*q.x+69.*drift;
 car.y-=track;
 c=mix(c,stone(q,.094),band(car.y,9.,.8));
 c=mix(c,paper,band(car.y+2.,1.1,.5));
 c=mix(c,dark,band(abs(car.x)-36.,4.,.65)*box(car.y,0.,54.,1.));
 float wheel=length(vec2(abs(car.x)-36.,car.y+9.));
 c=mix(c,dark,cut(15.,13.,wheel));
 c=mix(c,pale,band(wheel-7.,3.,1.));
 float body=length(max(vec2(0.),abs(car-vec2(0.,53.))-vec2(46.,16.)));
 c=mix(c,dark,cut(9.,7.,body));
 c=mix(c,paper,cut(4.,2.,body));
 c=mix(c,stone(car,.24),box(car.x,-31.,-12.,.6)*band(car.y-53.,20.,.7));
 c=mix(c,pink,band(length(car-vec2(26.,57.)),6.,.8));
 float above=1238.-297.*t-292.*hit;
 vec2 top=turn(-.32)*(q-vec2(880.,above));
 float near=top.y;
 c=mix(c,stone(top,.073),cut(-.84,.84,near));
 c=mix(c,paper,box(near,1.,87.,.76));
 c=mix(c,vec3(.163,.501,.92),box(near,1.,86.,.8)*band(q.x+.86*(q.y-490.)-1090.+366.*drift,41.,4.));
 c=mix(c,pale,band(near-105.,2.,1.));
 return c;
}
vec3 through(vec2 p){
 float t=(f-1962.)/113.;
 float speed=travel-7.1;
 vec2 q=p+vec2(0.,.06*p.x-36.);
 vec3 haze=texture(far,uv*.60+vec2(.245*t,.12)).rgb;
 vec3 b=mix(haze,paper,.45);
 vec2 o=vec2(374.-381.*t,695.);
 vec3 c=road(b,q,o,204.,.035,477.,15.,-10.,25.,1.86,-.41-.722*t);
 c=stand(c,q,o,204.,.035,477.,15.,speed,.035,1.);
 // Occlusion by the moving edges of the windows casts an identically timed shadow.
 float u=q.x+1550.*t;
 float window=mod(u+213.,569.)-284.;
 float shade=band(window+.244*(q.y-707.),72.,6.);
 c=mix(c,c*vec3(.42,.52,.78),shade*cut(185.,541.,q.y));
 vec2 a=vec2(u+60.,q.y-206.);
 c=mix(c,stone(a,.24),bays(a,716.,33.,231.));
 c=mix(c,stone(a,.04),bays(a-vec2(43.,12.),716.,38.,231.));
 return c;
}
vec3 invert(vec2 p){
 float t=r(2075.,2158.),go=e(2075.,2158.);
 vec2 w=turn(-.22)*(p-vec2(833.,482.));
 w.y-=.000296*w.x*w.x;
 // The near edge rises across the lens; only its apertures show the city at first.
 float v=w.y-(627.-884.*go);
 float depth=298.+958.*(1.-go);
 float n=length(vec2(mod(w.x-719.*(1.-go),depth*1.4)-.7*depth,min(0.,v-1.04*depth)));
 float mask=cut(-.93,.93,v)*cut(.576*depth-1.,.576*depth+1.,n);
 vec2 q=turn(.25*go)*(p-vec2(861.,495.))/plate;
 vec3 a=texture(crater,fold(q*(.51+.13*(1.-go))+vec2(.49,.53))).rgb;
 vec3 cityInk=pow(mix(a,print(a,vec3(.02,.095,.365),paper),.38),vec3(1.52,1.42,1.17));
 vec2 prev=turn(.238*go)*(p-vec2(800.,450.))*(1.-.25*go)+vec2(800.,450.+360.*go);
 vec3 b=cityInk;
 if(f<2150.){
   float replace=max(cut(-5.,.0,v),e(2131.,2150.));
   b=mix(through(prev),cityInk,replace);
 }
 vec3 rib=stone(w,.092);
 rib=mix(rib,paper,cut(12.,4.,v));
 rib=mix(rib,cobalt,box(v,14.,26.,1.)*band(w.x-618.+545.*t,226.,1.)*(1.-e(2132.,2158.)));
 return mix(b,rib,mask);
}
vec3 well(vec2 p){
 float t=r(2313.,2434.);
 vec2 w=(turn(-.153+.232*t)*(p-vec2(850.,450.)))/plate;
 vec2 q=vec2(.581-.028*t,.615-.225*t)+w*(.613+.08*t);
 vec3 wall=texture(cliff,fold(q)).rgb;
 float edge=q.x+.173*q.y-.708;
 float opening=.021+.017*e(2357.,2434.);
 float slit=band(edge,opening,.001);
 vec3 b=mix(print(wall,dark,paper),wall,.4);
 b=mix(b,outside(w+.5),slit*.89);
 b=mix(b,dark,band(edge+opening+.003,.003,.0007));
 vec2 a=turn(.24-.38*t)*(p-vec2(800.,1174.+302.*t));
 float d=length(a*vec2(.913,1.53))-(1254.-950.*e(2313.,2396.));
 float arc=band(d,86.,1.)*cut(400.,0.,a.y);
 b=mix(b,stone(a,.11),arc);
 b=mix(b,paper,band(d+80.,5.,.96));
 b=mix(b,cobalt,band(d-80.,4.,1.));
 return b;
}
vec3 openBlue(vec2 p){
 float t=r(2434.,2559.);
 float sweep=e(2434.,2512.);
 vec2 q=turn(.029+.066*t)*(p-vec2(855.,433.));
 float lip=q.x+.34*q.y+.14*clamp(q.y-139.,0.,175.);
 float radius=66.+486.*sweep+59.*t;
 vec3 c=outside(.5+q*vec2(.00072,.00113)-vec2(.174*t,.065*t));
 vec2 m=(q+vec2(radius-264.,0.))/plate;
 vec3 front=pigment(m*.93+.5);
 vec3 right=pigment(m*.71+vec2(-.063,.39));
 c=mix(c,front,cut(-radius+1.,-radius-1.,lip));
 c=mix(c,right,cut(radius-1.,radius+1.,lip));
 c=mix(c,stone(q,.12),box(lip,-radius,-radius+26.,.75));
 c=mix(c,paper,band(lip+radius-28.,2.3,.91));
 c=mix(c,vec3(.037,.123,.394),.77*box(lip,radius-8.,radius+55.,.85));
 return c;
}
vec3 memory(vec2 p){
 float t=r(2559.,2664.);
 float shake=e(2567.,2601.)-e(2639.,2679.);
 vec2 u=(turn(.01-.08*t)*(p-vec2(768.+62.*t,449.)))/(3.3+.71*t)+vec2(563.,233.);
 vec2 i=u-vec2(592.,229.);
 float curve=band(i.x,109.,18.)*band(i.y,42.,15.);
 u.y+=curve*e(2577.,2631.)*11.;
 u.x-=curve*e(2567.,2594.)*12.;
 vec3 a=texture(eyeArt,u/plate).rgb;
 float lens=band(length((u-vec2(591.,220.))/vec2(60.,79.)),.67,.26)*cut(.975,.832,a.r)*cut(.17,.62,a.b);
 vec3 cloud=outside(uv+vec2(-.15*t,-.11));
 float h=uv.x+.36*uv.y-.98+.67*t;
 vec3 tone=mix(a,a*vec3(.37,.496,.83),cut(.004,.0,h-.16));
 tone=mix(tone,cloud,lens*.74);
 tone=mix(tone,paper,lens*band(h,.019,.0015));
 float mark=band(h,.008,.001)*shake;
 return mix(tone,cobalt,mark);
}
vec3 closeBlue(vec2 p){
 float t=r(2664.,2739.);
 float y=p.y-450.;
 float k=p.x+.29*y;
 vec3 c=outside(uv+vec2(t*.23,0.));
 for(int i=0;i<4;i++){
    float a=float(i);
    float x=-396.+(529.+403.*a)*e(2663.+7.*a,2720.+6.*a);
    vec2 w=vec2(k-x,y*.5);
    float side=cut(1.,-1.,w.x);
    vec3 part=texture(cliff,fold(w/plate+vec2(.71+.178*a,.29+.1*a))).rgb;
    c=mix(c,mix(print(part,dark,pale),part,a*.29),side);
    c=mix(c,paper,band(w.x+12.,6.,1.));
    c=mix(c,dark,box(w.x,-391.,-315.,1.));
 }
 return c;
}
