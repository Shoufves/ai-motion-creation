// In the mirror the city lies flat. The lower and upper leaves rise at different
// rates. On their hidden faces the towers have become the teeth of a shuttle.
vec3 burst(){
    float t=phase(8283.,8310.);
    float a=hit(8283.23,5.26), b=hit(8292.,5.45), c=hit(8300.65,6.);
    float drive0=drive(8310.,7.);
    vec2 pivot=vec2(.1422,.07)+vec2(-.26*b+.18*c,-.11*a+.21*b-.12*c);
    vec2 p=rot(pos-pivot,.20944-.11*a-.27*b+.28*c);
    float x=p.x;
    float y=abs(p.y);
    float s=p.y>0.?1.:-1.;
    float near=drive0*1.42+.26*a+.14*b;
    float tear=pow(max(.01,1.-.29*abs(x)),1.9);
    float raw=dust(vec2(.59*x-.174*t,.78*p.y));
    float slit=(.014+.143*a+.214*b+.31*c+.79*drive0)*tear;
    float align=(s>0.?1.:.69);
    float gap=slit*align+.018*a*raw;
    float r=y-gap;
    float roll0=.09*a+.21*b+.16*c;
    float flex=max(.19,cos(roll0*2.56));
    float z=1.+near+.49*y;
    vec2 uv=vec2(.5+(x+.25*s*roll0)/(3.6*z),.51-.47*s*r/(z*flex));
    vec3 first=coast(uv,true);
    vec3 print0=coast(uv,false);
    float scratch=texture(street,flip(uv)).r;
    vec3 col=mix(first,print0,smoothstep(.08,.97,a)*.85);
    vec3 hue=s>0.?vermilion:mint;
    float strip=r-.17*(.13+b);
    vec3 under=print3(.17+.71*scratch+.16*raw,ink,hue,vellum);
    col=mix(col,under,stroke(strip-.022,.046+.061*b));
    col=mix(col,ink,stroke(strip-.088,.021+.17*c));
    col=mix(col,white,stroke(strip+.014,.007));
    col=mix(col,hue,stroke(strip+.097,.015));
    // As the city peels, recognizable structures lift off both colour plates.
    for(int i=-2;i<=2;i++){
        float j=float(i);
        float fold=hit(8285.6+abs(j)*2.2+(s<0.?2.1:.0),6.);
        float height=(.16+.32*abs(j)+.31*c)*fold;
        float tx=(.32+.65*j+.18*s)*(1.+.56*c+drive0);
        vec2 hand=vec2((x-tx-.23*s*r)/(height+.012),r/(height+.012));
        if(height>.01)col=spire(col,hand,j,hue);
    }
    float ink0=.6*cloud(vec2(.51+x*.21,.79+.61*p.y))+.38*cotton(vec2(.28*x,.61-.49*p.y));
    vec3 through=mix(vellum,print3(ink0,lead,china,white),.21+.69*c);
    col=mix(col,through,smoothSign(-r));
    col=mix(col,hue,stroke(r-.027,.018));
    col=mix(col,vellum,stroke(r+.021,.038));
    vec3 iris=mix(ink,lead,.21+.34*exp(-3.*length(p)));
    iris+=vec3(.09,.23,.48)*exp(-16.*y);
    iris=mix(iris,white,stroke(p.y,.007));
    col=mix(iris,col,.039+.961*smoothstep(8282.8,8286.83,f));
    // A long central flash, then the crease itself carries the star.
    vec2 q=p/max(.18,.13+1.32*a+1.13*b);
    float hit0=four(q*vec2(.5,.76));
    float shade=1.-ease(8287.,8295.);
    col=mix(col,ice,.72*shade*smoothSign(hit0+.23));
    col=mix(col,white,shade*smoothSign(hit0));
    for(int i=0;i<12;i++){
        float k=float(i);
        float turn=TAU*hash(k+.2);
        vec2 d=rot(p,turn);
        float peel=d.x-.22*hash(k+.45)-.75*b-1.57*c;
        float nib=peel-.56*hash(k+.01);
        float mark=stroke(d.y,.009+.014*hash(k)*peel)*stroke(nib,.371)*smoothSign(peel);
        col=mix(col,i%3==0?hue:white,mark*a);
    }
    col+=vec3(.67,.58,.53)*exp(-14.*y)*(.36+shade*.96)*(.23+.77*a);
    return col;
}

