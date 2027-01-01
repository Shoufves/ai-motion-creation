uniform sampler2D Vitreum,Nocturne,Enamel,Watershed,Pliocene,Seracs,Yonder,Vane,Typhoon;
uniform vec3 loc,last;
uniform vec2 load;
uniform float page;
in vec3 worldpt;
in float eye,mark;
uniform int family;
const vec3 coal=vec3(.007,.014,.132),cream=vec3(1.,.977,.916),ultra=vec3(.011,.173,.632);
float cut(float d,float w){
    float a=max(.00036,.61*fwidth(d));
    return ss(w+a,w-a,abs(d));
}
float rag(vec2 st){
    vec2 k=floor(st);vec2 q=fract(st);
    return mix(mix(hash(k),hash(k+vec2(1,0)),q.x),mix(hash(k+vec2(0,1)),hash(k+1.),q.x),q.y);
}
void main(){
    float a=uv.x,b=uv.y;
    float s=a-.5,x=2.*s;
    float t=mark,j=float(family),sel=mod(mark,4.);
    float m=mark-page;
    // The next engraving is small and still in shadow; the farther ones remain on its reverse.
    if(m>3.88||eye<=.09)discard;
    float side=mod(t+j,2.);
    vec2 g=vec2(side>.5?1.-a:a,b);
    vec2 cloth=vec2(g.x,.14+.76*g.y+.16*x*x);
    vec2 grain=vec2(a,b*.83)+t*.743;
    float tow=.028*(rag(grain*36.)-.5)+.011*(rag(grain*172.)-.5)+.004*(rag(grain*581.)-.5);
    float stem=.023+.034*sin(7.*s+.31*t)+.078*x*x;
    float width0=(1.-sq(x))*ss(.993,.732,abs(x));
    float concave=(family==1?.31:.62)*width0;
    vec3 c=cream;
    float d=b-stem, limit=concave;
    float grainy=.0;
    vec3 air=texture(Stratum,ping(cloth+vec2(.08*sel,.107*j))).rgb;
    vec3 e=texture(Vitreum,ping(vec2(.22+.89*g.x,.96-.81*b-.25*s+.107*sel))).rgb;
    vec3 e2=texture(Nocturne,ping(vec2(.22+.61*g.x,.81-.81*b+.15*s+.075*sel))).rgb;
    float haze=lum(air),h=lum(e),sh=lum(e2);
    float opposite=ss(.11,.72,load.y);
    // Lunar glass: chalk on the upper face, a moving water mirror within the fault.
    if(t<4.){
        d-=.026+.091*h+.034*cos(9.*s-.54*t);
        limit+=.125*h*width0;
        c=palette(h+.16*haze,coal,ultra,ice,white);
        if(sel==2.)c=mix(c,air,ss(.159,.18,d+.054*sin(9.*x)));
        if(sel==3.)c=mix(cream,mix(skyfield(vec2(s,b-.4),vec4(.3,.08,.32,.0),.0,.0),e,.52),ss(.016,.008,sh-.11));
        c=mix(c,china,cut(d+.073*sin(4.*a)-.115,.008));
        c=mix(c,side>.5?rose:lapis,cut(d-.051,.0041));
        c=mix(c,coal,cut(d-.24+sin(a*19.)*.086,.01)*ss(.34,.62,h));
    }else if(t<8.){
        // A windblown scarlet petal: its colour separates from the cyan blind print.
        vec2 st=vec2(g.x*.83+.035,.83-.755*b-.39*s+.121*(sel-1.));
        vec4 vein=texture(Vane,ping(st));
        vec3 enamel=texture(Enamel,ping(st)).rgb;
        float k=lum(enamel);
        float l=.118+.096*sin(6.*g.x+sel)-.155*s;
        d-=.063+.053*sh+.08*sq(sin(x*6.+sel));
        limit+=.25*width0*(.78-k);
        float signet=ss(l+.018,l-.018,b-.07*h);
        vec3 hot=mix(rose,cream,ss(.46,.65,k));
        vec3 cool=palette(k,coal,lapis,ice,cream);
        c=mix(side>.5?hot:cool,side>.5?cool:hot,signet);
        c=mix(c,mix(vein.rgb,cream,.2),vein.a*(.73+.22*side));
        if(sel==3.)c=mix(c,enamel,.81);
        c=mix(c,china,cut(b-l-.057*h,.004));
        c=mix(c,lapis,cut(d-.017,.003));
        if(family==1&&k<.129&&d>.039)discard;
    }else if(t<12.){
        // A coastline printed on the torn lamina. The white reserves become the peaks.
        vec2 map=vec2(.1+.757*g.x,.685-.813*b+.384*s-.055*sel);
        vec3 high=texture(Watershed,ping(map)).rgb;
        float value=lum(high);
        d-=.161*(1.-value)+.08*h;
        limit+=.163*width0*h;
        float cutcoast=ss(.2,.67,value);
        float wall=.03+.49*value+.14*sh;
        if(b>wall&&sel!=1.)discard;
        c=mix(high,billow(map,map*202.,value),.52);
        if(sel==1.||family==1)c=palette(value,cream,ice,lapis,coal);
        if(sel==3.)c=mix(c,rose,ss(.6,.29,value-.09*sh)*.81);
        float shoreline=.118+.31*h+.129*s;
        c=mix(c,side>.5?cream:ultra,cut(d-shoreline,.026));
        c=mix(c,side>.5?rose:ice,cut(value-.49,.037)*ss(.56,.41,d));
    }else if(t<18.){
        // A blind impression is exposed by six offbeat cuts running through its grain.
        vec2 st=vec2(.08+.858*g.x,.046+.848*b+.055*sel-.074*s);
        vec3 cove=texture(Pliocene,ping(st)).rgb;
        vec3 city=texture(Seracs,ping(vec2(g.x,.197+.838*b+.09*sel))).rgb;
        float k=lum(cove),l=lum(city);
        float fold=.078+.065*sin(16.*a-.7*t)+.038*sin(31.*a+sel);
        d-=fold+.044*k;
        limit+=.132*width0;
        float reverse=ss(-.021,.021,b-.36+.166*s+.079*h+.119*(sel-1.55));
        float space=ss(.037,.303,k)*ss(.76,.36,b);
        vec3 album=palette(k,cream,ice,lapis,coal);
        vec3 dusk=palette(k,coal,blue,side>.5?rose:jade,cream);
        if(t>=15.){dusk=mix(dusk,mix(city,ultra,.09),ss(.16,.27,l));album=mix(album,air,.41);}
        float bloom=ss(.09,.0,abs(b-.16-.29*opposite+.141*x))*ss(.49,.23,abs(s+.16*(sel-2.)));
        c=mix(album,dusk,reverse);
        c=mix(c,mix(rose,ice,side),.5*bloom*ss(.13,.62,k));
        float drill=length(vec2(x+.43-.15*sel,(b-.33+.17*x)*1.54));
        float hollow=drill-.193-.067*sh;
        if(hollow<.0)discard;
        c=mix(c,side>.5?ultra:cream,cut(hollow-.031,.017));
        c=mix(c,mix(ultra,ice,k),.16*ss(.63,.1,k));
        c=mix(c,side>.5?rose:ultra,cut(b-fold-.26+.11*x,.012));
        c=mix(c,china,cut(d-.022,.004)+.3*space*cut(k-.36,.057));
        if(t==14.||t==17.)d-=.021*floor(4.*sin(23.*a));
    }else if(t<22.){
        // A raked storm front opens from dark water into a bank of white cloud.
        vec4 storm=texture(Typhoon,ping(vec2(.17+.756*g.x,.16+.836*b+.081*s-.056*sel)));
        float k=mix(sh,lum(storm.rgb),storm.a*.71);
        d-=.039+.18*(1.-haze)+.034*sh;
        limit+=.165*width0;
        c=mix(e2,palette(k,lapis,ultra,ice,white),.6);
        if(t>=20.)c=mix(c,air,.76*ss(.12,.416,haze));
        if(family==2)c=palette(haze,coal,lapis,china,cream);
        c=mix(c,ice,cut(k-.22,.014));
        c=mix(c,cream,cut(d+.071*sh-.059,.0041));
    }else{
        // Two leaves of the last sky. The white cut surface turns over into the black medium.
        float c1=.107+.072*sin(8.*a+sel)+.088*sh+.025*haze;
        float p=.041+.192*x*x+.011*cos(19.*a);
        d-=.03+.075*sh+.044*haze;
        limit+=.156*width0;
        vec2 st=vec2(.021+g.x,.16+.819*b+.12*sel);
        vec3 raw=texture(Watershed,ping(st)).rgb;
        float k=lum(raw);
        vec3 castSky=mix(ultra,skyfield(vec2(s,b-.47),vec4(.37,-.13,.5,0.),.0,.4),.73);
        c=mix(cream,castSky,ss(c1-.005,c1+.003,d+.082*s));
        if(t<26.)c=mix(c,mix(air,white,.28),ss(.013,.096,.5*d+haze-.61));
        else c=mix(c,side>.5?raw:palette(k,cream,ice,lapis,coal),ss(-.004,.004,d-p)*.897);
        if(family==1)c=mix(blue,cream,ss(.013,.028,d-p-.075*sh));
        c=mix(c,mix(rose,ice,side),cut(d-p-.017,.007));
        if(t>27.)c=mix(c,mix(lapis,cream,haze),.44*mezz(st*168.,.31));
    }
    d+=tow;
    limit=min(limit,.883-.24*sq(x)-stem-.04*sh);
    if(d<.0||d>limit+.5*tow||width0<.002||b>.966-.11*x*x+.032*h)discard;
    float edge=min(d,limit-d);
    float fibre=ss(.016+.008*sh,.001,edge);
    c=mix(c,mix(white,ice,.13),fibre*.83);
    float fall=ss(.27,1.,b);
    float inked=mezz(vec2(a*310.,b*127.),.356);
    c=mix(c,mix(c,night,.24),inked*ss(.18,.65,fall));
    vec2 ray=(worldpt-loc).xy/(worldpt.z-loc.z);
    vec2 toward=(last-loc).xy/(last.z-loc.z);
    float near0=length(ray-toward);
    float fog=ss(1.12,3.65,m+.42*j+.19*h);
    float hide=ss(.132,.042,near0)*ss(.27,1.38,m);
    vec3 farplane=texelFetch(Yonder,ivec2(gl_FragCoord.xy),0).rgb;
    float relief=ss(.22,.03,edge)*ss(.12,.29,b);
    vec3 body=c*(1.-.23*relief)+.031*load.y*ice*(.7+fibre);
    pixel=vec4(mix(body,farplane,max(fog,hide)),1.);
}
