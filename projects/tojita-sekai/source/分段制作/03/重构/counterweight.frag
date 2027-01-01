// At rest the folded shoes live inside the stem. Nothing travels on the gangway.
void sleeve(){
    if(f<=3504.)return;
    float nest=e(3512.,3539.);
    float first=e(3536.,3552.);
    float second=e(3544.,3565.);
    float seat=e(3556.,3575.);
    float x=-1.169;
    float seatOut=e(3504.,3522.);
    float z=-.47*seatOut;
    float heel=2.644-.615*nest;
    // Descending collar around the lower pipes, registered to the porcelain.
    float A=seatOut;
    foil(vec2(x-.312*A,x+.459*A),vec2(x-.38*A,x+.155*A),vec2(heel,heel+A*(3.715-heel)),vec2(z-.171*nest,z+.363*A),3);
    foil(vec2(x-.431*A,x+.415*A),vec2(x-.396*A,x+.449*A),vec2(heel-.072*A,heel+.253*A),vec2(z-.269*A,z+.386*A),1);
    section(x-.403*A,x+.445*A,heel+.056*A,heel+.12*A,z-.284*A,z-.10*A,2);
    // The two bearing leaves clasp the same upright. Their bevels share an oblique seat.
    float width=.01+.397*nest+.13*second;
    float mid=.107;
    float lip=.162+1.493*nest+.277*seat;
    float left=.16*(1.-first);
    float right=.22*(1.-second);
    float Y=heel+lip;
    if(nest>.124){
        foil(vec2(x-width,x+mid-.033-left),vec2(x-width-.169,x+mid-.24-left),
             vec2(heel+.125,Y),vec2(z-.346,z-.094),0);
        foil(vec2(x+mid+.023+right,x+width),vec2(x+mid-.18+right,x+width-.136),
             vec2(heel+.125,Y-.177),vec2(z-.365,z-.217),5);
        foil(vec2(x+mid-.002,x+mid+.017),vec2(x+mid-.203,x+mid-.184),
             vec2(heel+.14,Y-.138),vec2(z-.382,z-.357),2);
        float latch=heel+.17+.402*seat;
        float buckle=nest*(.57-.134*seat);
        foil(vec2(x-buckle,x+buckle),vec2(x-buckle-.011,x+buckle-.01),
             vec2(latch,latch+.165),vec2(z-.434,z-.184),1);
        foil(vec2(x-buckle+.025,x+buckle-.041),vec2(x-buckle+.036,x+buckle-.074),
             vec2(latch+.03,latch+.154),vec2(z-.456,z-.42),2);
        if(first>.01){
           vec3 p=ho+hullStop*hd;
           float light=band(p.y-latch-.191,.011,.079);
           hullColor+=vec3(.186,.539,.543)*first*light*box(p.x,x-width,x+width,.02)*step(-1.,p.z);
        }
    }
}
// --
       // A single enamel intaglio: inverted town in the cloud, a line of sea below.
       vec2 st=(local-vec2(-1.718,6.296))*vec2(.283,-.458)+.5;
       vec2 p=(st-.5)*vec2(1.62,1.);
       float tide=.692-.106*stored;
       float gh=st.y-tide;
       float cloud=texture(skyPrint,clamp(st*vec2(.74,.78)+vec2(.126,.05),.002,.998)).r;
       float tone=.54*cloud+.51*st.y+.12*g;
       vec3 sky=mix(vec3(.018,.093,.503),vec3(.019,.772,.84),cut(.056,.603,tone));
       sky=mix(sky,ice,cut(.399,.95,tone));
       sky=mix(sky,vec3(1.),cut(.71,.978,cloud)*.84);
       vec2 w=vec2(.393+.61*(st.x-.4),.463+.654*gh);
       float sea=texture(seaPrint,clamp(w,.001,.999)).r;
       vec3 water=mix(vec3(.025,.093,.518),vec3(.042,.696,.984),cut(.128,.726,sea));
       water=mix(water,ice,cut(.53,.92,sea));
       vec3 ink=mix(sky,water,cut(-.003,.002,gh));
       vec2 skyline=vec2(.97-.743*st.x,.833-1.773*(st.y+.086*(st.x-.5)));
       vec4 city=crop(etch,skyline);
       vec3 enamel=mix(vec3(.015,.061,.281),vec3(.115,.41,.932),cut(.034,.679,city.r));
       enamel=mix(enamel,ice,cut(.742,.941,city.r));
       ink=mix(ink,enamel,city.a);
       float crackle=band(gh,.005,.002);
       ink=mix(ink,vec3(.947,1.,.99),crackle);
       // A cut-out moon holds a second, upright horizon. The bite closes in eight strokes.
       vec2 pot=p-vec2(-.042,-.016);
       float insideMap=texture(etch,vec2(.431+.455*pot.x,.332+.839*pot.y)).r;
       float radius=.368-.121*stored;
       float rim=length(pot);
       float bite=length(pot-vec2(.149-.055*stored,-.117+.076*stored));
       float cres=cut(radius+.003,radius-.003,rim)*cut(.864*radius-.002,.864*radius+.002,bite);
       float press=cut(-.037,.023,pot.x-.574*pot.y+.573-1.034*stored);
       vec3 blue=mix(lapis,vec3(.036,.282,.861),cut(.06,.78,insideMap));
       vec3 scar=mix(vec3(.711,.029,.459),peony,.21+.783*cut(.141,.713,insideMap));
       vec3 moon=mix(blue,scar,press);
       moon=mix(moon,vec3(1.,.99,.996),cut(.671,.951,insideMap)*.856);
       moon=mix(moon,ice,band(rim-radius+.012,.003,.001));
       moon=mix(moon,vec3(.95,1.,.998),cut(.019,-.001,bite-.864*radius)*stroke);
       ink=mix(ink,moon,cres);
       ink+=vec3(.261,.316,.433)*exp(-44.*abs(bite-.864*radius))*stroke*cut(radius+.02,radius,rim);
       vec2 b=turn(.124)*(p-vec2(-.565,.468))*vec2(.709,1.266)+.5;
       vec4 fl=crop(flowerPrint,b);
       vec3 petals=mix(vec3(.018,.088,.355),peony,cut(.102,.566,fl.r));
       petals=mix(petals,vec3(1.,.928,.985),cut(.739,.96,fl.r));
       if(b.y>.711||fl.r<.198)petals=mix(lapis,vec3(.067,.902,.7),cut(.019,.402,fl.r));
       ink=mix(ink,petals,fl.a);
       ink+=.029*dust(floor(375.*local));