vec3 stacks(){
    float t=phase(8310.,8354.);
    float a=mark(3.), b=mark(4.), c=mark(5.), d=mark(6.), e=mark(7.);
    float rush=drive(8354.,8.);
    float flight=.24*a+.41*b+.72*c+.65*d+.77*e+1.43*rush+2.41*t;
    float bank=.074-.27*a+.14*b+.28*c+.17*t-.11*e;
    vec2 eye=vec2(.34-.59*a-.37*b+.76*c+.35*d-.3*e,.05+.32*a-.27*b+.24*c-.16*e);
    vec2 q=rot(pos-eye,bank);
    float fov=1.48-.19*a+.21*b-.34*rush;
    float pz=flight;
    float py=.69+.25*a+.29*b-.39*c+.14*d+.17*e;
    float px=.12+.27*sin(.6*flight);
    vec3 sky0=plate(vec2(.42+.132*q.x-.016*flight,.62-.271*q.y),vellum);
    vec3 col=mix(sky0,vellum,.28+.38*sat(q.y));
    col=mix(col,mix(ice,vellum,.46),.46*smoothstep(.0,.32,q.y));
    float edge0=-q.y;
    if(edge0>.0){
        float depth=py*fov/edge0;
        float x=px+q.x*depth/fov;
        float z=depth+pz;
        vec2 uv=vec2(.37+x*.34,.58+z*.41);
        float table=texture(street,flip(uv)).r;
        float tissue=dust(vec2(x*.66,z*.59));
        float leaf=(z-.71)/.94;
        float line=fract(leaf);
        float page=mix(.25,.78,line);
        vec3 floor0=print3(.16+.61*page+.21*table+.19*tissue,lead,china,vellum);
        float shadow=fract(leaf-.29*x);
        float polygon=stroke(shadow-.12,.11*sat(abs(x)+.24))*.63;
        floor0=mix(floor0,lead,polygon);
        floor0=mix(floor0,ink,stroke(line-.037,.031));
        floor0=mix(floor0,ice,stroke(line-.061,.008));
        float river=(x-.14*sin(.91*z))*1.64-.023*tissue;
        float fault=smoothstep(.16,.86,table);
        vec3 stone0=print3(.24+.47*table+.27*tissue,lead,cobalt,ice);
        floor0=mix(floor0,stone0,stroke(river,.198+.047*tissue));
        floor0=mix(floor0,mint,stroke(river+.15,.009+.019*fault)*.63);
        floor0=mix(floor0,vermilion,stroke(river-.18,.016)*fault*.66);
        floor0=mix(floor0,vellum,stroke(river+.03*tissue,.012+.054*fault)*.91);
        floor0=mix(floor0,vellum,stroke(abs(river)-.26,.007)*.62);
        col=mix(vellum,floor0,1.-smoothstep(5.,14.,depth));
    }
    // The underside of the folded harbour lives on a second perspective
    // plane. Leave a curved cutaway at the vanishing point, not a flat veil.
    float deck=2.56;
    if(q.y>.035){
        float depth=(deck-py)*fov/q.y;
        float x=px+q.x*depth/fov;
        float z=depth+pz;
        vec2 uv=vec2(.43+.183*x,.47+.137*z);
        float lint=dust(vec2(.44*x,.31*z));
        vec3 bay=coast(uv,false);
        float page=dot(bay,vec3(.24,.67,.09));
        float rib=fract((z-.71)/2.82);
        float arc=abs(x-.14*sin(.69*z))-.58-.11*sin(.81*z);
        float gap=smoothSign(arc+.034*lint);
        vec3 foil=print3(.11+.66*page+.16*lint,ink,cobalt,ice);
        foil=mix(foil,ink,stroke(rib-.057,.041)*.69);
        foil=mix(foil,ice,stroke(rib-.09,.009)*.74);
        foil=mix(foil,ink,stroke(arc-.17,.071));
        foil=mix(foil,ice,stroke(arc-.076,.034));
        foil=mix(foil,mint,stroke(arc-.013,.016));
        float haze=1.-smoothstep(5.3,10.9,depth);
        col=mix(col,foil,haze*gap);
    }
    for(int i=11;i>=0;i--){
        float j=float(i);
        float depth=.71+.94*j-pz;
        if(depth<.013)continue;
        float hand=i%2==0?1.:-1.;
        float a0=hit(8309.7+3.19*j,5.84);
        float y=(q.y/fov)*depth+py;
        float x=q.x/fov*depth+px;
        float centre=hand*(.79+.27*hash(j+.91));
        float h=.57+hash(j+.71)*.87+.46*a0;
        vec2 v=vec2(x-centre,y);
        float reach=hand*x-.29;
        vec2 scene=vec2(.29*v.x+.47,1.-(.43*y+.11)*1.34);
        vec4 skyline=texture(town,flip(scene));
        vec3 fog=print3(skyline.r,ink,lead,vellum);
        float sheet=skyline.a*smoothSign(reach)*smoothSign(scene.y)*smoothSign(y);
        vec3 place=mix(col,fog,sheet);
        float hinge=mix(.08,.99,max(a0,.57));
        vec2 tower=vec2(hand*v.x/max(.63,h),y/(h*hinge));
        vec2 twin=vec2(hand*v.x*1.33-.459,.843*y);
        // Upright halftone pages alternate with their inverted facsimiles.
        if(i%3==1){
            float ceiling=deck-.067-.039*sq(min(1.,abs(v.x)));
            float hanging=ceiling-y;
            float edge=hand*x-.48-.11*sin(.63*j);
            float socket=smoothstep(-.32,.31,edge);
            float reach0=.16+.84*socket;
            vec2 print0=vec2((-hand*v.x+.014)/.83,hanging/.83);
            vec2 panel=vec2(.49+v.x*.27,.99-.83*hanging/reach0);
            vec4 ceiling0=texture(town,flip(panel));
            float depth0=smoothSign(edge+.16)*smoothSign(hanging+.009);
            float building=ceiling0.a*smoothSign(panel.y);
            vec3 reverse=print3(.073+.89*ceiling0.r,ink,cobalt,white);
            place=mix(place,reverse,building*depth0);
            float girder=hanging+.059+.31*sq(max(.0,-edge));
            float taper=smoothstep(-.36,.24,edge);
            float heel=stroke(girder,.081*taper)*smoothSign(edge+.35);
            float fret=fract(.67*j+v.x*7.);
            vec3 brace=mix(lead,ink,step(.41,fret));
            brace=mix(brace,hand<0.?mint:vermilion,stroke(girder+.049*taper,.013*taper));
            brace=mix(brace,vellum,stroke(girder-.046*taper,.008*taper));
            place=mix(place,brace,heel);
            place=spire(place,print0,j,hand<0.?mint:vermilion);
        }
        tower.x+=4.6*(tower.x-.18*sq(sat(tower.y)))*smoothstep(.944,1.,tower.y);
        twin.x+=4.6*(twin.x-.18*sq(sat(twin.y)))*smoothstep(.944,1.,twin.y);
        place=spire(place,tower,j,hand>0.?vermilion:mint);
        place=spire(place,twin,j,mint);
        col=mix(place,col,smoothstep(2.4,9.74,depth));
    }
    col=spark(col,q,.046+.031*a+.092*rush,.11,1.03);
    return col;
}

