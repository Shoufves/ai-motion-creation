// Rest coordinates measured on the landing; foot between the two soles at 0,0.
vec4 fromAbove(vec2 q){
 vec2 t=q*(1254./317.)+vec2(628.,1162.);
 float hair=cut(587.,211.,t.x)*cut(680.,456.,t.y);
 float lift=e(1366.,1399.)-e(1403.,1434.);
 float toss=sin(t.x*.009+f*.092);
 t.y+=hair*(24.*toss+77.*lift);
 t.x-=hair*lift*88.;
 float edge=cut(531.,266.,t.x)*box(t.y,612.,914.,85.);
 t.y+=edge*(42.*lift+8.*sin(.081*f));
 float nod=e(1381.,1419.)*cut(597.,279.,t.y);
 t=turn(.125*nod)*(t-vec2(737.,313.))+vec2(737.,313.);
 return crop(eyeArt,t/1254.);
}
vec3 snowBank(vec2 q,float light){
 vec2 st=fold(q*vec2(.00062,.00144)+vec2(.58,.712));
 float cold=lum(texture(cliff,st).rgb);
 float rake=noise(q*vec2(.007,.067))+.5*noise(q*.033);
 float drift=lum(texture(bowl,fold(st*.866+.073)).rgb)*.15;
 float grain=.167*(cold-.76)+.075*rake+.033*noise(q*.193)+drift-.121;
 vec3 ice=mix(vec3(.533,.611,.814),vec3(.962,.963,.977),light);
 return ice+grain;
}
vec3 plaza(vec2 p){
 float t=r(1330.,1415.);
 float sail=e(1332.,1411.);
 float bearing=.043+.365*sail;
 float zoom=1.097-.236*sail;
 vec2 root=vec2(941.-236.*sail,536.+41.*sail);
 vec2 q=turn(bearing)*(p-root)/zoom;
 vec2 apron=turn(-.411)*q;
 float lip=apron.x-169.;
 float gouge=39.*box(apron.y,-274.,-92.,.52)+23.*box(apron.y,79.,217.,.53);
 lip+=gouge;
 float blue=lum(texture(cliff,fold(q*.00075)).rgb);
 vec2 gulf=vec2(.123+.092*t,.215)+turn(-.546+.32*sail)*(p-vec2(1215.,430.))/vec2(1751.,1216.);
 vec3 sea=texture(bowl,fold(gulf)).rgb;
 vec3 c=mix(vec3(.071,.147,.418),paper,pow(lum(sea),2.16));
 c=mix(c,sea,.57);
 float depth=cut(179.,803.,lip);
 c=mix(c,c*vec3(.347,.45,.675),.997*(1.-depth));
 c=mix(c,vec3(.934,.931,.982),.53*depth);
 // Broad walk and a single lower return in front of the icefall.
 vec2 path=turn(.737)*q;
 float bar=abs(path.y-58.);
 float curb=bar-174.;
 vec3 skin=texture(hinge,vec2(.03+.91*fract((path.x-104.)/793.),clamp((path.y+136.)/444.,.14,.834))).rgb;
 if(path.x>74. && path.x<1480.){
    vec3 rail=stone(path,.269);
    float rim=path.y-232.;
    c=mix(c,rail,box(rim,-7.,54.,.72));
    c=mix(c,skin*vec3(.212,.341,.575),box(rim,11.,51.,1.));
    vec3 bridge=snowBank(path,.471+.352*cut(-4.,371.,path.x));
    float joint=abs(mod(path.x-234.,449.)-214.);
    bridge=mix(bridge,rail,.69*band(joint,3.,.89));
    bridge=mix(bridge,vec3(.18,.288,.57),.52*cut(128.,177.,bar));
    bridge=mix(bridge,paper,band(bar-161.,4.,1.));
    bridge=mix(bridge,pink,box(path.x,282.,330.,1.)*band(bar-154.,21.,1.));
    bridge*=.79+.21*cut(.0,101.,lip);
    c=mix(c,bridge,cut(.66,-.66,curb));
 }
 vec2 side=apron-vec2(170.-gouge,0.);
 vec2 edgeUV=vec2(.12+.78*fract((side.y-121.)/688.),.162+.495*side.x/71.);
 vec3 depthPaint=texture(hinge,edgeUV).rgb*vec3(.226,.323,.535);
 c=mix(c,depthPaint,box(lip,0.,44.+7.*blue,.82));
 c=mix(c,paper,band(lip-5.,2.,2.));
 float blur=noise(apron*.03)*1.5;
 if(lip<3.*blur){
    // Slit widens as the blind rotates. Its circular bearing gives the light a foot.
    vec2 sun=turn(.616-.172*sail)*q;
    float dunes=noise(q*vec2(.003,.012));
    float edge=abs(sun.x+39.+26.*dunes)-164.-sail*247.;
    float shade=1.-cut(-9.,13.,edge);
    vec2 ring=q-vec2(-763.-607.*sail,268.+192.*sail);
    ring.y*=1.36;
    float dial=axlePrint(turn(.466)*ring*.768,7.1);
    float fringe=band(edge+20.,3.,7.)*cut(.86,.24,sail);
    float lace=.58*cut(169.,-628.,q.x);
    vec3 iceSheet=snowBank(apron,sat(.84*shade+lace+.141-.07*fringe));
    iceSheet=mix(iceSheet,vec3(.339,.44,.728),.51*dial);
    float ridge=apron.y+174.+25.*dunes+.149*apron.x;
    iceSheet+=.077*band(ridge+39.,45.,24.)-.058*band(ridge-12.,14.,18.);
    float nose=cut(-67.,-23.,lip)*cut(-116.,-41.,apron.y);
    iceSheet=mix(iceSheet,vec3(.576,.657,.791),.47*nose);
    iceSheet=mix(iceSheet,mix(pink,iceSheet,.14),box(lip,-102.,-37.,1.)*box(apron.y,201.,237.,1.01));
    c=iceSheet;
 }
 // Shear the standing figure along the actual light direction. Her heels
 // remain at the base, and the hair shadow anticipates the next cut.
 vec2 z=inverse(mat2(207.,157.,-562.+18.*sail,242.+81.*sail))*(q-vec2(-7.,1.));
 vec2 shadow=vec2(568.+z.x*1490.,1498.-z.y*1488.);
 float gust=e(1372.,1408.);
 shadow.y+=cut(470.,141.,shadow.x)*cut(590.,308.,shadow.y)*gust*132.;
 vec4 body=crop(turnPic,shadow/vec2(1024.,1536.));
 vec3 ink=mix(vec3(.061,.127,.36),vec3(.27,.38,.634),.45*blue+.16*noise(q*.023));
 float attach=capsule(q,vec2(-6.,2.),vec2(43.,22.));
 c=mix(c,ink,max(attach,.83*body.a)*cut(8.,-23.,lip));
 float phase=r(1346.,1419.);
 // Ground frost, then a lifted leading crest, flowing up the lower deck.
 float lead=-617.+2137.*phase*phase;
 vec2 curl=turn(.498)*q;
 float bend=131.*sin((curl.x-31.)*.005-.21+phase*.65)-31.;
 vec2 wind=vec2(curl.x-lead,curl.y-bend+23.);
 float w=brush(wind,vec2(915.,273.),13.,-52.);
 float h=brush(wind-vec2(-243.,54.),vec2(694.,106.),-18.,19.);
 float lift=cut(-341.,258.,curl.x);
 float crossed=max(w,.91*h)*e(1346.,1367.);
 float pile=brush(turn(.119)*(q+vec2(238.,-91.)),vec2(661.,94.),-7.,3.)*(1.-e(1360.,1387.));
 c=mix(c,vec3(.253,.36,.576),.47*brush(wind-vec2(-17.,17.+46.*lift),vec2(915.,271.),13.,-52.)*e(1346.,1367.));
 c=mix(c,paper,max(pile,crossed));
 vec4 girl=fromAbove(q);
 girl.rgb=mix(girl.rgb,girl.a*vec3(.62,.686,.965),.107);
 c=over(c,girl);
 c=mix(c,vec3(.995,.99,1.),h*.92*lift*e(1356.,1374.));
 return c;
}
