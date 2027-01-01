// Printed pressure plate. All apertures follow meshes from the same exposure,
// including the mirrored one. This layer owns no symbol or particle sprites.
uniform sampler2D isolate;
uniform vec2 lockPos,portPos;
vec3 stock(vec2 u){
    return texture(shell,vec2(.008,.036)+abs(fract(u*.5+.5)*2.-1.)*vec2(.504,.925)).rgb;
}
vec3 cloudPrint(vec2 u){
    return texture(stencil,vec2(.009,.013)+clamp(u,0.,1.)*vec2(.665,.971)).rgb;
}
vec3 relief(vec2 u){
    return texture(depthTex,vec2(.018,.068)+clamp(u,0.,1.)*vec2(.316,.86)).rgb;
}
vec3 keyInk(vec3 c,vec3 black,vec3 white){
    return mix(black,white,ss(.219,.69,lum(c)));
}
float proofdot(vec2 p,float f1){
    vec2 d=along(p*.174,.395);
    vec2 offset=fract(d)-.5;
    return ss(.061,.0,dot(offset,offset)*1.19-.458*f1+.104);
}
float wipe(float d){return ss(.9,-.9,d);}
vec4 pickup(vec2 u){
    return texture(isolate,clamp(u,.0001,.9999))*step(.0,min(min(u.x,u.y),min(1.-u.x,1.-u.y)));
}
vec3 registration(vec3 c,vec2 p){
    float load=window(3637.,3647.,3656.,3674.,f);
    float pulse=ss(3643.,3647.,f);
    float open=ss(3651.,3668.,f);
    vec2 q=along(p-lockPos,.134);
    vec3 print=stock(p/vec2(1600,900));
    vec3 press=keyInk(c,midnight,ivory*print);
    float crosscut=q.x-.371*q.y+1166.*open;
    vec3 plate=mix(c,press,.584*load);
    float width=54.+207.*pulse;
    float line=abs(q.y)-width;
    float metal=wipe(line)*wipe(crosscut+42.-1442.*pulse);
    float reach=ss(110.,-423.,crosscut)*ss(.0,.43,pulse);
    vec3 steel=relief(vec2(.581+.00013*q.x,.434+.00094*q.y));
    vec3 detail=mix(midnight,vec3(.17,.293,.603),lum(steel));
    float dark=wipe(crosscut+187.)*ss(1148.,.0,q.y);
    plate=mix(plate,detail,reach*dark*load);
    vec3 paint=mix(vec3(.796,.039,.068),vec3(1.08,.292,.183),ss(-.236,.839,lum(steel)));
    paint*=.861+.177*print;
    float wedge=wipe(-crosscut-102.)*wipe(q.y+.146*crosscut-93.);
    metal*=max(wedge,dark);
    float k=ss(3641.,3647.,f);
    float depthX=ss(3649.,3664.,f);
    vec3 pattern=texture(shell,vec2(.618+.321*fract(abs(.000713*crosscut)),.38+.231*sin(q.y*.0061-.614))).rgb;
    float channel=abs(q.y-.037*crosscut);
    float clampEdge=abs(crosscut+321.-634.*k);
    float iron=wipe(channel-72.-63.*k);
    float mould=wipe(clampEdge-145.)*wipe(channel-302.);
    float force=ss(.15,.89,load);
    vec3 metalBase=mix(midnight,detail,ss(.118,.842,lum(pattern)));
    float edges=ss(.3,.8,lum(pattern));
    vec3 railInk=mix(vec3(.713,.023,.051),paint*1.13,edges);
    plate=mix(plate,keyInk(c,midnight,ivory*print),force);
    float back=wipe(channel-237.)*wipe(-crosscut-772.)*wipe(crosscut-677.+191.*open);
    plate=mix(plate,detail*vec3(.649,.863,1.),force*back);
    plate=mix(plate,railInk,force*iron*wipe(crosscut-703.+211.*open));
    float jaw=wipe(abs(crosscut+421.)-81.)*wipe(channel-246.);
    float pin=max(jaw,mould);
    plate=mix(plate,mix(metalBase,pattern*.847,.495),force*pin);
    float tongue=wipe(abs(q.y-13.)-6.-7.*pulse)*wipe(q.x-311.+1822.*open);
    plate=mix(plate,ivory,force*tongue);
    return plate;
}
vec3 fire(vec3 c,vec2 p){
    vec2 dim=vec2(1600.,900.);
    float pull=ss(3681.,3697.,f);
    float squash=window(3690.,3699.,3700.,3706.,f);
    float split=ss(3698.,3707.,f);
    float recoil=ss(3702.,3718.,f);
    float bleed=ss(3687.,3693.,f)*ss(3719.,3707.,f);
    float spark=ss(3699.,3701.,f);
    float impact=ss(3700.,3705.,f);
    vec3 red=vec3(.994,.125,.138);
    vec3 black=vec3(.022,.033,.124);
    vec3 ink=vec3(.033,.147,.571);
    vec2 reg=mix(vec2(834.,454.),portPos,.713);
    vec2 q=along(p-reg,.141-.198*squash-.123*split);
    vec3 gesso=stock(p/dim);
    // At maximum compression the whole background forms the ink-bearing edge.
    float x=q.x;
    float y=q.y;
    float bank=clamp((y+288.)*.005,0.,4.);
    float lane=floor(bank);
    float lag=sin(lane*7.917+1.);
    float stretch=.991-squash*.728+split*.121;
    vec2 s=vec2(p.x+lag*349.*(split+squash*.211),reg.y+y/stretch);
    vec2 uv=s/dim;
    vec3 neg=texture(beauty,clamp(uv,.001,.999)).rgb;
    vec3 white=ivory*gesso*1.036;
    vec3 stockA=cloudPrint(vec2(.417+p.x*.000358,.631+.00051*y-.281*split));
    vec3 stockB=texture(chasm,vec2(.086+p.x*.000545,.651-.000596*p.y)).rgb;
    float shade=lum(stockB);
    vec3 negative=keyInk(neg,black,white);
    float horizon=wipe(-abs(y)+553.*stretch);
    vec3 base=mix(negative,black+.069*stockA,horizon);
    // The tongue of the latch opens on a bias. The inner and outer cuts have
    // different centres: even compressed it is an open shell, not a roundel.
    float strain=1.-.49*squash;
    vec2 o=vec2(x+205.-406.*split,y/strain+61.-121.*squash);
    float sweep=o.x+.495*o.y;
    float top=o.y+.143*o.x;
    float outer=length(vec2(o.x*.817+110.,o.y+302.))-719.;
    float inner=length(vec2(o.x*.986-88.,o.y+427.))-567.;
    float bite=max(outer,-inner);
    float tear=sweep-332.+166.*split+46.*ss(-218.,-167.,top);
    float jaw=wipe(max(bite,tear));
    float shear=x+.547*y+314.-642.*split;
    float strip=wipe(abs(shear+183.)-138.)*wipe(top+101.-164.*split);
    float nick=wipe(abs(shear-16.)-24.)*wipe(top+246.);
    float pressure=max(jaw,max(strip,nick));
    vec3 crimson=red*mix(vec3(.837,.645,.63),vec3(1.1,1.267,.648),shade);
    vec3 sky=keyInk(stockA,ink,white);
    float abrasion=proofdot(q,ss(.21,.82,shade))*ss(80.,-59.,inner-108.);
    vec3 rouge=crimson*(.74+.31*shade+.12*gesso-.407*abrasion);
    base=mix(base,rouge,pressure);
    float seam=wipe(abs(outer-22.)-8.)*wipe(tear);
    base=mix(base,white,seam*pull);
    float slip=wipe(abs(shear+386.)-26.)*wipe(62.-top);
    base=mix(base,white,slip*pull);
    // A pressed length of sky runs along one split, then two displaced
    // printing surfaces slide past each other rather than radiating out.
    float edgeA=y+96.+.236*x+61.*split;
    float edgeB=y-88.-.085*x-92.*impact;
    float wedge=wipe(abs(edgeA)-62.-47.*pull)*wipe(-x-24.);
    base=mix(base,sky,wedge*pull);
    vec2 drag=(p-reg)*vec2(.952,1./(1.-.51*squash))+reg;
    vec4 ship=pickup(drag/dim);
    vec3 hull=mix(black,white,ss(.411,.477,lum(ship.rgb)));
    hull=mix(hull,red,ss(.227,.522,ship.r-ship.b));
    float reach=x+256.-106.*split;
    float fires=wipe(reach-2415.*spark)*wipe(-reach);
    float vertical=ss(3698.,3706.,f);
    float waveFront=x-121.+.413*y;
    vec3 bluePaper=keyInk(stockB,black,ink*1.21);
    float cheek=wipe(-edgeA-84.+74.*vertical)*wipe(edgeA-44.)*wipe(-waveFront+93.);
    base=mix(base,bluePaper,cheek*fires);
    float cut=wipe(-edgeB-99.)*wipe(edgeB-68.-.254*x)*wipe(-waveFront);
    base=mix(base,black,cut*fires);
    float leaf=wipe(abs(edgeB+9.)-44.+.024*x)*wipe(-x+24.+77.*impact);
    vec3 second=cloudPrint(vec2(.214+reach*.00061-.254*split,.47+.00112*edgeB));
    base=mix(base,keyInk(second,ink,white),leaf*fires);
    float notch=wipe(abs(edgeA-15.)-11.+.008*x)*wipe(-x+294.-333.*impact);
    float line=wipe(abs(edgeB+119.)-6.+.004*x)*wipe(-x+83.);
    base=mix(base,crimson,max(line,notch)*fires);
    float pinch=wipe(abs(y+19.-.049*x)-12.-21.*squash);
    base=mix(base,white,pinch*wipe(-x)*ss(3691.,3695.,f));
    base=mix(base,hull,ship.a);
    float peel=ss(0.,83.,p.x-2096.*recoil+221.);
    float t=ss(3686.,3694.,f)*peel;
    // Retain the original lit edge on the first hit, not a cut to white.
    float burn=ss(3684.,3693.,f)*ss(3700.,3696.,f)*pressure;
    vec3 result=mix(c,mix(crimson,c,.35),burn*.89*(1.-ship.a));
    result=mix(result,base,clamp(max(t,fires*bleed*peel),0.,1.));
    return result;
}
vec3 drowned(vec3 c,vec2 p){
    // Looking down through the meniscus. The ship is rendered upside down by
    // the very same camera in a separate pass, with a different shutter.
    vec2 dim=vec2(1600.,900.);
    vec2 a=p/dim;
    float t=(f-3767.)/21.;
    float slide=.19*t;
    vec2 r=a*vec2(.73,.91)+vec2(.11+slide,.044);
    vec3 textureSea=texture(bay,vec2(min(.997,r.x),.78+.158*sin(p.y*.036+4.*t))).rgb;
    float hair=(textureSea.r-.269)*16.+4.*sin(p.y*.177+17.*t);
    float horizon=174.+63.*sin(1.441*t)+p.x*(.075-.231*t);
    float depth=p.y-horizon;
    float surface=ss(52.,-77.,depth);
    vec3 cloud=cloudPrint(vec2(.041+.647*a.x+.271*t,1.-.747*depth/734.));
    vec3 night=texture(azure,vec2(.17+.55*a.x+.139*t,1.-.913*depth/784.)).rgb;
    vec3 walls=relief(vec2(.449-.301*a.x-.141*t,.85-depth*.00148));
    vec3 cobaltSky=keyInk(cloud,midnight,vec3(.621,.823,1.));
    vec3 sheet=mix(night,cobaltSky,.481);
    float right=depth+.169*p.x-493.-83.*t;
    sheet=mix(sheet,keyInk(walls,midnight,vec3(.217,.311,.633)),wipe(right+hair)*ss(1089.-t*351.,1431.-t*353.,p.x));
    vec2 q=along(p-vec2(648.-301.*t,horizon+85.),.023);
    vec3 cream=ivory*stock(a);
    float disc=wipe(length(q)-241.+18.*t+hair*.41);
    sheet=mix(sheet,mix(cream,cloud,.193),disc);
    sheet=mix(sheet,keyInk(textureSea,vec3(.016,.061,.318),cream),surface);
    float line=wipe(abs(depth+hair)-6.);
    sheet=mix(sheet,cream,line);
    vec2 uv=a+vec2(hair*.0015,sin(a.x*14.+t*14.)*.003);
    vec4 h=pickup(uv);
    vec3 core=mix(midnight,cream,ss(.295,.718,lum(h.rgb)));
    core=mix(core,vermilion,ss(.21,.481,h.r-h.b));
    sheet=mix(sheet,core,h.a);
    return mix(sheet,c,.105+.089*lum(textureSea));
}
vec3 paintedWall(vec3 c,vec2 p){
    // Print the elevation on a plane behind the flight line. It shares the
    // plunging lens with the ship, including roll, perspective and near ribs.
    vec2 dim=vec2(1600.,900.);
    vec2 uv=p/dim;
    vec3 ray=pixelRay(p);
    vec3 loc=eye+ray*((6.2-eye.x)/max(.08,ray.x));
    float dx=loc.z+miles+98.77;
    float k=ss(3923.,3930.,f);
    vec2 w=vec2(931.-8.*dx,549.-8.*loc.y);
    vec2 tc=clamp(.0001+w/dim,.002,.998);
    vec4 vessel=pickup(uv);
    vec3 ink=vec3(.027,.063,.219);
    vec3 cream=stock(uv)*ivory;
    float b=w.x;
    float d=w.y-549.;
    vec3 city=texture(chasm,vec2(.5+.416*sin((b-152.)*.0017),.116+.706*tc.y)).rgb;
    vec3 highSky=texture(azure,vec2(.173+.649*tc.x,.131+.818*tc.y)).rgb;
    vec3 older=cloudPrint(vec2(.091+tc.x*.802,tc.y*1.17));
    vec3 dark=mix(ink,vec3(.171,.311,.703),ss(.307,.87,lum(older)));
    dark*=.73+.245*city;
    float side=length(vec2((b+876.)*.723,w.y-1061.))-1493.;
    float sa=max(.15,fwidth(side));
    vec3 wall=mix(dark,mix(highSky,cream,.221),ss(-sa,sa,side));
    float band=abs(d+21.+.116*b);
    wall=mix(wall,keyInk(city,midnight,cream),wipe(band-189.)*wipe(-side+12.));
    float rib=abs(b-1577.+.319*w.y);
    wall=mix(wall,midnight,wipe(rib-57.));
    wall=mix(wall,cream,wipe(abs(side+29.)-4.1));
    wall=mix(wall,cream,wipe(rib-11.));
    wall=mix(wall,vermilion,wipe(rib-13.)*wipe(-w.y+291.));
    float plane=wipe(d+.032*b+166.-52.*k);
    vec3 midnightBay=mix(vec3(.051,.097,.303),vec3(.194,.314,.652),ss(.164,.93,lum(city)));
    wall=mix(midnightBay,wall,plane);
    float ebb=sin(b*.011+f*.24)+sin(b*.078+f*.062);
    float dH=d+ebb*.731;
    float water=ss(-.24,.07,dH);
    vec3 fjord=texture(bay,vec2(.1+.77*tc.x,.76+.081*sin(.03*w.y+4.*k))).rgb;
    vec3 cold=vec3(.039,.143,.415);
    vec3 waterInk=mix(cold,vec3(.917,.933,.969),ss(.25,.747,lum(fjord)));
    vec3 surface=mix(fjord,waterInk,.703);
    surface=mix(surface,vec3(.012,.049,.196),.808*ss(161.,-85.,side+117.-dH*2.));
    wall=mix(wall,surface,water);
    wall=mix(wall,cream,ss(3.,.9,abs(dH+2.)));
    // The red mark departs from the actual nozzle. It tilts, divides and
    // passes beyond the crop as its ceramic source reaches the foreground.
    vec2 q;
    vec2 bearing=normalize(vec2(-rot[2].x,-rot[2].y)+vec2(-.00001,.0));
    q=vec2(dot(p-portPos,bearing),dot(p-portPos,vec2(-bearing.y,bearing.x)));
    float L=q.x;
    vec3 impulse=vec3(1.02,.196,.217)*(.792+.317*cream);
    float lengthA=523.-377.*k;
    float w0=clamp(6.3+13.*k-.005*L,1.,32.);
    float plume=wipe(abs(q.y+.006*L)-w0)*ss(.0,9.,L)*ss(lengthA,11.,L);
    wall=mix(wall,impulse,plume);
    float echoInk=ss(4.,.0,abs(q.y+.14*L+9.))*ss(6.,47.,L)*ss(436.,89.,L)*k;
    wall=mix(wall,cream,echoInk);
    vec3 carrier=mix(cream,vec3(.998,.921,.853),ss(.09,.731,lum(vessel.rgb)));
    carrier=mix(carrier,keyInk(vessel.rgb,midnight,ivory),ss(3928.,3936.,f));
    wall=mix(wall,carrier,vessel.a);
    // A real world-space silhouette develops first. Foreground uprights and
    // wake get their half-tones before the far emulsion gains normal colour.
    float ribHit=texture(flow,uv).b;
    // First show the unlit ink on the press. The catchlight reaches each
    // return at a different instant, so it reads as one edge catching force.
    float ridge=clamp(abs(p.x-portPos.x)/852.+.662*max(.0,portPos.y-p.y)/525.,.0,1.36);
    float stepF=3927.82-ridge*2.52-.461*lum(c);
    float contact=ss(stepF-.347,stepF+.53,f)*ribHit;
    float etched=ribHit*ss(3921.,3927.,f);
    wall*=1.-.321*etched;
    wall+=.173*ss(.83,.965,lum(c))*etched*ivory;
    float proof=ss(3928.,3936.,f);
    float change=ss(3933.,3942.,f);
    vec3 cyan=mix(vec3(.023,.117,.362),cobalt,ss(.211,.778,lum(c)));
    vec3 print=keyInk(c,cyan,cream);
    vec3 brushed=mix(midnight,print,ss(.10,.451,lum(c)));
    float gate=ss(.4,.79,lum(c));
    brushed=mix(brushed,vermilion,ss(.1,.387,c.r-c.b));
    vec3 developing=mix(wall,brushed,clamp(max(contact,proof*(.556+.416*gate)),.0,1.));
    float imprint=max(contact*ss(3928.,3933.,f),max(change,ss(3932.,3939.,f)*vessel.a));
    return mix(developing,c,imprint);
}
vec3 pressure(vec3 c,vec2 p){
    if(f<3674.)return registration(c,p);
    if(f>=3684.&&f<3719.)return fire(c,p);
    if(f>=3767.&&f<3788.)return drowned(c,p);
    if(f>=3907.&&f<3942.)return paintedWall(c,p);
    return c;
}
