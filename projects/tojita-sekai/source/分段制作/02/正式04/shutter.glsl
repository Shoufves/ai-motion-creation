vec2 skyAddress(vec2 p){return fold(vec2(.731,.332)+p*vec2(.077,.128));}
vec3 printSky(vec2 st){return pigment(st);}
vec3 horizon(vec2 p,vec3 cam,vec3 ray,vec3 Z,float open,float roll,vec2 origin,float focal,out float limit){
 vec2 screen=turn(roll)*(p-origin);
 float alpha=Z.y/sqrt(1.-Z.y*Z.y);
 float height=screen.y+focal*alpha;
 float side=screen.x-(800.-origin.x);
 vec2 canvas=vec2(.446+.068*open+.013*e(2172.,2295.),.388)+vec2(side,height)/vec2(2490.-532.*open,2153.-1025.*open);
 float windward=e(2280.,2428.);
 canvas.y-=min(.0,height)*.00041*windward;
 canvas.x-=.067*windward;
 vec3 c=texture(city,canvas).rgb;
 float clouds=lum(texture(mural,fold(.356*canvas+vec2( .47+.069*open+.025*e(2172.,2301.),.19))).rgb);
 c=mix(c,pale,.062*(1.-clouds));
 float reveal=e(2145.,2174.);
 float light=band(height+4.,1.8,5.)+.327*band(height,5.,32.);
 c+=vec3(.222,.125,.073)*light*reveal;
 // Long lines of vertical transmission walls and their tops at distinct world distances.
 float front=1.e5;
 for(int i=0;i<9;i++){
    float j=float(i);
    float z=9.+j*7.+j*j*.97;
    float tx=-1.5-9.2*j;
    float tower=3.13+3.6*fract(j*.781);
    vec3 halfSize=vec3(4.15+mod(j,3.)*1.5,22.,.875);
    vec3 center=vec3(tx,22.-tower,z);
    if(i==0){center.x=-3.22;halfSize.x=4.7;center.y=20.47;}
    if(i==1){center.x=19.38;halfSize.x=6.5;center.y=18.31;}
    if(i==2){center.x=-20.8;halfSize.x=8.2;center.y=18.56;}
    vec3 lo=(center-halfSize-cam)/ray,hi=(center+halfSize-cam)/ray;
    vec3 a=min(lo,hi),b=max(lo,hi);
    float near=max(a.x,max(a.y,a.z));
    if(near>=front || near<0. || near>min(b.x,min(b.y,b.z)))continue;
    vec3 hit=cam+ray*near-center+halfSize;
    
    vec2 loc=vec2(hit.x+hit.z,hit.y);
    vec2 stoneUV=fold(loc*vec2(.098,.059)+vec2(.177*j,.092));
    vec3 rock=texture(cliff,stoneUV).rgb;
    vec2 cityUV=vec2(.13+.69*fract(loc.x*.093+j*.45),.426+.53*sat(loc.y*.088));
    vec3 homes=texture(organ,cityUV).rgb;
    float d=mod(hit.x+.43,2.918);
    float groove=cut(.067,.0,d);
    vec3 wall=mix(rock,homes,.51);
    wall=mix(vec3(.045,.136,.463),vec3(.832,.908,1.),.83*lum(wall));
    wall*=.74+.21*cut(-.63,.53,sin(.81*hit.x-4.*open+j))-.22*groove;
    float cloud=lum(texture(mural,fold(loc*.073+vec2(j*.775,-.13*open))).rgb);
    wall+=vec3(.315,.31,.319)*smoothstep(.295,.994,cloud);
    if(near==a.x)wall=mix(rock,vec3(.983,.826,.746),.332);
    if(near==a.y)wall=mix(paper,rock,.36);
    
    float mist=.085+.68*cut(6.,77.,z)+.27*cut(4.,14.,loc.y);
    float diagonal=loc.y+.166*loc.x-.55*j+.41*(open-1.);
    wall=mix(wall,wall*vec3(.405,.566,.887),.46*cut(.14,.23,diagonal));
    float sills=box(mod(loc.x,2.918),.23,2.7,.023)*band(mod(loc.y+.15,1.527)-.32,.019,.02);
    wall=mix(wall,vec3(.748,.799,.901),sills*.57);
    wall=mix(wall,vec3(.995,.96,.912),.92*cut(.206,.028,loc.y+.096*noise(loc*14.)));
    wall=mix(wall,paper,.65*band(loc.x-.06,.013,.036));
    if(i==0)wall=mix(wall,printSky(skyAddress(loc)),.51);
    c=mix(wall,mix(pale,vec3(.997,.893,.849),.41),sat(mist));
    front=near;
 }
 // A low bank moves on the near side of the rows, never taking out the horizon.
 float bank=height-(594.-296.*open)-.11*side;
 vec2 k=vec2(.41,.56)+vec2(side-365.*open-172.*e(2183.,2300.),bank)/vec2(2062.,1122.);
 vec3 a=texture(mural,fold(k)).rgb;
 float level=cut(.53,.953,lum(a))*box(bank,-87.,446.,146.);
 c=mix(c,mix(a,pale,.57),level*.77*e(2123.,2172.));
 limit=front;
 return c;
}

