vec3 rift(vec2 p){
 float approach=r(1144.,1259.);
 float drift=.57*approach+.43*e(1183.,1259.);
 vec2 center=vec2(1099.+72.*drift,254.+24.*drift);
 float z=1.72+1.33*drift;
 vec2 q=(p-vec2(902.,425.))/z+center;
 float side=joint(q.y);
 float dx=q.x-side;
 float len=cut(12.,220.,q.y)*cut(590.,327.,q.y);
 float breathe=e(1143.,1189.)-.3*e(1190.,1210.)+1.8*e(1216.,1268.);
 float gap=len*(4.+breathe*21.);
 float thick=1.+17.*drift;
 float grit=noise(vec2(q.y*.51,side*.04))+.52*noise(vec2(30.,q.y*.19));
 float a=dx+grit;
 float b=dx-gap-.52*grit;
 vec3 behind=outside(uv+vec2(.11*drift,.0));
 vec3 left=pigment(q/plate);
 vec3 right=pigment((q+vec2(-gap*.39,-24.*len-29.*drift))/plate);
 vec3 c=mix(left,behind,cut(-.45,.45,a));
 vec3 rib=stone(q*vec2(4.,2.),.25);
 c=mix(c,rib,box(b,-min(.45*gap,thick),.0,.46));
 c=mix(c,right,cut(-.45,.45,b));
 c=mix(c,vec3(.235,.314,.62),.22*cut(58.,2.,b)*cut(-.4,.1,b)*e(1144.,1234.));
 c=mix(c,paper,band(a+.96,.96,.5)*min(len*2.,1.));
 c=mix(c,dark,.87*band(a+2.86,.35,.31)*drift);
 return mix(c,paper,cut(780.,161.,p.x)*.24);
}
vec3 shaft(vec2 p){
 float t=r(1259.,1329.),wind=e(1261.,1329.);
 vec2 q=(p-800.*vec2(1.,.5625))/(1.18+.17*t)+vec2(850.+167.*wind,427.+48.*t);
 vec3 b=texture(cliff,q/plate).rgb;
 float d=q.x-1124.+.307*q.y;
 float gap=28.+63.*wind;
 float seam=band(d,gap,.9);
 vec3 c=mix(print(b,vec3(.009,.026,.102),vec3(.524,.644,.875)),b,.18);
 c=mix(c,outside(uv+vec2(.21*t,0.)),seam);
 c=mix(c,stone(q,.1),band(d+gap+7.,6.,.9));
 c=mix(c,paper,band(d+gap,.95,.55));
 float x=p.x+1.038*p.y-(1352.+63.*t);
 float w=10.+.106*p.y;
 float beam=band(x,w,3.+.023*p.y)*e(1269.,1292.)*cut(5.,63.,p.y);
 c=mix(c,vec3(.006,.492,.987)+b*.24,beam*.68);
 c+=vec3(.0,.12,.124)*band(x,w+12.,38.)*wind;
 c=mix(c,vec3(.012,.029,.128),.82*cut(975.,475.,p.x+.12*p.y));
 return c;
}
vec3 glance(vec2 p){
 float lower=e(1343.,1399.);
 float near=r(1329.,1400.);
 vec2 q=turn(-.032-.268*lower)*(p-vec2(716.+89.*near,319.+102.*lower))/(1.38+.18*near)+vec2(594.,226.);
 q.x+=.024*clamp(179.-q.y,0.,155.)*sin(f*.109+.009*q.x);
 if(q.y<1.){q.x-=q.y*.71; q.y=1.+.005*sin(q.x);}
 vec2 iris=q-vec2(585.,226.);
 float eye=band(iris.x,108.,42.)*band(iris.y,51.,18.);
 q.y-=eye*lower*19.;
 q.x-=eye*(14.-13.*lower);
 vec3 a=texture(eyeArt,abs(q)/plate).rgb;
 float mask=cut(.125,.41,lum(a))*cut(961.,881.,q.x);
 float line=p.x+.996*p.y-1382.+258.*e(1331.,1381.);
 vec3 b=texture(cliff,uv*.68+vec2(.28,.08)).rgb;
 vec3 c=mix(print(b,dark,pale),vec3(.027,.08,.31),.63);
 vec3 skin=mix(a,vec3(.562,.652,.892)*a,cut(-12.,-27.,line)*.86);
 skin=mix(skin,vec3(.097,.561,.964)*(.46+.54*lum(a)),band(line,42.,3.)*.7);
 skin=mix(skin,mix(a,outside(uv*.46),.47),eye*cut(.74,.44,a.r)*.84);
 skin+=vec3(.25,.33,.46)*capsule(q,vec2(613.,222.),vec2(6.,11.))*eye;
 c=mix(c,skin,mask);
 return c;
}
vec3 shoes(vec2 p){
 float time=r(1400.,1493.);
 float test=e(1417.,1446.)-e(1451.,1470.);
 float roll=e(1464.,1493.);
 vec2 q=p+vec2(101.*time,22.*time);
 float trace=q.x+.747*(q.y-696.)-(1405.-478.*e(1401.,1437.)+24.*sin(.049*f));
 float y=q.y-184.+.112*q.x;
 float width=56.+.057*q.y;
 vec3 c=mix(texture(gorge,(q/plate)*.61+.183).rgb,paper,.37);
 vec3 floorC=paperSnow(q);
 floorC=mix(floorC,pale,.43*cut(398.,764.,q.y-.36*q.x));
 float flow=lum(texture(mural,fold(q*.001+vec2(.004*f,0))).rgb);
 floorC=mix(floorC,vec3(.051,.318,.90)+vec3(.18,.31,.095)*flow,band(trace,width,5.+5.*flow)*(.9-.15*flow));
 floorC=mix(floorC,vec3(.21,.54,1.),.24*band(trace,1.21*width,91.));
 floorC=mix(floorC,paper,.44*band(trace+7.,width*.4,40.)*cut(.65,.94,flow));
 floorC=mix(floorC,vec3(.88,.968,1.),band(trace+width,4.,1.));
 floorC=mix(floorC,pink,.8*box(q.x-.268*q.y,1259.,1282.,1.));
 c=mix(c,floorC,cut(-1.,1.,y));
 for(int i=0;i<2;i++){
   bool farFoot=i==0;
   float sc=farFoot?.724:.86;
   vec2 at=farFoot?vec2(255.+55.*roll,550.-26.*roll):vec2(555.,706.);
   vec2 w=q-at;
   float tip=farFoot?0.:test*.114;
   vec2 art=turn(tip)*w/sc+vec2(486.,792.);
   art.x+=(farFoot?.27-.16*roll:-.112+.151*roll)*max(0.,628.-art.y);
   art.y=max(art.y,0.);
   vec4 key=texture(shoe,art/vec2(1536.,1024.));
   vec3 dyed=mix(key.rgb,vec3(.74,.739,.91)*key.a,cut(.17,.54,key.r)*.68);
   vec3 b=mix(dyed,key.a*vec3(.161,.221,.452),farFoot?.42:.045);
   float catchBlue=band(trace+(at.y-q.y)*.49,width,3.);
   b=mix(b,(b*.55+vec3(.027,.29,.76)*key.a),catchBlue*e(1410.,1434.));
   c=mix(c,vec3(.114,.164,.325),.53*capsule(w,vec2(266.*sc-170.*(farFoot?0.:test),-.1),vec2(430.*sc-150.*(farFoot?0.:test),15.+10.*test)));
   c=mix(c,dark,.29*box(w.x,0.,590.*sc,12.)*band(w.y,5.,5.)*(1.-.83*test));
   c=mix(c,vec3(.078,.136,.373),.47*box(w.x-.78*w.y,-25.,503.*sc,6.)*box(w.y,.0,199.,4.)*cut(97.,-1.,w.y));
   c=over(c,vec4(b,key.a));
 }
 return c;
}