vec3 tower(){
    float t=phase(8354.,8389.);
    float a=mark(8.), b=mark(9.), c=mark(10.), d=mark(11.);
    float lift=drive(8389.,7.);
    vec2 pivot=vec2(.24-.42*a-.41*b+.58*c+.37*d,.19-.42*a+.59*b-.22*d);
    vec2 q=rot(pos-pivot,.21+.39*a-.14*b-.43*c+.28*d);
    float drift=.31*a+.42*b+.61*c+.79*d+.88*t;
    float h=1.19+.98*a+.61*b+1.04*c+1.78*d+1.87*lift;
    float s=cloud(vec2(.36*q.x-.11*drift,.81-.44*q.y+.19*drift));
    float fog=cotton(vec2(.32*q.x-.067*drift,.74-.38*q.y));
    vec3 col=print3(.38+.61*s+.21*fog,china,ice,vellum);
    float canopy=q.y+.47-.19*q.x*q.x-.38*b-.49*c;
    vec4 cut=texture(town,flip(vec2(.32+.28*q.x-.15*t,1.+canopy*.77)));
    col=mix(col,print3(cut.r,ink,lead,vermilion),cut.a*smoothSign(-canopy));
    col=mix(col,vermilion,stroke(canopy,.019));
    col=mix(col,ink,stroke(canopy+.054,.009));
    for(int i=0;i<6;i++){
        float j=float(i);
        float side=i%2==0?-1.:1.;
        float scroll=fract(.22*j+.31*drift);
        float s0=.32+scroll*.79;
        vec2 sp=vec2((q.x-side*(.52+scroll*1.32))/s0,(q.y+1.34+scroll)/s0);
        col=mix(col,ink,smoothSign(.02-sp.y));
        col=mix(col,mint,stroke(sp.y+.06,.024));
        col=spire(col,sp,j,vermilion);
    }
    // One lifted white building occupies the entire frame. Its shadow dives
    // the other way, exposing the cobalt tooth which makes the same profile.
    vec2 v=q/h;
    float tip=1.-v.y-.08+.17*t;
    vec2 w=vec2(v.x+.113,1.-tip+.78);
    vec2 inverse=vec2(-v.x+.014,.83-v.y);
    float tint0=stone(vec2(.51+.26*q.x,.84-.31*q.y));
    col=mix(col,print3(tint0,ink,lead,vellum),smoothSign(-inverse.y)*.83);
    col=mix(col,mint,stroke(inverse.y,.016));
    col=spire(col,inverse,0.,vermilion);
    col=spire(col,w,1.,mint);
    float k=q.y-.16*q.x+.31*sq(q.x)-.37+.64*b-.61*c;
    float ink0=dust(vec2(q.x*.26-.51*drift,1.31*k));
    float print0=stone(vec2(.41*q.x-.39*drift,.51-.69*k));
    vec3 face=print3(.17+.67*print0+.28*ink0,ink,lead,ice);
    float band0=k+.12*ink0;
    float tipX=.42+.29*t+.23*lift;
    float thick=(.13+.93*lift+.19*abs(q.x))*smoothstep(-.18,.81,tipX-q.x);
    float mask0=stroke(band0*mix(1.,.98,t),thick)*smoothSign(-q.x+tipX+.17);
    col=mix(col,face,mask0);
    col=mix(col,mint,stroke(k+.07,.039)*mask0);
    col=mix(col,vellum,stroke(k+.136,.011)*mask0);
    col=mix(col,ink,stroke(band0+thick,.009)*mask0);
    col=mix(col,white,stroke(band0+thick-.034,.009)*mask0);
    return col;
}