vec3 carrier(vec2 p){
 float carry=e(2169.,2306.);
 
 float go=.23*e(2094.,2145.)+.706*e(2125.,2169.)+.064*e(2172.,2277.);
 float open=e(2067.,2131.);
 float fly=.957*e(2125.,2181.)+.043*e(2182.,2300.);
 float pitch=.058+.296*go-.098*e(2170.,2230.);
 float pan=.076-.801*go-.048*carry;
 float roll=-.041+.167*sin(pi*go)+.035*e(2169.,2220.);
 float h=(554.-17.*e(2040.,2111.))*exp(-2.196*go);
 vec2 origin=vec2(985.-192.*e(2040.,2123.)-471.*go-53.*carry,32.+207.*e(2040.,2108.)+334.*go);
 // Hold E's coordinate system on both sides of the approved movement.
 float entry=0.;
 pitch+=.04*entry;
 pan+=.245*entry;
 roll+=.19*entry;
 h*=1.+.109*entry;
 origin+=vec2(-523.,-167.)*entry;
 float sail=e(2280.,2422.);
 float bank=e(2302.,2444.);
 float straight=e(2384.,2448.);
 float flyby=e(2304.,2403.);
 float follow=e(2279.,2371.);
 vec3 destination=vec3(1.73*follow+6.895*e(2340.,2410.),.799*sail,12.*e(2280.,2378.)+15.*straight);
 pitch+=.105*sin(pi*sail)-.137*bank;
 pan+=.788*bank;
 roll+=.142*sin(pi*flyby)-.037*straight;
 h*=1.+1.71*sail+2.17*straight;
 origin=mix(origin,vec2(827.+237.*sin(pi*bank),795.),sail);
 // Lock the lens to the foot of the vane. Move past the outstretched hand
 // before returning to the scale of the whole blind. Vertical is down.
 float wind=e(1845.,1914.);
 float sweep=e(1905.,1966.);
 float track=e(1961.,2048.);
 float settle=e(2018.,2056.);
 pitch=mix(.071+.012*sweep,pitch,track);
 pan=mix(.035-.172*sweep,pan,track);
 roll=mix(-.079+.152*wind-.224*sweep,roll,track);
 float sz=(1590.+60.*wind+735.*sweep)*exp(-2.419*track);
 vec2 axle=vec2(1387.-57.*wind-877.*sweep,711.-129.*wind-20.*sweep);
 axle+=vec2(632.,-43.)*e(1997.,2045.);
 vec2 hub=vec2(.789,-.743);
 vec2 foot=axle-turn(-roll)*sz*hub;
 vec2 tracked=vec2(-.164,.799);
 origin=mix(foot,origin,settle);
 destination=mix(vec3(tracked,-.799),destination,settle);
 h=mix(sz/.192,h,settle);
 vec2 screen=turn(roll)*(p-origin);
 float focal=1670.-496.*fly+1145.*(1.-track);
 float sn=sin(pan),cs=cos(pan),a=sin(pitch),b=cos(pitch);
 vec3 X=vec3(cs,0.,-sn),Y=vec3(-sn*a,b,-cs*a),Z=vec3(sn*b,a,cs*b);
 vec3 cam=destination-Z*focal/h;
 vec3 ray=Z+(X*screen.x+Y*screen.y)/focal;
 float limit;
 vec3 sky=horizon(p,cam,ray,Z,fly,roll,origin,focal,limit);
 vec3 c=sky;
 float buffer=limit;
 float t=-cam.z/ray.z;
 vec3 m=cam+ray*t;
 vec2 pitchXY=vec2(2.918,1.527);
 vec2 key=floor(m.xy/pitchXY+.5);
 vec2 cell=m.xy-key*pitchXY;
 vec2 rad=pitchXY*.5;
 float back=(.83-cam.z)/ray.z;
 vec3 backPt=cam+ray*back;
 if(back>0. && backPt.x<1.47 && backPt.y>-3.819){
   vec2 slab=mod(backPt.xy+pitchXY*.5,pitchXY)-pitchXY*.5;
   vec3 concrete=stone(backPt.xy*370.,.425);
   c=mix(concrete,stone(backPt.xy*237.,.02),box(slab.x,-1.31,1.31,.007)*box(slab.y,-.618,.63,.006));
   c=mix(c,concrete*.612,box(slab.y,-.053,.053,.003));
   c=mix(c,pale,band(slab.x-1.36,.011,.003));
   buffer=back;
 }
 if(t>0. && t<buffer && m.x<1.467 && m.y>-3.819){
    float casing=max(abs(cell.x)-1.442,abs(cell.y)-.75);
    if(casing>0.){
      c=printSky(skyAddress(m.xy))*.786;
      
      buffer=t+.002;
    }
 }
 // Intersect each oblique face, keeping the nearest opaque enamel.
 for(int j=-1;j<=1;j++){
   for(int i=-1;i<=1;i++){
     vec2 id=key+vec2(float(i),float(j));
     if(id.x>0.||id.y< -2.)continue;
     float hero=1.-step(.1,dot(id,id));
     float start=2093.-id.x*7.-6.*id.y+3.*sin(id.x*4.12+id.y*3.54);
     float angle=mix(pi*(1.-e(min(start,2194.),min(start,2194.)+57.)),2.92*open-.934*e(2132.,2184.),hero);
     float A=sin(angle),B=cos(angle);
     vec3 center=vec3(id*pitchXY,0.);
     vec3 N=vec3(0.,-A,B);
     float den=dot(ray,N);
     if(abs(den)<.0001)continue;
     float hit=dot(center-cam,N)/den;
     if(hit<=0. || hit>buffer)continue;
     vec3 point=cam+ray*hit-center;
     vec2 xy=vec2(point.x,point.y*B+point.z*A);
     if(abs(xy.x)>rad.x || abs(xy.y)>rad.y)continue;
     vec2 tex=.5+xy/(2.*rad);
     // Print UV is in the rest space of the wall, not the rotating pixel's bay.
     vec2 scroll=skyAddress(center.xy+xy);
     vec3 ink=printSky(scroll);
     float closed=cut(.195,.0,angle);
     if(den<0.){
        tex.y=1.-tex.y;
        vec2 flip=vec2(.021+.958*tex.x,mix(.145,.584,min(2.*tex.y,1.))+max(tex.y-.5,.0)*.53);
        ink=texture(hinge,flip).rgb;
        ink*=vec3(.917,.937,1.);
     }else{
        float washer=distance(xy,vec2(-1.205,0.));
        vec2 hingeUV=vec2(.104,.584)+(xy-vec2(-1.205,0.))*vec2(.734,1.468);
        ink=mix(ink,texture(hinge,hingeUV).rgb,cut(.139,.131,washer)*hero);
        ink=mix(ink,pink,cut(2.075,2.093,xy.x+xy.y)*hero);
     }
     ink*=mix(clamp(.61+.39*abs(den),.6,1.03),1.,closed);
     float d=min(rad.x-abs(xy.x),rad.y-abs(xy.y));
     ink*=1.-closed*.275*cut(.024,.002,d);
     ink=mix(ink,pale,(.9-.8*closed)*cut(.018,.006,d));
     float other=1.-hero;
     float fade=mix(.41,.019,closed);
     c=mix(ink,mix(vec3(.696,.742,.884),paper,lum(ink)),fade*other);
     buffer=hit;
   }
 }
 // The bay wraps around an industrial buttress. The returning path is attached
 // to this side, not a free end projecting into the fog.
 float flank=(1.464-cam.x)/ray.x;
 vec3 side=cam+flank*ray;
 if(flank>0. && side.z>=.0 && side.z<1.01 && side.y>-3.819 && flank<buffer){
    float upright=mod(side.z,2.3);
    vec2 pos=vec2(side.z,side.y);
    vec2 facing=vec2(.03+.94*fract(side.y/3.2),.165+.642*upright/2.3);
    vec3 steel=texture(hinge,facing).rgb;
    vec3 face=texture(cliff,fold(pos*.079)).rgb;
    vec3 jamb=mix(stone(pos*292.,.45),face,.58);
    jamb=mix(jamb,steel*vec3(.394,.502,.699),.76*cut(2.63,.0,side.z));
    jamb=mix(jamb,pale,.47*box(upright,.064,.148,.009));
    jamb=mix(jamb,stone(pos*477.,.17),.68*box(upright,1.991,2.3,.01));
    float pocket=mod(side.y+.694,1.527);
    jamb=mix(jamb,jamb*.64,cut(.06,.018,pocket));
    c=mix(jamb,sky,.22+.78*cut(1.,8.5,side.z+.14*abs(side.y)));
    buffer=flank;
 }
 float bump=(-.069-cam.z)/ray.z;
 vec3 ax=cam+ray*bump;
 vec2 local=mod(ax.xy+pitchXY*.5,pitchXY)-pitchXY*.5;
 if(abs(ax.x)<1.49 && abs(ax.y)<.3 && bump>0. && ax.x<1.48 && bump<buffer && abs(local.x)>1.25 && abs(local.y)<.036){
   c=stone(local*734.,.217);
   buffer=bump;
 }
 // One walkway under the turning panel. Do not scatter walking figures across the city.
 float front=(-.963-cam.z)/ray.z;
 vec3 near=cam+ray*front;
 if(front>0. && near.x<1.965 && front<buffer && near.y>.799 && near.y<.925){
   vec2 at=vec2(fold(vec2((near.x+.547)/1.72,0.)).x,(near.y-.799)/.126);
   c=texture(hinge,vec2(.287,.228)+at*vec2(.525,.388)).rgb*vec3(.39,.505,.743);
   c=mix(c,paper,cut(.82,.811,near.y));
   buffer=front;
 }
 float top=(.799-cam.y)/ray.y;
 vec3 pt=cam+ray*top;
 if(top>0. && top<buffer && pt.x<1.49 && pt.z>-.963 && pt.z<.036){
    c=mix(pale,paper,.64+.2*noise(pt.xz*78.));
    c=mix(c,stone(pt.xz*612.,.439),.59*cut(-.865,-.298,pt.z));
    buffer=top;
 }
 float x=-.164;
 vec3 base=vec3(x,.799,-.799)-cam;
 float z=dot(base,Z);
 vec2 at=origin+turn(-roll)*vec2(dot(base,X),dot(base,Y))*focal/z;
 vec2 person=turn(roll)*(p-at);
 float size=.192*focal/z;
 if(z>0.)c=mix(c,dark,.33*capsule(p,at,vec2(.35,.017)*size));
 vec4 girl=cel(person*(769./size)+vec2(240.,787.),0);
 girl.rgb=mix(girl.rgb,girl.a*vec3(.122,.174,.363),.146);
 if(f<1961.)c=catchWind(c,p,at,size,roll);
 else if(z>0. && z<buffer+.35)c=over(c,girl);
 // The enamel sail and the wall really share the same camera.
 vec2 mount=at+turn(-roll)*size*vec2(hub.x,0.);
 float swivel=e(1902.,1952.);
 float theta=-.468-2.315*swivel-.14*sin(6.28*e(1930.,1993.));
 if(z>0.)c=vane(c,p,mount,size*.239,roll,theta,.743/.239-1.);
 float gust=e(1852.,1954.);
 vec2 gustAt=at+turn(-roll)*(vec2(-.32+1.927*gust,-.641-.319*gust)*size);
 float w=filament(p,gustAt,vec2(1412.,183.),.18+roll+.104*swivel);
 c=mix(c,paper,w*(1.-e(1943.,1974.)));
 float returnWave=e(1940.,2057.);
 vec2 advect=mount+turn(-roll)*(vec2(.338-1.912*returnWave,-.77-.417*returnWave)*size);
 float impulse=filament(p,advect,vec2(1693.,117.),-.192+roll);
 c=mix(c,paper,impulse*.84*e(1940.,1968.)*(1.-e(2015.,2062.)));
 float haze=cut(3.1,16.,length(m.xy/pitchXY))*.38;
 c=mix(c,vec3(.748,.804,.939),(.084*fly+haze)*float(buffer<limit));
 // Corner and its return carried across the gulf. X and Z planes share the same entrance.
 if(pt.x>1.49 && top>0. && top<buffer && pt.x<1.965 && pt.z>-.963 && pt.z<12.24){
    c=mix(vec3(.725,.795,.922),paper,.86+.12*noise(pt.xz*89.));
    if(pt.z<-.52 && pt.x>1.57)c=pink;
    c*=1.-.19*cut(.015,.003,fract(pt.z*.67));
    buffer=top;
 }
 float curb=(1.965-cam.x)/ray.x;
 vec3 edge=cam+ray*curb;
 if(curb>0. && edge.z>-.963 && edge.y>.799 && edge.z<12.24 && edge.y<.947 && curb<buffer){
   c=stone(edge.zy*292.,.16);
   if(edge.z<-.52)c=pink;
   c=mix(c,pale,.19*cut(1.,9.,edge.z));
   buffer=curb;
 }
 if(pt.x>1.965 && top>0. && top<buffer && pt.x<8.863 && pt.z>11.764 && pt.z<12.24){
    c=mix(vec3(.87,.91,.96),paper,.6+.14*noise(pt.xz*89.));
    buffer=top;
 }
 float dock=(11.764-cam.z)/ray.z;
 vec3 longEdge=cam+dock*ray;
 if(dock>0. && dock<buffer && longEdge.x>1.965 && longEdge.x<8.863 && longEdge.y>.799 && longEdge.y<.947){
   c=stone(longEdge.xy*493.,.276);
   buffer=dock;
 }
 // Continue round the next elbow. The same structural pitch supports the return.
 for(int i=0;i<15;i++){
   vec3 ll,ur;
   float j=float(i);
   if(i==0){
     ll=vec3(8.387,.799,12.24);ur=vec3(8.863,.947,710.);
   }else{
     float xx=1.727,zz=4.314;
     if(i==2)zz=12.002;
     if(i==3){xx=5.18;zz=12.002;}
     if(i>=4){xx=8.625;zz=12.002+(j-4.)*5.6;}
     ll=vec3(xx-.151,.947,zz-.152);ur=vec3(xx+.151,28.,zz+.152);
   }
   vec3 lo=(ll-cam)/ray,hi=(ur-cam)/ray;
   vec3 bv=min(lo,hi),ev=max(lo,hi);
   float near=max(bv.x,max(bv.y,bv.z));
   if(near<0.||near>=buffer||near>min(ev.x,min(ev.y,ev.z)))continue;
   vec3 hit=cam+ray*near;
   vec3 col=stone(hit.xy*155.,.18);
   if(near==bv.x)col=stone(hit.zy*211.,.623);
   if(i==0){
      col=near==bv.y?paper:vec3(.099,.23,.518);
      col=mix(col,vec3(1.,.961,.864),.91*cut(13.,44.,hit.z));
   }else{
      col*=.82+.18*cut(.71,.13,fract((hit.y-1.21)*.76));
      col+=.41*band(hit.y-1.144,.057,.012);
   }
   float air=max(cut(2.,16.,hit.y),.68*cut(47.,175.,hit.z));
   c=mix(col,mix(vec3(.853,.817,.882),sky,air),max(air,.77*cut(2.,51.,hit.z)));
   buffer=near;
 }
 if(pt.x>1.49 && pt.x<1.965 && pt.z>-.96 && pt.z<12.24 && abs(top-buffer)<.0001){
    // The rotating blind casts a foreshortened shadow on the first span.
    float shade=box(pt.z+.33*pt.x,1.6,3.19,.033)*(.832-.381*open);
    c=mix(c,vec3(.471,.553,.792),shade);
 }
 float ridge=screen.y+focal*a/b;
 float streak=abs(ridge-.19*(1750.-screen.x));
 float light=e(2152.,2178.)*cut(364.,1198.,screen.x);
 c+=vec3(.174,.105,.077)*light*float(limit>9999.)*(band(streak,1.8,2.2)+.311*band(streak,13.,31.));
 // A bright band of sea haze follows the top row of the opening blinds.
 float sunward=cut(572.,34.,screen.x)*cut(27.,-208.,screen.y);
 vec3 glare=mix(vec3(.779,.851,.998),paper,.66*lum(c));
 c=mix(c,glare,e(2150.,2164.)*sunward*.82);
 float ledge=p.x+.148*p.y-(355.-698.*e(2040.,2127.)-518.*entry);
 ledge+=556.*(1.-settle);
 if(ledge<0.){
   vec3 lip=texture(hinge,vec2(.161+ledge*.00037,.122+p.y*.0008)).rgb;
   c=mix(lip*vec3(.36,.418,.581),paper,band(ledge+7.,4.,1.));
 }
 return c;
}
