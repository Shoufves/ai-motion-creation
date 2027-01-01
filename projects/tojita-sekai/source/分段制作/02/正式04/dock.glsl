// The slipway is static. Coordinates inside the assembly are Y up; z increases offshore.
float hullStop;
vec3 hullColor;
vec3 ho,hd;
vec3 shellBlue=vec3(.057,.135,.374);
vec3 ceramic=vec3(.997,.964,.916);
vec3 cinnabar=vec3(.995,.212,.312);
void clipHull(vec3 n,float w,inout float enter,inout float leave,inout vec3 normal){
 float rate=dot(n,hd);
 float t=(w-dot(ho,n))/rate;
 if(rate<0.&&t>enter){enter=t;normal=n;}
 if(rate>0.)leave=min(leave,t);
}
// A cross-section defined by the four ends of the two waterlines.
void foil(vec2 keel,vec2 crown,vec2 height,vec2 thickness,int mat){
 vec2 slope=(crown-keel)/(height.y-height.x);
 vec2 intercept=keel-slope*height.x;
 float start=.01,end=hullStop;
 vec3 n=vec3(0.,0.,1.);
 clipHull(vec3(-1.,slope.x,0.),-intercept.x,start,end,n);
 clipHull(vec3(1.,-slope.y,0.),intercept.y,start,end,n);
 clipHull(vec3(0.,1.,0.),height.y,start,end,n);
 clipHull(vec3(0.,-1.,0.),-height.x,start,end,n);
 clipHull(vec3(0.,0.,1.),thickness.y,start,end,n);
 clipHull(vec3(0.,0.,-1.),-thickness.x,start,end,n);
 if(start>=end||start<=.01)return;
 hullStop=start;
 n=normalize(n);
 vec3 s=ho+hd*start;
 vec2 ends=s.y*slope+intercept;
 float k=(s.y-height.x)/(height.y-height.x);
 float u=abs(n.z)>.75?(s.x-ends.x)/max(.0001,ends.y-ends.x):(s.z-thickness.x)/(thickness.y-thickness.x);
 float vertical=step(.005,abs(n.x));
 vec2 local=vec2(s.x+(s.z-s.x)*vertical,s.y);
 vec2 uv=fold(local*vec2(.414,.281)+vec2(.067,.17));
 vec3 glaze=texture(hullMap,vec2(.01,.02)+uv*vec2(.56,.957)).rgb;
 float ratio=(ends.y-ends.x)/(height.y-height.x);
 float repeat=fold(vec2(local.x*.661,0.)).x;
 vec2 mech=vec2(.616+.362*u,.964-.913*k);
 if(ratio>1.04||vertical>.5)mech=vec2(.615+.367*k,.927-.849*repeat);
 vec3 motor=texture(hullMap,mech).rgb;
 float sun=dot(n,normalize(vec3(-.634,.718,-.241)));
 vec3 snow=glaze*mix(vec3(.641,.745,.958),vec3(1.023,1.011,.957),cut(-.37,.26,sun));
 vec3 col=snow;
 vec3 heavy=mix(shellBlue,motor*vec3(.382,.451,.621),.467)+.131*sun;
 float fleck=step(.86,fract(u*13.));
 if(mat==1)col=heavy;
 if(mat==2)col=mix(cinnabar,glaze,.19+.31*sun);
 if(mat==3)col=mix(heavy,motor,.899)*(.82+.244*sun);
 if(mat==4){
    col=mix(snow,heavy,box(u,.092,.169,.003));
    col=mix(col,motor,.975*box(u,.178,.382,.004)*box(k,.147,.51,.002));
    col=mix(col,cinnabar,box(u,.418,1.01,.004)*box(k,.773,.814,.002));
    col*=1.-vec3(.29,.243,.131)*cut(.011,.002,abs(k-.679));
 }
 if(mat==5)col=mix(snow,shellBlue,.34+.43*cut(-.16,-.54,sun));
 vec3 tooth=texture(cliff,fold(local*.143+vec2(.184,.331))).rgb;
 if(mat==1&&height.y>6.31&&thickness.x<.31){
    float ribs=box(u,.444,.769,.004);
    col=mix(col,vec3(.073,.14,.381)+motor*vec3(.394,.429,.487),ribs*.923);
    col=mix(col,pale,.462*band(u-.387,.011,.003));
    col=mix(col,glaze,.79*band(k-.721,.006,.002));
    col*=1.-.26*box(k-.084*u,.163,.374,.008);
    col+=vec3(.18,.134,.112)*cut(.76,.996,k);
 }
 if(mat==4||mat==0||mat==5)col+=(tooth-vec3(.72,.744,.86))*.211+.047*noise(local*19.);
 if(mat==4)col*=1.-vec3(.247,.236,.168)*box(k+.23*u,.138,.368,.008);
 if(abs(n.y)>.999){
    vec3 quartz=texture(hullMap,vec2(.498,.92)-.478*fold(s.xz*.368)).rgb;
    vec3 frost=mix(quartz,ceramic,.182);
    if(mat==1)frost=mix(heavy,shellBlue,.512);
    if(mat==5)frost=mix(frost,vec3(.357,.489,.798),.381);
    col=n.y>0.?(mat==2?vec3(1.,.482,.473):frost):heavy;
    col*=1.-vec3(.178,.132,.093)*band(fract(.374*s.z)-.094,.008,.004);
    if(s.y<2. && s.z<-.2){
       float depth=-s.z;
       float contact=.641*box(s.x-.276*s.z,-1.213,2.66,.051)*cut(5.21,3.47,depth);
       float spire=box(s.x+.812*s.z,-5.313,-3.808,.05);
       col=mix(col,col*vec3(.296,.414,.749),max(contact,spire*.736));
    }
 }
 if(n.z<-.77 && mat==1 && s.z< -1.68){
   float joint=fract(s.x*1.126+.114);
   col=mix(col,vec3(.078,.178,.396),.326);
   col+=.119*band(joint-.421,.014,.007);
   col=mix(col,pale,.316*band(k-.881,.027,.021));
 }
 float glazeEdge=band(u-.981,.018,.007)*float(mat==0||mat==4);
 col=mix(col,paper,.84*glazeEdge);
 // Soft penumbra of the adjacent blade on the cradle.
 if(s.z>-.67)col*=1.-vec3(.374,.293,.117)*box(s.x-.71*s.y,-1.72,-.938,.064);
 col+=vec3(.088,.068,.045)*cut(-.53,.51,sun)*pow(1.-abs(dot(normalize(hd),n)),3.);
 float dist=cut(9.,32.,start);
 hullColor=mix(col,vec3(.829,.884,1.),.044+.287*dist);
}
void section(float l,float r,float b,float t,float z0,float z1,int mat){
 foil(vec2(l,r),vec2(l,r),vec2(b,t),vec2(z0,z1),mat);
}
void cradle(){
 // Offshore track. A continuous breakwater runs off the right edge.
 section(-3.59,36.,-.94,.46,-1.74,1.63,1);
 section(-3.44,36.,.461,.705,-1.75,1.62,5);
 section(-3.777,36.,.71,.91,-1.81,1.69,0);
 section(-2.62,36.,.906,1.036,-1.21,1.39,1);
 section(1.552,36.,1.04,1.31,-.94,1.36,0);
 section(2.09,27.,1.311,1.492,-.45,.491,1);
 section(2.02,6.391,.17,1.17,-2.641,-1.734,3);
 section(2.016,6.551,1.171,1.289,-2.691,-1.734,0);
 section(3.71,3.97,.04,1.21,-2.727,-2.641,1);
 section(-1.69,1.722,.806,1.336,-.841,1.566,3);
 section(-2.97,-.93,.901,1.21,-1.881,-1.396,2);
 section(-3.36,-2.911,1.18,1.706,-1.442,-.06,3);
 // The fork is a deep wall emerging from the breakwater, not a pair of wings.
 foil(vec2(.329,2.56),vec2(2.31,3.07),vec2(1.312,7.714),vec2(.238,1.261),1);
 foil(vec2(1.034,2.693),vec2(3.617,4.07),vec2(1.245,6.317),vec2(-.58,1.26),4);
 foil(vec2(.623,1.896),vec2(3.565,4.391),vec2(1.229,4.113),vec2(-.784,.012),0);
 foil(vec2(2.137,2.709),vec2(3.416,3.741),vec2(4.061,6.771),vec2(.717,1.64),2);
 section(.971,1.27,1.232,7.786,2.111,2.491,3);
 section(.966,1.17,7.785,8.47,2.128,2.51,0);
 section(.902,1.221,7.583,7.788,2.034,2.531,2);
 section(.73,.848,.1,5.892,2.55,2.762,1);
 // An offset left jaw backs a clear horizontal departure slot.
 foil(vec2(-2.676,-.844),vec2(-4.083,-3.376),vec2(.88,2.52),vec2(1.163,2.452),1);
 foil(vec2(-2.326,-1.187),vec2(-5.066,-4.353),vec2(1.04,2.671),vec2(-.18,1.237),0);
 section(-5.169,-2.721,2.51,2.706,-.223,1.25,0);
 section(-4.986,-4.62,2.373,2.52,-.167,.495,2);
 section(-2.87,-2.656,.91,2.532,-.051,.562,3);
 // A massive near guide, interrupted by a long illuminated groove.
 section(-1.754,.809,-1.173,.686,-10.72,-1.708,1);
 section(-1.814,.88,.659,.794,-10.918,-1.551,5);
 section(-1.879,-1.452,.794,.994,-11.057,-1.481,0);
 section(.392,.955,.795,.997,-11.04,-1.481,0);
 section(-1.38,.29,.682,.759,-10.597,-1.616,3);
 section(-.753,-.363,.79,.804,-10.731,-1.522,5);
 section(-1.714,-1.484,.994,1.121,-9.51,-9.19,2);
 section(-1.4,15.,-.31,1.722,-11.213,-8.852,1);
 section(-1.733,15.,1.697,1.906,-11.37,-8.718,0);
 section(-1.674,-1.116,.545,1.692,-11.288,-8.804,2);
 section(-1.653,-.447,1.914,2.233,-10.731,-9.18,3);
 foil(vec2(.399,3.152),vec2(2.205,3.166),vec2(1.905,4.432),vec2(-10.983,-9.478),4);
 // A shaped matte embedded in object space, with a stepped rear edge to give the core a return.
 for(int i=3;i>=0;i--){
    float layer=float(i);
    float t=(.093*layer-.204-ho.z)/hd.z;
    if(t<=0.||t>=hullStop)continue;
    vec3 hit=ho+hd*t;
    vec2 uv=vec2(.564,.412)+(hit.xy-vec2(-.406,5.62))/vec2(5.665,-6.796);
    uv.x+=.0139*layer;
    vec4 cel=crop(spineMap,uv);
    if(cel.a<.21)continue;
    cel.rgb=mix(cel.rgb,cel.a*vec3(.72,.826,1.),.084);
    if(i>0)cel.rgb=cel.rgb*vec3(.231,.301,.604)+vec3(.093,.139,.222)*cel.a;
    hullColor=over(hullColor,cel);
    hullStop=t;
 }
}
vec3 portScene(vec2 p,vec3 ocean){
 float u=e(3292.,3417.);
 float v=e(3378.,3475.);
 float arc=-.678+1.117*u+.054*v;
 vec3 x=vec3(cos(arc),0.,-sin(arc)),z=vec3(sin(arc),0.,cos(arc));
 vec2 ctr=vec2(2231.-1184.*u-43.*v+1262.*(1.-e(3300.,3347.)),417.);
 float radius=15.87+2.553*u-.866*v;
 float y=2.413+2.42*u-.43*v;
 float lens=1297.+26.*v;
 vec2 q=p-ctr;
 ho=-radius*z+vec3(0.,y,0.);
 hd=z+x*q.x/lens+vec3(0.,-q.y/lens,0.);
 hullColor=ocean;hullStop=999.;
 float line=(q.y/lens);
 bool bounce=line>.0;
 float water=bounce?y/line:9999.;
 if(line>.0)hullStop=water;
 cradle();
 if(hullStop<min(water,999.)){
   vec3 hit=ho+hd*hullStop;
   float height=hit.y;
   vec2 r=hit.xz*vec2(3.,14.)+f*.036;
   float foam=height+.047*noise(r)+.044*noise(r*3.);
   hullColor=mix(hullColor,shellBlue,.384*cut(.5,.066,height));
   hullColor=mix(hullColor,paper,cut(.041,.012,foam));
   return hullColor;
 }
 if(bounce&&water<24.){
   vec3 ref=ho+hd*water;
   float ripple=noise(ref.xz*vec2(3.7,27.1)+vec2(f*.051,-f*.03));
   ho=ref;
   hd.y=-hd.y+.036*ripple;
   hd.x+=.029*ripple;
   hullStop=999.;
   cradle();
   if(hullStop<99.){
       float proximity=length(vec2(max(-3.59-ref.x,0.),max(-1.7-ref.z,0.)));
       float shadow=cut(7.,.01,proximity);
       vec3 blue=mix(ocean,vec3(.017,.129,.38),.759*shadow);
       float ice=cut(.116,.022,proximity+.138*ripple);
       vec3 reflection=mix(blue,hullColor,.215+.219*ripple);
       return mix(reflection,paper,ice*.79);
   }
 }
 return ocean;
}