vec3 fold(){
    float t=phase(8389.,8424.);
    float a=mark(12.),b=mark(13.),c=mark(14.),d=mark(15.);
    float x=-.57+.36*a+.39*b-.76*c+.42*d;
    float y=-.12+.32*a-.33*b-.24*c+.43*d;
    float launch=drive(8424.,8.);
    vec2 p=rot(pos-vec2(x,y),-.22+.39*a+.31*b-.15*c-.61*d);
    float drift=.27*a+.31*b+.62*c+.74*d+t;
    float v=cloud(vec2(.38*p.x+.44,.78-.38*p.y+.18*t));
    float plate0=stone(vec2(.43+.39*p.x,.62-.43*p.y-.24*drift));
    float print0=texture(street,flip(vec2(.27*p.x-.23*drift,.67-.41*p.y))).r;
    vec3 col=print3(.21+.64*v+.23*plate0,lead,vermilion,vellum);
    float height=1.13+.44*a+.37*b-.62*c-.31*d;
    for(int i=0;i<5;i++){
        float j=float(i);
        vec2 q=rot(p,-.59+.33*j+.06*drift);
        float blade=.21+.06*j;
        float flight=hit(8388.4+j*4.39,6.1);
        float reach=q.y+.14-1.27*(1.-flight);
        float w=blade*max(.0,reach+.06);
        float cut=abs(q.x)-w;
        float k=reach+.52*print0;
        vec3 ink0=print3(.61*print0+.26*plate0+.17*k,ink,lead,ice);
        ink0=mix(ink0,i==1?mint:vellum,stroke(cut+.064,.019));
        col=mix(col,ink0,smoothSign(-cut)*smoothSign(reach));
    }
    float line=p.y+.24*p.x-.16*sq(p.x);
    float opening=(.084+.079*p.x*p.x)*(1.+.91*d+5.83*launch);
    vec3 image=plate(vec2(.37+.24*p.x-.43*drift,.66-.69*line),white);
    col=mix(col,ink,stroke(line,opening+.055));
    col=mix(col,vellum,stroke(line,opening+.033));
    col=mix(col,image,stroke(line,opening));
    col=mix(col,mint,stroke(line+.7*opening,.013));
    col=mix(col,white,stroke(line,.006));
    float w=.071+.031*a+.043*b+.026*c+.128*launch;
    vec2 hinge=rot(p-vec2(.017,.012),-.19);
    float inset=four(hinge/w);
    col=mix(col,ink,smoothSign(inset+.41));
    col=mix(col,mint,smoothSign(inset+.23));
    col=mix(col,white,smoothSign(inset));
    return col;
}
void main(){
    if(f<8310.)finish(burst());
    else if(f<8354.)finish(stacks());
    else if(f<8389.)finish(tower());
    else finish(fold());
}
