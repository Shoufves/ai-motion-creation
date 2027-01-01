uniform sampler2D Rosace;
vec3 glazeScroll(vec2 a){
    vec3 tile=texture(Rosace,ping(a)).rgb;
    return mix(tile,vec3(1.,.27,.39),ss(.021,.002,abs(tile.g-.31))*ss(.17,.71,tile.r));
}
// The registration of the displaced ink is tied to the suspended station, not to the lens.
vec3 striking(vec2 t){
    int n=family-70;
    float x=t.x-.5, y=t.y;
    float phase=f-mark;
    float seed=float(n);
    float breath=ss(-.613,1.18,phase+4.39-.75*x);
    float pin=ss(-.56,.43,phase-.65*x);
    float side=ss(.43,.0,abs(x));
    float fall=abs(x)+.067*y;
    vec3 brine=nerve(vec2(.438+1.23*x,y*.812+.106));
    vec3 enamel0=enamel(t);
    vec3 glaze=silk(vec2(y,.072+1.41*t.x));
    float k=lum(brine);
    float skin=lum(glaze);
    float left=sin(seed*1.34+4.*x);
    float edge=y-.025-.102*x*x-.069*k;
    if(n<3){
        // Three different cross sections of the lunar glass.
        float conch=.363+.157*left+.117*side;
        float sweep=edge-.021*sin(13.*x+.21*seed);
        if(fall>.482||sweep<0.||sweep>conch+.059*skin)discard;
        vec3 g=mix(blue,glaze,.78);
        if(n==1)g=scheme(skin+.46*k,ink,ice,milk);
        if(n==2)g=mix(brine,milk,ss(.41,.59,y+skin*.53));
        g=mix(g,milk,ridge(sweep-.018,.007));
        g=mix(g,n==1?blue:ice,ridge(sweep-.007,.003)+ridge(sweep-.105,.003));
        float burn=ss(.078,.017,abs(y+.11*left-1.+.6*breath-.15*x));
        return mix(g,n==1?coral:china,burn*.892);
    }
    if(n<7){
        // The call and the answer cut the same arris, one in the warm ink and one in reserve.
        float axis=.29+.16*sin(7.*x+seed)-.125*x;
        float i=edge+.053*left;
        float plum=ss(.454,.21,abs(x+.047*left));
        if(i<.004||i>(axis+.213*side)*plum)discard;
        vec3 n0=glazeScroll(vec2(.11+.374*t.x,y*.41));
        vec3 v=mix(n0,milk,ss(.1,.2,k));
        vec3 c=scheme(lum(v),ink,n%2==1?coral:sky,n%2==1?milk:ice);
        float undercut=i-.088+.043*sin(x*8.3);
        c=mix(c,n==3?blue:n==4?coral:n==5?ink:sky,ss(.013,.002,undercut));
        c=mix(c,milk,ridge(undercut+.013,.0031));
        c=mix(c,n%2==0?white:ice,ridge(i-.008,.011));
        return mix(c,glaze,ss(axis-.121,axis-.07,i)*.63);
    }
    if(n<13){
        // Six teeth of one painted soundboard. The reverse ink breaks through the cut BEFORE
        // each tooth arrives. The transient follows each tooth down into its own concavity.
        float j=seed-7.;
        float u=.047+.078*j+.509*t.x;
        float v=.887-.78*u+.64*(y-.32);
        vec4 sheet=texture(Shard,vec2(u,v));
        float valley=abs(x-.047*left);
        float tongue=(.244+.54*sq(max(.0,1.-2.3*valley))+.04*k)*ss(.456,.281,abs(x));
        float wire=.084+.108*sin(7.3*x+1.01*j)+.027*left;
        float channel=y-abs(wire)*.51-.18*sq(x);
        float cut=max(fall-.481,-channel);
        cut=max(cut,channel-tongue);
        if(cut>.0)discard;
        float value=mix(.21+.36*k,lum(sheet.rgb),sheet.a);
        vec3 first=mix(lapis,brine,.38);
        vec3 inked=mix(first,sheet.rgb,sheet.a);
        float press=ss(-1.29,-.54,phase+4.39-(.81+1.39*y+1.81*x+.33*left));
        float second=ss(-1.1,-.12,phase-1.11*x-.86*y);
        vec3 backing=n<10?mix(ice,white,.56):vec3(1.,.95,.87);
        float register0=.286+.133*k+.097*sin(16.*x);
        float mobile=1.-breath+.34*press+.21*pin;
        float etch=ss(.364,.523,value);
        vec3 enamel1=mix(inked,mix(backing,ink,etch),press);
        vec3 enamel2=mix(enamel1,mix(inked,white,.137),second);
        vec3 hot=n%3==2?coral:ice;
        float chisel=ss(.003,-.003,channel-register0+.053+.136*left);
        vec3 relief=mix(enamel2,mix(blue,inked,ss(.037,.22,k)),chisel*(1.-.48*press));
        relief=mix(relief,hot,ridge(value-.465,.057)*sheet.a*.811);
        float grill=.096+.427*sq(x-.13)+.083*left;
        float slots=ss(.431,.048,abs(x+.074))*ss(.084,.071,abs(channel-grill));
        float thread=sin(353.*(channel-grill));
        relief=mix(relief,n%2==0?milk:ice,slots*ss(.163,.8,thread));
        relief=mix(relief,hot,ss(.052,.045,channel)*(.46+.54*breath));
        return mix(relief,china,ridge(channel-.012,.0045));
    }
    if(n<17){
        float a=n==13||n==15?.0:.26;
        vec2 land=vec2(.18+.65*t.x+a*.67,.22+y*.627);
        vec4 foam=texture(Typhoon,land);
        vec3 cumulus=texture(Stratum,ping(.16+t*vec2(.84,.94))).rgb;
        float density=lum(cumulus);
        float threshold=edge-.108*density-.068*foam.a+.061*left;
        if(threshold<0.||threshold>(.611+.24*k)*ss(.486,.325,abs(x)))discard;
        vec3 deep=scheme(density,ink,sky,white);
        vec3 flake=mix(deep,foam.rgb,foam.a);
        if(n==13)flake=mix(ink,brine,ss(.14,.962,density));
        if(n==14)flake=mix(flake,night,ss(.34,.71,density)*.68);
        if(n==16)flake=mix(flake,lapis,.26);
        return mix(flake,milk,ridge(threshold-.012-.04*k,.007));
    }
    if(n<20){
        // The same two sides become the lintel and the brass return of the painted bell.
        float dent=y-.061-.29*x*x-.045*k;
        float rounding=ss(.497,.194,abs(x+.12));
        float cut=(.255+.368*rounding+.064*left)*ss(.427,.242,abs(x-.013));
        cut*=.96+.083*left;
        cut=min(cut,.938-(dent-y)*-1.);
        if(dent<0.||dent>cut||cut<.00015)discard;
        vec2 land=vec2(.116+.77*t.x,y*.347);
        vec3 detail=glazeScroll(n==17?.5*land+.51:land);
        vec3 inside=texture(Vault,ping(vec2(.26+.621*t.x,.36-.29*y+.14*x))).rgb;
        float ridge0=.108+.056*left;
        vec3 leftEdge=n==18?mix(blue,ice,.24):mix(white,rose,.24);
        vec3 colour=mix(mix(ink,inside,.692),detail,ss(.197,.221,dent+.063*left));
        colour=mix(colour,china,ridge(dent-ridge0,.012));
        colour=mix(colour,leftEdge,ss(.067,.061,dent));
        colour=mix(colour,ice,ridge(dent-.017,.003));
        return colour;
    }
    if(n==22){
        float station=t.x*119.+114.;
        float land=t.y-.5;
        float valley=.339-.059*sin(24.*t.x+.71)-.105*sin(13.*t.x+.274);
        float inner=abs(land+.043*sin(11.*t.x));
        float width0=valley*ss(.0,.105,t.x)*ss(1.,.861,t.x);
        if(inner>min(.46,width0))discard;
        float beat0=(station-144.)/15.62;
        int index=clamp(int(floor(beat0)),0,5);
        float on=float[6](10641.2,10650.,10658.7,10667.6,10676.3,10685.1)[index];
        float phase0=f-on;
        float halfstep=fract(beat0);
        float shot=ss(-.38,1.07,phase0-1.57*land-.891*(halfstep-.36));
        float spill=ss(.051,.223,abs(land));
        float arch=length(vec2((halfstep-.45)*.51,land+.046));
        float sweep=ss(.29,.31,arch);
        float gap=abs(land-.206*sin(9.*t.x));
        float tang=ss(.003,.02,abs(land)-.137);
        vec2 plate0=vec2(.048+.898*t.x,.847-.706*t.x+.873*land);
        vec4 mast=texture(Shard,plate0);
        float keylight=lum(mast.rgb);
        vec3 block=scheme(keylight,ink,blue,milk);
        vec3 dark=scheme(keylight,china,ice,ink);
        float front=ss(.41,.452,gap+.21*halfstep+.035*k);
        float chords=ss(.006,.0,abs(fract(arch*18.)-.5)-.056)*ss(.033,.008,fwidth(arch));
        float scroll=ss(.22,.26,arch-.03*cos(23.*land));
        vec3 plane=mix(block,dark,shot);
        plane=mix(plane,night,front*.64);
        plane=mix(plane,mix(ice,white,shot),chords*sweep*.718);
        plane=mix(plane,coral,ridge(inner-width0+.028,.009)*(.4+shot*.6));
        plane=mix(plane,china,ridge(inner-width0+.009,.005));
        plane=mix(plane,mix(lapis,ice,shot),ridge(gap,.013));
        float rise=phase0-1.57*land-.891*(halfstep-.36);
        return mix(plane,mix(ice,china,spill),ss(.46,.059,abs(rise))*.82);
    }
    vec4 print0=texture(Rosace,t);
    float b=n==20?.5:1.;
    if(abs(print0.a-b)>.186||abs(y-.5)>.496||abs(x)>.497)discard;
    vec3 layer0=print0.rgb;
    vec3 c=mix(layer0,mix(blue,milk,ss(.025,.7,lum(layer0))),.19);
    float bevel=.013*max(.0,sin(75.*t.x+31.*t.y));
    c=mix(c,ice,ss(.127,.012,abs(lum(layer0)-.37))*.336);
    return c;
}
