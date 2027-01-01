uniform sampler2D View,Names,English,Vault;
const vec3 indigo=vec3(.004,.019,.197), milk=vec3(1.,.983,.944);
float cut(float v,float w){
    float a=max(.00042,.6*fwidth(v));
    return ss(w+a,w-a,abs(v));
}
float stroke(float v,float w,float x,float a,float b){
    return cut(v,w)*ss(a,a+.005,x)*ss(b,b-.005,x);
}
float flint(vec2 p,vec2 extent){
    p=abs(p)/extent;
    float slope=sqrt(p.x)+sqrt(p.y);
    return ss(1.035,.968,slope);
}
vec3 enamelled(vec3 col,vec4 glyphdata,float exposed,float sweep){
    float key=glyphdata.b/max(glyphdata.a,.005)*5.1;
    vec3 value=mix(white,vec3(.35,.71,.988),ss(.13,.97,key));
    value=mix(value,rose,ss(1.,1.89,key));
    value=mix(value,ice,ss(2.,2.98,key));
    value=mix(value,milk,ss(3.,4.,key));
    vec3 face=mix(value,lapis,sweep);
    return mix(col,face,exposed*glyphdata.a);
}
float struckAt(float t,float release){
    return ss(t-.81,t+.56,f)*ss(t+release,t+.46,f);
}
float rung(float t,float beat,float n){
    float a=clamp((f-t)/beat,0.,n);
    float stage=floor(a);
    return stage+1.-pow(1.-fract(a),3.);
}
// Keep the silhouettes at their registered depth. Compress only receding masonry,
 // rather than sampling beyond the painted vault or repeating its outer row.
