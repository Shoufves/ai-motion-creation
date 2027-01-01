// The printed water breaks back into relief. The pressure front, foam
// and reflected architecture follow three different surface coordinates.
vec3 milk=vec3(.968,.979,1.);
vec3 cobalt=vec3(.023,.144,.468);
vec3 relief(vec2 d,float h){
    vec2 axis=turn(-.09-.23*h)*d;
    float v=axis.y-.32*axis.x;
    vec2 a=vec2(axis.x-.12*sin(1.1*v+h),v+.13*axis.x*axis.x);
    return texture(tide,.5+.50*tanh(a*vec2(.91,1.44))).rgb;
}
vec3 flurry(vec2 p){
    float hit=ease(9898.,9919.);
    float respire=S(9909.,9950.);
    float tideway=ease(9933.,9956.);
    float regain=S(9951.,9989.);
    float reversal=S(9965.,10008.);
    vec2 q=(p-vec2(911.,533.))/1080.;
    float slope=.26-.06*respire-.39*regain;
    vec2 course=turn(slope)*(q-vec2(.32-.55*hit-.19*regain,.64-.64*hit+.21*regain));
    vec3 flow=relief(course,regain);
    float high=sm(.19,.87,flow.r);
    vec3 c=mix(cobalt,flow,.88);
    c=mix(c,milk,.085+.11*high);
    vec2 door=turn(-.27-.18*tideway)*(q+vec2(.38-.51*respire,.52+.22*hit+.47*tideway));
    vec2 arch=vec2(.59-.46*door.x,door.y+.29*door.x*door.x);
    vec4 top=texture(spires,abs(arch));
    if(arch.y<1.){
        vec3 sides=mix(ink,top.rgb,.38+.51*top.r);
        c=mix(c,sides,top.a*sm(.04,.36,arch.y));
    }
    vec2 shade=turn(-.25-.25*regain)*(q-vec2(.17,-.22+.25*respire-.46*regain));
    vec3 relief2=relief(shade,-.5+hit);
    float back=sm(.73,.77,relief2.r-.14*course.y-.07*course.x);
    c=mix(c,mix(cyan,milk,.8*relief2.r),back*.66);
    vec2 left=turn(.55+.21*regain)*(q-vec2(-.32,.44-.42*hit-.18*tideway));
    float curl=left.x-.32*left.y*left.y+.036*sin(left.y*9.+.067*f);
    vec3 froth=relief(vec2(curl-.24,left.y-.56+.4*hit+.13*regain),.5*respire);
    vec3 body=mix(vec3(.34,.75,1.),milk,.77+.25*froth.r);
    float crease=curl+.02-.18*froth.r+.033*flow.g-.17*regain;
    float sea=1.-sm(-.002,.002,crease);
    c=mix(c,body,sea);
    c+=cyan*edge(crease*1080.-11.,1.75)*.73;
    float fold=left.x+.52*left.y+.25-.66*respire-.08*hit;
    c=mix(c,flow,.46*sm(-.30,-.08,crease)*(1.-sm(-.24,.14,fold-.09*froth.g)));
    float turnline=(q.y-.19*q.x+.38*q.x*q.x+.27*flow.g)+.96-2.41*reversal;
    if(turnline<0.){
        vec3 film=mix(vec3(.03,.11,.37),lapis,.22+.59*flow.r);
        film=mix(film,relief2*.92+.10,.93*(1.-sm(.007,.020,crease+.005)));
        c=film;
        float ray=abs(fold+.14*sin(q.y*2.));
        c+=vec3(.02,.12,.13)*exp(-ray*8.);
    }
    c+=vec3(.54,.72,.68)*edge(turnline*1080.,1.62);
    return c;
}
vec4 sentinel(vec2 p,vec2 center,float magnify,float angle,float air){
    vec2 z=turn(-angle)*(p-center)/magnify+vec2(421.,710.);
    float t=f-9898.;
    float h=sm(341.,830.,z.x)*(1.-sm(252.,358.,z.y));
    float pull=sin(.078*t-.009*z.x+.32)*.61+.51*sin(.111*t-.015*z.x);
    z.y+=h*(41.*pull+air*41.)+14.*sm(292.,773.,z.x)*exp(-pow(abs(z.y-168.)/181.,2.));
    float hem=sm(471.,794.,z.x)*sm(488.,882.,z.y)*(1.-sm(938.,1011.,z.y));
    z.y+=hem*(47.*sin(.102*t-.007*z.x)-27.*air);
    z.x+=hem*(29.*cos(.072*t+z.y*.005)-13.*air);
    vec4 cel=sampleCut(figure,z/vec2(1024.,1536.));
    float hand=(1.-sm(140.,204.,z.x))*sm(683.,751.,z.y);
    cel.rgb=mix(cel.rgb,ink*cel.a,hand);
    vec3 dye=cel.rgb/max(.001,cel.a);
    float a=sm(.48,.96,dye.r);
    float cool=.47+.32*sin(.039*t+.0032*z.y);
    vec3 shade=mix(ink*.81,mix(lapis,milk,.81),a);
    vec3 lit=mix(shade,dye,.76);
    float sun=sm(.09,.25,sin(.004*z.x+.006*z.y+.094*f)+.19);
    lit=mix(lit,milk,.22*a*sun);
    lit*=1.-vec3(.31,.25,.13)*cool*(1.-sun);
    lit+=vec3(.02,.04,.09);
    return vec4(lit*cel.a,cel.a);
}
vec3 liftword(vec3 c,vec2 p){
    vec3 field=c;
    float split=S(9966.,9977.);
    float x=203.+164.*ease(9900.,9920.)+111.*split;
    float y=412.-39.*split;
    vec2 block=(p-vec2(x-19.,y+47.))/vec2(324.,439.);
    float spot=1.-sm(.49,1.22,length(block)-.16*texture(snow,p/frame).r);
    vec2 bottom=(p-vec2(x+162.,y+325.))/vec2(157.,113.);
    spot=max(spot,S(9976.,9996.)*(1.-sm(.50,1.08,length(bottom)-.12*texture(tide,p/frame).r)));
    float anchor=sm(-.32,.05,block.x)*sm(-.41,.1,block.y);
    field=mix(field,milk,.965*spot);
    field=addword(field,p,17,vec2(x,y),359.,9899.,ink);
    field=addword(field,p,18,vec2(x-89.,y+211.),134.,9926.,ink);
    field=addword(field,p,19,vec2(x+42.,y+219.),134.,9941.,ink);
    field=addword(field,p,20,vec2(x+155.,y+213.),86.,9957.,ink);
    field=addword(field,p,21,vec2(x-85.,y+348.),144.,9970.,ink);
    field=addword(field,p,22,vec2(x+52.,y+355.),130.,9984.,ink);
    field=addword(field,p,23,vec2(x+186.,y+347.),129.,9996.,ink);
    return mix(c,field,1.-S(10013.,10020.));
}
// Double exposure on the reverse face of the same world. Transverse
// velocity is integrated in the hanging ink, not the girl or the type.
float pump(float at,float width){
    float a=sat((f-at)/width);
    return 1.-(1.-a)*(1.-a)*(1.-a);
}
float pressTime(){
    return (f-9899.)*.009+.38*pump(9898.,14.)+.28*pump(9911.,12.)
       +.29*pump(9924.,10.)+.34*pump(9933.,12.)+.28*pump(9946.,12.)
       +.32*pump(9960.,11.)+.45*pump(9968.,14.)+.22*pump(9981.,18.)
       +.29*pump(9999.,16.);
}
vec3 indigo(vec3 d,float v){
    float u=sm(.34,.65,d.g);
    vec3 skyink=mix(vec3(.022,.07,.255),vec3(.031,.264,.795),sm(.06,.57,d.g));
    vec3 cloudInk=mix(skyink,mix(milk,cyan,.27),sm(.66,.82,d.g));
    return mix(d,cloudInk,v);
}
vec3 cutview(vec2 p,vec2 here,float scale){
    float s=pressTime();
    float lay1=pump(9898.,21.);
    float lay2=S(9918.,9934.);
    float lay3=pump(9933.,16.);
    float neg=step(9934.,f)*(1.-S(9949.,9969.));
    float dial=pump(9968.,42.);
    float meet=S(9979.,10015.);
    vec2 azimuth=here+vec2(128.-350.*lay1+352.*lay3-130.*dial,-353.+290.*lay1+87.*lay2-24.*dial);
    vec2 a=(p-azimuth)/1080.;
    vec2 v=turn(.19-.43*lay1+.63*lay3-.32*dial)*a;
    vec2 q=(p-vec2(1125.,460.))/1080.;
    vec3 skyworld=flurry(p);
    vec2 portal=vec2(.545+.38*v.x-.11*s,.52+.67*v.y+.104*s);
    vec3 ground=texture(tide,.5+.487*tanh(2.62*(portal-.5))).rgb;
    vec3 foreground=texture(snow,.5+.487*tanh(turn(.63)*v*1.88+vec2(-.3+.07*s,.07*s))).rgb;
    vec3 inv=mix(ink,mix(rose,lapis,.09),sm(.57,.782,ground.g));
    float italic=sm(-.74,-.3,q.x);
    vec3 base=mix(skyworld,indigo(ground,.85),.27+.48*italic);
    float radius=.93-.47*lay1-.105*lay2+.28*lay3-.297*dial;
    float tilt=v.y*(.72+.28*dial)-.36*v.x*(1.-dial);
    float r=length(vec2(v.x,tilt));
    float t=atan(tilt,v.x);
    float north=sat(.5+.5*cos(t-.83));
    // One large eccentric cut, defined by the print register rather than circles in screen space.
    float core=r-radius*(1.+.09*sin(3.*t-2.*s)*(1.-dial));
    float along=core+.037*(.5-foreground.b);
    vec2 mark=turn(-.18-.62*s)*(v/radius);
    vec2 tile=.5+.131*mark;
    vec3 block=texture(city,clamp(tile,.002,.998)).rgb;
    vec3 cityInk=mix(ink,cyan,sm(.15,.89,block.g));
    vec2 ice=turn(-.82*s+.9*lay2)*(v+vec2(-.08,.12));
    vec3 vapor=texture(cloud,.5+.47*tanh(ice*2.1+vec2(.21*sin(3.2*s),-.25*cos(6.21*s)))).rgb;
    float structure=sm(.42,.69,vapor.r+.11*block.g);
    vec3 field=mix(ultramarine0,az0,.55+.45*block.g);
    field=mix(field,mix(cyan,milk,.47*vapor.r),structure*.67);
    field=mix(field,ink,.65*sm(.06,.25,-core));
    float flash=sm(-.2,.4,sin(2.91*t+3.1*s));
    float groundside=sm(-.69,-.27,core/radius);
    vec3 skyprint=mix(lapis,cyan,sm(.29,.68,block.r));
    vec3 cloudbank=mix(ink,milk,sm(.13,.51,vapor.g+.21*block.r));
    skyprint=mix(skyprint,cloudbank,flash);
    field=mix(field,skyprint,groundside*.84);
    vec3 dye=mix(ink,rose,sm(.22,.64,block.g+.29*vapor.r));
    inv=mix(dye,milk,sm(.52,.77,vapor.g));
    inv=mix(inv,rose,.22+.65*sm(.06,.36,-core)*sm(.43,.84,sin(t+2.)));
    float swipe=neg*sm(-.43,.12,-v.y+v.x*.23+.37*sin(2.2*s+4.1*v.x));
    vec3 inside=mix(field,inv,swipe);
    inside=mix(inside,mix(lapis,ink,.70),.6*(1.-sm(.037,.28,length((p-here)*vec2(.0014,.00078)))));
    vec3 wash=mix(milk,indigo(foreground,.62),.71);
    float fold=sin(t*3.+s);
    float values=sm(.19,.78,block.g+.071*fold);
    vec3 coast=mix(ink,mix(az0,milk,values),values*.83+.14);
    coast=mix(coast,mix(ink,rose,1.-values),neg*(.3+.64*north));
    float bevel=1.-sm(.024,.09+.09*(.5+.5*fold),abs(core));
    vec3 field2=mix(wash,coast,bevel);
    float density=sm(-.08,.29,v.y-.52*v.x+.43);
    float plate=sm(-.002,.002,along);
    vec3 c=mix(base,mix(inside,field2,plate),.96*sm(-.87,-.14,q.x)*(.86+.14*density));
    c=mix(c,mix(rose,cyan,north),edge(1080.*along,5.));
    c=mix(c,ink,edge(1080.*(along-.009),2.));
    float spine=along+.045-.056*fold;
    c=mix(c,milk,(1.-meet)*.83*edge(1080.*spine,1.1));
    vec2 road=vec2(.5+(.29*t-.25*s),.27+(r-radius-.02)/(.727-.25*dial));
    vec4 aqueduct=sampleCut(lattice,mirrorX(road));
    float crowd=sm(-.58,.03,sin(t+.84+s*.57));
    if(road.y>.26&&r>radius){
        vec3 pier=mix(ink,milk,.32+.66*aqueduct.g);
        c=mix(c,pier,aqueduct.a*crowd);
    }
    // The surviving branch folds along the torn shore, one side a reserve,
    // the other in negative. The same white blossoms return with the shut lid.
    vec2 branch=turn(.86*s-.6)*(a+vec2(.015,.026));
    vec2 flowers=vec2(.42+branch.x*.62,.58+1.26*(branch.y-.58*radius));
    vec4 petals=sampleCut(botany,flowers);
    float relief=sm(.21,.84,petals.g);
    vec3 whites=mix(ultramarine0,mix(milk,rose,.14),relief);
    c=mix(c,whites,sm(.0,.089,min(min(flowers.x,flowers.y),1.-max(flowers.x,flowers.y)))*petals.a*sm(.16,.36,length(a))*sm(-.02,.14,abs(core))*sm(.19,.63,s)*.85);
    // The passing light cuts into the reverse layer of city ink.
    float bed=length(a)-radius*1.44+.31*v.x-.09*sin(4.*t-1.81*s);
    float wave=step(.0,bed)*(1.-sm(.034,.16,bed));
    c=mix(c,mix(az0,milk,sm(.37,.71,block.g)),wave*sm(.0,.47,a.y)*.68);
    // The upper and lower oppositely moving lands close down to the eyelid registration.
    float side=a.y+.41*a.x+.21*v.x*v.x;
    float bias=side-.092*ground.g;
    float lip=abs(bias)-(.49-.19*lay2+.073*lay3+.13*dial);
    float adj=sign(bias);
    vec2 fragments=vec2(.5+.57*v.x+.24*adj*s,.021+lip*.61);
    fragments.y+=.053*(foreground.r-.46);
    vec4 ridge=sampleCut(spires,mirrorX(fragments));
    vec3 rails=mix(ink,mix(az0,milk,.80),ridge.g);
    float sweep=1.-sm(.02,.26,lip);
    float eyespot=1.-sm(.27,.41,abs(bias));
    if(lip>0.){
        c=mix(c,mix(indigo(ground,.72),milk,.58),1.-sweep*.65);
        c=mix(c,rails,ridge.a*.86);
    }
    c=mix(c,adj>0.?cyan:rose,edge(1080.*lip,2.57));
    // Blank paper beside the type is cut from the same leaf.
    float margin=q.x+.123*q.y+.084*foreground.g-.067*q.y*q.y;
    float g=-.62+.09*dial-.031*sin(2.*s);
    c=mix(c,mix(foreground,milk,.14),1.-sm(g-.13,g+.03,margin));
    c=mix(c,mix(rose,cyan,sm(-.16,.29,q.y)),edge(1080.*(margin-g+.028),3.4));
    return c;
}
// Ridges press upward and overtake one another. Only the last lip is in front of her.
vec3 windward(vec3 c,vec2 p,vec2 here,float scale,bool inFront){
    float times[9]=float[9](9899.,9912.,9925.,9934.,9947.,9961.,9969.,9982.,10000.);
    for(int i=0;i<9;i++){
        float n=float(i);
        float t=f-times[i];
        if(t< -9.||t>21.)continue;
        float dir=i%2==0?1.:-1.;
        float y0=(t+1.)*(.077+.025*cos(1.4*n))+.34*pump(times[i]-.8,6.);
        float d=1.-.49*clamp(t*.069,-.29,1.);
        float phase=.17+.27*cos(n*1.31)+.23*y0;
        vec2 anchor=vec2(953.,575.);
        vec2 a=turn(dir*phase)*(p-anchor)/1080.;
        a.x*=dir;
        vec2 plane=a*d;
        float z=plane.y+y0-.758+.43*plane.x*plane.x+.09*plane.x;
        float span=.26+.12*sin(n*2.3);
        float w=z/span;
        float fwd=sm(.11,.48,plane.x);
        if(i%3==2)fwd=1.-fwd;
        bool over=i==0||i==3||i==5||i==7;
        if(over!=inFront)continue;
        vec2 cityuv=vec2(.35+.38*plane.x+.278*n-.28*y0,.27+.157*w);
        vec4 rail=sampleCut(lattice,mirrorX(cityuv));
        vec3 topo=texture(city,.49+.49*tanh(turn(1.94*n)*vec2(.93*plane.x,w*.36))).rgb;
        vec2 texturePos=vec2(.32+.55*plane.x+.08*y0,.5+w*.35);
        vec3 light=texture(cloud,mirrorX(texturePos)).rgb;
        float white=sm(.34,.76,.76*topo.r+.33*light.g);
        float width=1.-sm(.77,1.15,abs(w+.12*topo.g));
        float where=sm(-.81,-.63,plane.x)*(1.-sm(.9,1.33,plane.x));
        float solid=sm(-.013,-.003,w)*(1.-sm(.29,.74,w))*.98;
        float mask=max(rail.a*width,solid)*step(-.034,w)*where;
        vec3 dark=mix(ink,lapis,.17+.62*white);
        vec3 foam=mix(az0,milk,.65+.35*rail.g);
        vec3 tone=mix(dark,foam,sat(1.29*rail.g+.34*white));
        if(i==0||i==4||i==7)tone=mix(ink,cyan,sm(.37,.81,topo.g));
        if(i==3||i==8)tone=mix(ink,rose,.29+.71*white);
        float dash=edge(w*span*1080.,4.2);
        mask=max(mask,dash*where);
        tone=mix(tone,dir>0.?milk:rose,dash);
        float omit=sm(128.,265.,length((p-here)*vec2(1.,.73)));
        float area=over?fwd*(.04+.96*omit):sm(83.,229.,length((p-here)*vec2(1.,.65)));
        c=mix(c,tone,.89*mask*area*sm(-9.,-4.,t)*(1.-sm(14.,21.,t)));
    }
    return c;
}
vec3 buoy(vec3 c,vec2 p){
    float tilt=S(9899.,9945.);
    float catchup=S(9930.,9969.);
    float back=ease(9968.,10023.);
    vec2 r=arc(vec2(350.,435.),vec2(810.,534.),vec2(816.,239.),vec2(1044.,477.),ease(9898.,9955.));
    r+=vec2(94.,-251.)*S(9955.,10020.);
    vec2 pet=turn(-.75-(f-9899.)*.077)*(p-r);
    float span=122.-91.*S(9907.,9975.);
    pet/=span*vec2(1.,.24+.74*abs(sin(.091*f)));
    pet.y+=.29*pet.x*pet.x;
    return put(c,sampleCut(petal,pet+.5));
}
vec3 ascent(vec2 px){
    vec2 p=projectPage(px,.94);
    float jump=ease(9898.,9927.);
    float pass=S(9924.,9967.);
    float recede=ease(9968.,10026.);
    vec2 center=vec2(1425.-167.*jump-47.*pass-184.*recede,729.-204.*jump+38.*pass-48.*recede);
    float sz=.478-.157*jump-.055*pass-.155*recede;
    vec3 c=cutview(p,center,sz);
    vec4 fans=texture(objects,uv);
    c=mix(c,fans.rgb,fans.a);
    c=windward(c,p,center,sz,false);
    vec4 person=sentinel(p,center,sz,.54-.36*jump+.12*pass-.24*recede,pass);
    vec3 figureLuma=person.rgb/max(.001,person.a);
    float under=sm(9925.,9943.,f);
    vec3 tint=mix(ink,milk,sm(.25,.72,figureLuma.r));
    tint=mix(tint,mix(rose,milk,.25),sm(.12,.31,figureLuma.r-figureLuma.g));
    tint=mix(tint,mix(cyan,milk,.72),sm(9966.,10017.,f)*.91);
    person.rgb=mix(person.rgb,tint*person.a,under*.87);
    c=put(c,person);
    c=windward(c,p,center,sz,true);
    c=liftword(c,px);
    c=buoy(c,p);
    return c;
}
