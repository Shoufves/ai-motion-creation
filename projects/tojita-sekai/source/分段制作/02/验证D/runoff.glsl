// The forms in the cirrus matte have a definite leading edge. A fold of
// the wind carries each of them, without seeding free-floating particles.
float brush(vec2 p,vec2 size,float curve,float bend){
 float u=p.x/size.x;
 float v=(p.y-curve*sin(3.14159*u)-bend*u*u)/size.y;
 vec2 k=vec2(u+.5,v+.5);
 return texture(plume,clamp(k,.0,1.)).r*box(k.x,0.,1.,.01)*box(k.y,.012,.978,.024);
}
vec3 airD(vec2 p,float a){
 vec2 center=vec2(1104.+36.*a,381.-38.*a);
 vec2 q=turn(.023-.056*a)*(p-center);
 vec2 sky=vec2(.595,.538)+q/vec2(3360.,1406.);
 vec3 c=texture(flight,clamp(sky,.001,.999)).rgb;
 vec2 off=q-vec2(-1420.+(f-1196.)*19.,185.);
 float drift=brush(turn(.075)*off,vec2(1280.,259.),-9.,44.);
 float veil=brush(turn(.024)*(q-vec2((f-1278.)*26.-332.,22.)),vec2(977.,186.),-9.,-88.);
 c=mix(c,vec3(.928,.943,1.),.93*max(veil,drift));
 return c;
}
vec3 enamel(vec2 p){
 vec3 a=texture(mural,clamp(p/plate,.001,.999)).rgb;
 return mix(a,mix(vec3(.071,.194,.52),paper,lum(a)),.41);
}
vec3 apertureD(vec2 p){
 float pan=r(1144.,1259.);
 float jam=e(1148.,1186.);
 float pop=e(1187.,1240.);
 float launch=e(1221.,1259.);
 vec2 at=vec2(923.-164.*pan-596.*launch,438.+147.*pan);
 vec2 q=turn(-.169-.215*pan)*(p-at);
 float edge=q.x-.062*q.y*pop;
 float breadth=(437.-.257*q.y)*pop+834.*launch;
 vec2 cloud=q/(2.28-.21*jam)+vec2(1092.,285.);
 vec3 c=enamel(cloud-vec2(-6.,40.-31.*jam));
 c=mix(c,enamel(cloud-vec2(0.,3.)),cut(-1.,1.,edge));
 vec2 fly=turn(.472-.195*jam)*(q-vec2(523.-215.*jam+79.*pop,181.-408.*jam));
 float shadow=axlePrint((fly+vec2(.0,66.*cut(1.,-.1,edge)))*.411,6.);
 c=mix(c,mix(vec3(.01,.046,.262),vec3(.211,.346,.636),lum(c)),shadow*.644);
 float thick=(49.+.04*q.y)*e(1168.,1209.);
 vec3 side=texture(hinge,vec2(.309+edge*.00247,.138+.641*uv.y)).rgb;
 side=side*vec3(.15,.23,.445)+vec3(.033,.054,.104);
 c=mix(c,side,box(edge,-thick,.0,.71)*e(1167.,1191.));
 c=mix(c,paper,band(edge+thick,1.48,1.)*e(1167.,1191.));
 vec3 depth=airD(p,0.);
 float opening=box(edge,.0,breadth,.95)*e(1187.,1194.);
 c=mix(c,depth,opening);
 // The rigid door has a ribbed return connected to the central hinge.
 float bevel=edge-breadth;
 vec2 steel=vec2(.079+bevel*.00085,.154+(q.y+442.)*.000721-.033*launch);
 vec3 arm=texture(hinge,clamp(steel,.04,.957)).rgb;
 float lip=89.*pop;
 c=mix(c,mix(vec3(.032,.051,.236),arm*.55,.54),box(bevel,0.,lip,.63)*e(1187.,1195.));
 c=mix(c,vec3(.66,.746,.941),band(bevel-3.,1.3,.75)*e(1187.,1194.));
 c=mix(c,vec3(.102,.183,.413),.44*box(bevel,lip,lip+43.*pop,2.)*pop);
 return c;
}
vec3 abutment(vec2 p){
 float a=r(1259.,1330.),swoop=e(1293.,1330.);
 float theta=.233+.372*swoop;
 vec2 q=turn(theta)*(p-vec2(1026.-139.*a+64.*swoop,432.+127.*swoop));
 float halfGap=299.+126.*sin(pi*a)-107.*swoop;
 float l=q.x+halfGap-.038*q.y;
 float h=q.x-halfGap+.057*q.y;
 vec3 dry=texture(cliff,fold(vec2(.379,.453)+q/vec2(1690.,1114.)+vec2(.21*a,.062*a))).rgb;
 vec3 mineral=mix(vec3(.019,.026,.129),vec3(.379,.49,.71),lum(dry));
 float shade=cut(-612.,-17.,l);
 vec3 c=mix(mineral*.56,mineral,shade);
 c=mix(c,vec3(.012,.027,.098),.72*cut(735.,110.,p.x));
 float thick=124.-34.*swoop+.012*q.y;
 vec2 fit=vec2(.14+(l+thick)*.003,.473+q.y*.000629);
 vec3 iron=texture(hinge,clamp(fit,.0,1.)).rgb;
 iron=mix(iron*vec3(.396,.475,.669),mineral,.29);
 c=mix(c,iron,box(l,-thick,0.,.63));
 c=mix(c,pale,band(l+thick-2.,2.,1.26));
 c=mix(c,dark,band(l+16.,5.,.64));
 vec3 outer=airD(p,a);
 c=mix(c,outer,box(q.x,-halfGap+.038*q.y,halfGap-.057*q.y,1.));
 vec2 fixedSky=vec2(1112.,235.)+vec2(h,q.y)*vec2(.442,.433);
 vec3 face=enamel(fixedSky);
 c=mix(c,face,cut(-.85,.85,h));
 c=mix(c,face*vec3(.202,.267,.516),box(h,0.,31.+44.*a,.88));
 c=mix(c,paper,band(h-1.,1.2,.6));
 // Grazing sunlight takes over the one opening, not the rest of the exposure.
 float slit=box(q.x,-halfGap+.038*q.y,halfGap-.057*q.y,4.);
 c=mix(c,mix(vec3(.773,.872,.98),paper,.78),.84*slit*e(1311.,1330.));
 return c;
}