float vaultUV(float t){
    float d=max(0.,t-.235);
    return min(.235,t)+d*(1.+2.8*d)/(1.+2.8*d+10.8*d*d);
}
vec3 world(vec2 p,float fast,float exitScale,float imprint){
    float open=ss(10930.,10954.,f);
    float travel=ss(10940.,11010.,f);
    float velocity=ss(11011.,11058.,f);
    float a=ss(11042.,11064.,f);
    float close=ss(11079.,11095.,f);
    float distance0=1.+.340*travel+.17*velocity+.67*exitScale;
    float rock=rung(10952.9,8.781,7.);
    float minor=rung(11023.,2.195,14.);
    float torque=ss(10950.,10992.,f);
    float fasten=ss(11008.,11041.,f);
    float slur=ss(11045.,11063.,f);
    float drive=(rock-.44)*.052-.032*minor;
    float lower=step(.0,p.y);
    float bottom=step(.0,p.y);
    float side=2.*bottom-1.;
    float local=side*p.y;
    float depth=ss(.18,.54,local);
    float vanishing=ss(10930.,10953.,f);
    float x=(p.x+.022)*(1.24-.24*open)/distance0;
    float y=local;
    float rib=.054*(1.-open)-.025*velocity+.015*sin(3.74*travel);
    float flip=.045*ss(10955.,10995.,f)-.04*velocity;
    float seal=.17*close;
    float off=.041+.011*depth+.013*open-.067*seal;
    float build=ss(10994.,11014.,f);
    float pit=ss(10972.,10993.,f);
    float overtake=ss(11019.,11042.,f);
    off+=.097*pit-.146*build+.173*overtake-.105*slur;
    off+=.071*ss(11004.,11012.,f)*ss(11033.,11020.,f);
    float roll=(1.-open)*(-.14+x*.04)+.149*ss(10955.,10978.,f)-.26*ss(10978.,11011.,f)+.111*fasten;
    vec2 wall=rot(roll*(1.-a))*p;
    float incline=side*wall.y;
    float afar=abs(wall.y)-.009*fast;
    float height=ss(.107,.51,afar);
    float row=sign(wall.y);
    float arch=.07*pow(1.23*abs(wall.x+.11*row),1.91);
    afar+=height*(arch*ss(10948.,10992.,f)+.041*row*(build-fasten))
         -.031*imprint*height;
    afar-=.043*height*ss(10946.,10994.,f)*row;
    float world_y=max(.0,(afar-off+.091*seal-.01*imprint)/(.92+.062*velocity+.94*exitScale));
    float parallax=height*height;
    float position=.5+(wall.x+.021)*(.446-.142*depth-.161*exitScale);
    position+=row*(.039-.058*travel+.051*velocity*depth);
    position+=row*(drive-.142)*(.105+.736*parallax)*ss(10952.,10971.,f);
    position+=.043*sin(3.14159*open)*wall.y;
    position=mix(position,.5+.464*atan((position-.5)*2.15),.77*depth);
    vec2 q=vec2(position,.5+row*vaultUV(world_y));
    q.x=.5+sign(q.x-.5)*vaultUV(abs(q.x-.5));
    vec3 stone=texture(Vault,q).rgb;
    float l=lum(stone);
    vec3 iceblue=mix(vec3(.016,.057,.269),lapis,ss(.07,.32,l));
    vec3 grain=palette(l,indigo,vec3(.073,.296,.681),ice,milk);
    float stamp=ss(11012.,11024.,f)*ss(11059.,11047.,f);
    float press=ss(.20,.46,local);
    vec3 colored=mix(stone,grain,.247+.58*stamp);
    vec2 ret=vec2(.5+(position-.5)*.77+.17*drive*row,.5+row*vaultUV(world_y*.71));
    ret.x=.5+sign(ret.x-.5)*vaultUV(abs(ret.x-.5));
    vec3 imprint1=texture(Vault,ret).rgb;
    float negative=ss(.899,.083,lum(stone));
    float sideMass=ss(10964.,10980.,f)*ss(11049.,11025.,f);
    colored=mix(colored,mix(ice,lapis,negative),sideMass*ss(.035,.187,height)*.43);
    colored=mix(colored,1.-grain.bgr,stamp*press*.07);
    float coast=ss(.075,.136,l)*ss(.104,.143,world_y);
    vec3 neb=texture(Nebula,ping(.5+vec2(.5*x+.024*travel,p.y*.818+.019*sin(8.*p.y)))).rgb;
    vec3 deep=mix(indigo,vec3(.024,.126,.51),.74*ss(.035,.31,afar));
    deep+=neb*vec3(.3,.55,.632);
    vec3 sky=mix(deep,colored,coast);
    float show=ss(.137,.283,lum(imprint1));
    float louver=wall.x*row+.177*row-.31*world_y;
    float cadence=ss(10945.,10981.,f)*ss(11079.,11057.,f);
    float reveal=louver+.871-.138*rock+.048*minor;
    float tooth=reveal+.454*sin(3.8*(world_y-.314))+.092*sin(9.*world_y);
    float rim=ss(-.007,.003,tooth);
    float glazeRib=cut(tooth+.003,.0037)+.68*cut(tooth-.021,.0015);
    vec3 silhouette=mix(vec3(.013,.097,.387),vec3(.008,.026,.216),ss(.132,.755,lum(imprint1)));
    vec3 wake=mix(ice,rose,.88*ss(.31,.86,lum(imprint1)));
    sky=mix(sky,mix(wake,silhouette,ss(.411,.514,lum(imprint1))),show*cadence*rim);
    sky=mix(sky,mix(ice,rose,.38),show*cadence*glazeRib);
    // The engraved reverse of the city travels above the paper, with the bottom offset by half a note.
    float toothed=step(.09,lum(stone));
    float shaft=ss(.07,.0,abs(louver-.701+.206*rock-.119*minor));
    float flash=ss(.00,.065,abs(wall.y))*shaft*cadence;
    sky=mix(sky,ice,.63*flash*coast);
    sky+=vec3(.42,.35,.36)*flash*ss(.322,.517,height)*(.73-.37*coast);
    float pastel=mezz(p*vec2(104.,115.),.318);
    float cloud=ss(.143,.52,local);
    float sweeping=ss(.083,.0,abs(x*.68+side*world_y-.037-(travel+velocity-1.)*.82));
    sky=mix(sky,vec3(.079,.426,.701),cloud*stamp*pastel*.322*(1.-coast));
    sky=mix(sky,white,.296*sweeping*coast);
    float streak=wall.y-.021*wall.x*wall.x-.017*(.39-open);
    float vein=exp(-abs(streak)*87.);
    float joint=ss(10952.,10940.,f)+ss(11078.,11094.,f);
    float crease=ss(.70,.01,abs(p.x));
    float width=mix(.00068,.00196,imprint)*(.46+.64*crease);
    sky+=vec3(.064,.406,.651)*vein*joint*crease;
    sky=mix(sky,white,cut(streak,width)*joint*crease);
    // Thin engraved changes of temperature, from one edge of the vault to its opposite face.
    float signX=wall.y<0.?1.:-1.;
    float curve=world_y-.208-.05*sin(2.7*position)-.019*position;
    float flag=ss(10947.,10965.,f)*ss(11046.,11022.,f);
    float break0=ss(.4,.01,abs(wall.x*.52*signX-travel+.48));
    sky=mix(sky,mix(rose,ice,bottom),flag*cut(curve,.00104)*break0);
    return sky;
}
vec4 latinAt(vec2 x){
    vec2 loc=(x+vec2(90.,42.))/vec2(1280.,384.);
    return plate(English,loc);
}
vec3 letterpress(vec3 c,vec2 p,float grow,float t){
    // A hooked stroke wound round a bell becomes the long upper beam of the T.
    float start=ss(10937.,10959.,f);
    float wind=ss(10972.,11011.,f);
    float end=ss(11000.,11025.,f);
    float k=.924+.076*start+.062*wind+.085*end;
    vec2 q=rot(-.075*cos(PI*start)*(1.-start)+.012*wind)*p;
    vec2 st=vec2(560.,158.)+q*vec2(853.,809.)/k;
    float w=st.x/1120.;
    float b=st.y/297.;
    float cut1=st.x-584.-.18*(st.y-144.);
    float side=st.x<585.?-1.:1.;
    float h0=ss(10941.,10955.,f);
    float h1=ss(10949.,10969.,f);
    float slip=side<0.?h0:h1;
    float rush=ss(10995.,11010.,f);
    float knock=ss(11006.,11021.,f);
    float pinch=ss(11004.,11022.,f-2.1*side+.010*abs(st.x-560.));
    st.x-=side*(1.-slip)*104.;
    st.y+=side*(1.-slip)*101.;
    if(side*(st.x-585.)<0.)return c;
    float rank=(.14+.83*w+.055*b);
    float incision=(.81*st.x+.203*st.y-.044*st.y*st.y/9.)/930.;
    float door=ss(10937.,10965.,f-.1)*1.24-.158;
    float throat=ss(10997.,11023.,f);
    float cleave=clamp(.511+.86*pinch,.5,1.19);
    float shutter=abs(w-.5)+.097*(b-.5)+.052*sin(14.*w);
    float blade=ss(.0,.016,door-incision)*ss(-.016,.006,shutter+.092-.77*pinch);
    float w2=st.x*.00088;
    vec2 probe=st;
    probe.y=(probe.y-145.)/max(.048,1.-.87*pinch)+145.;
    vec4 a=latinAt(probe);
    float burn=ss(.34,.02,abs(w2-.59+.1*b-.88*(wind-.48)));
    vec4 shadow=latinAt(probe+vec2(3.,-2.)*(.78+.42*grow));
    c=mix(c,mix(lapis,ice,.26),shadow.a*blade*.736);
    c=enamelled(c,a,blade,.0);
    c=mix(c,milk,.43*a.a*burn*blade);
    float t0=ss(10939.,10952.,f);
    float t1=ss(10962.,10984.,f);
    float span=t0*(1.-t1);
    float till=.158+.014*sq(p.x+.327);
    float arm=stroke(q.y+till,.00173,q.x,-.807,-.797+1.304*t0);
    float after=stroke(q.y-.104+.24*sq(q.x-.422),.00117,q.x,-.729+.986*h0,.75);
    c=mix(c,ice,arm*span);
    c=mix(c,rose,after*h1*(1.-rush));
    // The skyline is caught on the short star strokes before the English letters separate.
    float bloom=flint(q-vec2(-.301,-.095),vec2(.035,.055)*(1.+.66*grow));
    c=mix(c,milk,bloom*ss(10949.,10957.,f)*(1.-knock)*(.63+.37*burn));
    return c;
}
vec4 atName(vec2 v,int i){
    vec2 t=v/vec2(416.,384.)+.5;
    if(max(abs(t.x-.5),abs(t.y-.5))>.499)return vec4(.0);
    return textureLod(Names,(t+vec2(i%3,i/3))/vec2(3.,2.),clamp(log2(2700.*sz.x/W),0.,4.));
}
// The misregistered ink belongs to a stroke, not to a second copy of the title.
vec3 relay(vec3 c,vec2 st,vec2 pt,int i,float ink){
    if (i<3 || f<11067.7 || f>=11092.84) return c;
    float x=st.x;
    float rise=0.;
    float drift=0.;
    float count=0.;
    for(int j=0;j<9;j++){
        float hit=float[9](11068.,11072.,11076.,11079.,11082.,11085.,11088.,11090.,11091.)[j];
        float where=float[9](1172.,1154.,1113.,1047.,980.,904.,814.,742.,675.)[j];
        float dt=f-hit;
        float strong=ss(-.3,.04,dt)*ss(j<3?4.2:3.4,.03,dt);
        float centre=where-12.*max(0.,dt);
        float weight=(j<2?.44:1.)*ss(83.,11.,abs(x-centre));
        if(j<2)weight*=.84;
        float a=strong*weight;
        rise=max(rise,a);
        drift+=a*(j%2==0?1.:-.82);
        count+=a*(j<5?1.:-1.);
    }
    // Follow the crest of へ, then pick up the lower shoulders of 界 and the crossbar of 世.
    float pos=x-12.;
    float y=115.+(pos>1022.?.65:.88)*abs(pos-1022.)-.0012*sq(pos-1022.);
    if(i==4)y=140.+.0033*sq(x-838.);
    if(i==3)y=121.;
    float width=i==4?53.:41.;
    float lyric=ss(width,13.,abs(st.y-y));
    float power=lyric*rise;
    if(power>.002){
        vec2 off=vec2(-2.6*rise,5.8*drift);
        float copper=atName(pt-off,i).a;
        float green=atName(pt+off*.68,i).a;
        float foot=ss(124.,154.,st.y);
        c=mix(c,ice,power*green*(1.-ink)*.92);
        c=mix(c,mix(rose,ice,ss(-.52,.6,-count)),power*copper*(1.-ink)*.99);
        c=mix(c,mix(vec3(1.,.25,.37),ice,ss(.66,-.74,drift)),power*ink*(.64+.28*foot));
        c=mix(c,milk,ink*power*ss(5.,1.,abs(st.y-y+6.58*drift)));
    }
    if(i==3){
        float seat=ss(11089.6,11091.55,f)*ss(11092.78,11092.06,f);
        vec2 v=st-vec2(600.5,120.55);
        float wake=cut(v.y+.002*max(v.x,0.),1.64)*ss(-27.,.0,v.x)*ss(155.,37.,v.x);
        c=mix(c,ice,.91*wake*seat);
        c=mix(c,milk,flint(v,vec2(34.,32.))*seat);
    }
    return c;
}
vec3 name(vec3 c,vec2 p,float punch,float imprint){
    float lead=ss(11014.,11053.,f);
    float hush=ss(11056.,11075.,f);
    float rush=ss(11088.,11094.,f);
    float attack=ss(11092.,11103.,f);
    float push=.96+.046*lead+.041*hush+.027*rush;
    float pitch=.028*(1.-lead);
    vec2 st=rot(pitch)*p*vec2(852.,814.)/push+vec2(577.,150.);
    float reach=rung(11023.,2.196,12.);
    float warp=st.y-157.;
    float ruler=ss(11008.,11039.,f)*ss(11076.,11049.,f);
    float tip=ss(11013.,11035.,f);
    float underline=stroke(p.y+.032-.013*sq(p.x),.0013,p.x,-.746,.052+tip*.602);
    float tower=stroke(p.y-.138-.017*p.x,.0013,p.x,-.692,-.520+.893*tip);
    c=mix(c,ice,underline*ruler);
    c=mix(c,rose,tower*ruler);
    for(int i=0;i<6;i++){
        float center=float[6](112.,310.,439.,607.,829.,1032.)[i];
        float onset=float[6](11010.,11017.,11023.,11030.,11040.,11054.)[i];
        float e=ss(onset-.6,onset+(i==0?6.:5.23),f);
        if(e<.001)continue;
        vec2 pt=st-vec2(center,150.);
        float aspect=float[6](1.071,1.,1.,1.034,1.,1.055)[i];
        float sign0=i%2==0?1.:-1.;
        pt.y/=aspect;
        pt.y-=sign0*65.*sq(1.-e);
        pt.x+=(1.-e)*(.19*pt.y+sign0*22.);
        vec4 character=atName(pt,i);
        vec4 offset=atName(pt+vec2(3.,-2.6),i);
        float delay=character.g/max(.018,character.a)*7.96875;
        float antiphon=sign0*pt.y*.0022+pt.x*.0015;
        if(i==5)antiphon=.004*pt.x-.235;
        float cutline=ss(.003,.076,1.87*e-.565-antiphon-.18*delay);
        float sharp=ss(.011,.176,e)*cutline;
        c=mix(c,night,sharp*offset.a*.83);
        c=enamelled(c,character,sharp,0.);
        float track=.5+st.x/1170.+pt.y*.0006;
        float whitehot=ss(.232,.016,abs(track-.39-.107*reach));
        c=mix(c,mix(white,ice,.62),sharp*character.a*whitehot*.421);
        c=relay(c,st,pt,i,character.a);
    }
    float x=ss(11051.,11063.,f);
    float flame=flint(p-vec2(.028,-.036),vec2(.021,.033)*(1.+2.*imprint));
    c=mix(c,milk,flame*ss(11032.,11038.,f));
    return c;
}
vec3 transfer(vec3 c,vec2 p){
    // Back-lit paper reaches the foreground through the lower bowl of the j.
    // It is turned a second time by the descending uprights of the Japanese title.
    float e=ss(10964.,10990.,f);
    float cutback=ss(11009.,11032.,f);
    float top=ss(10982.,11016.,f);
    float n=rung(11013.8,2.195,15.);
    float q=p.x-.162*p.y;
    float lift=ss(10962.,11002.,f);
    float ridge=.232*sq(q+.38-.54*top)+.117*top;
    float dist=abs(p.y+.052-.136*q+.032*ridge);
    float roll=dist+.199*q*q+.212*q+.134*ridge;
    float d=roll+.226-.958*e;
    float closing=.346+1.274*cutback+.027*n-1.334-.517*q-.156*p.y+.08*ridge;
    float edge=max(d,closing);
    float area=ss(.003,-.002,edge);
    float light=lum(c);
    float l=ss(.21,.51,light);
    vec3 value=mix(milk,indigo,ss(.16,.84,light));
    vec3 rev=mix(mix(milk,ice,.46*ss(.112,.37,light)),lapis,ss(.278,.54,light));
    vec3 color=mix(value,rev,ss(.18,.281,abs(p.y)));
    color=mix(color,vec3(.059,.292,.83),ss(.782,.917,light)*.47);
    c=mix(c,color,area);
    c=mix(c,rose,cut(edge-.011,.0024));
    c=mix(c,ice,cut(edge+.006,.0018));
    return c;
}
void main(){
    vec2 p=(uv-.5)*sz;
    float imprint=struckAt(10953.,8.)+struckAt(11023.,8.)+struckAt(11059.,12.)+struckAt(11093.,7.);
    float fast=ss(10937.,10987.,f)+ss(11012.,11094.,f);
    float exitScale=.033*ss(11082.,11094.,f)+.55*sq(max(.0,(f-11092.5)/6.5));
    float s=1.+exitScale;
    vec2 view=(p-vec2(.025,-.038))/s+vec2(.025,-.038);
    vec3 c=world(p,fast,exitScale,imprint);
    if(f<11024.)c=letterpress(c,view,imprint,fast);
    if(f>11008.)c=name(c,view,fast,imprint);
    c=transfer(c,p);
    if(f<10947.5){
        vec4 b=textureLod(View,uv,0.);
        c=mix(c,b.rgb,b.a);
    }
    pixel=vec4(paper(c),1.);
}