// --
 // Light is physically confined to the original rail and latch.
 float fill=e(3479.,3528.);
 float head=-10.337+8.911*fill;
 float retreat=e(3522.,3539.);
 if(f>=3479.&&f<3540.){
     float z0=-10.433+8.31*retreat;
     float z1=max(z0+.01,head);
     float k=hullStop;
     section(-.753,-.363,.804,.832,z0,z1,0);
     if(k>hullStop){
         vec3 spec=ho+hd*hullStop;
         float wave=cut(.51,.0,abs(spec.z-head));
         vec3 aqua=mix(vec3(.053,.503,.87),ice,cut(-2.,-.216,spec.z-head));
         hullColor=mix(hullColor,mix(aqua,vec3(1.),wave),e(3479.,3486.)*(1.-retreat));
     }
 }
 if(f>3481.&&f<3577.){
    vec3 lip=ho+hd*hullStop;
    float sweep=lip.z+.42*lip.x-head;
    float top=box(lip.x,-1.923,.99,.032)*box(lip.z,-10.733,-1.467,.14)*box(lip.y,.735,1.023,.024);
    hullColor+=vec3(.177,.299,.232)*top*exp(-1.69*abs(sweep))*e(3481.,3492.);
    float latch=box(lip.x,-2.99,-.911,.011)*box(lip.z,-1.89,-1.38,.013)*box(lip.y,.899,1.216,.001);
    float pass=e(3505.,3538.);
    float z=abs(lip.x+1.583)-1.59*(1.-pass);
    hullColor=mix(hullColor,peony,.803*latch*e(3507.,3523.));
    hullColor+=vec3(.211,.727,.471)*latch*exp(-7.81*abs(z))*pass;
 }
 // The shore bearing rises into the empty slot, then unloads vertically at release.
 float ram=e(3504.,3539.);
 float final=e(3534.,3550.);
 float landing=1.313+.47*ram+.186*final-.089*hit1-.081*hit2-.719*e(3699.,3703.);
 if(landing>1.336){
     foil(vec2(-1.883,-.434),vec2(-1.599,-.721),vec2(1.303,landing),vec2(-1.167,-.32),1);
     section(-1.675,-.682,landing-.093,landing,-1.197,-.646,2);
     if(landing>1.523){
         section(-1.50,-1.31,1.341,landing-.09,-1.201,-.933,3);
         section(-1.081,-.886,1.341,landing-.09,-1.201,-.933,3);
     }
 }
// --
 float shine=e(3483.,3502.)*(1.-e(3528.,3544.));
 float pull=e(3486.,3533.);
 float wave=-ref.z-9.37+7.36*pull+.241*ripple;
 float path=exp(-.72*abs(wave))*cut(4.277,1.18,abs(ref.x+.48));
 reflection+=vec3(.205,.552,.477)*shine*path*cut(-.264,.11,ripple);
