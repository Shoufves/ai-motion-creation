const vec2 pupil=vec2(787.,425.);
const vec3 cyan=vec3(.4,.938,.912),rose=vec3(1.,.32,.488),lapis=vec3(.044,.165,.55);
float sat(float x){return clamp(x,0.,1.);}
float edge(float x,float w){return 1.-smoothstep(w,w+max(fwidth(x),.74),abs(x));}
float sm(float a,float b,float x){return smoothstep(a,b,x);}
float ease(float a,float b){return 1.-pow(1.-sat((f-a)/(b-a)),3.);}
vec3 gazetype(vec3 c,vec2 p){
    if(f<9759.){
        float ap[4]=float[4](9688.,9694.,9712.,9738.);
        float xpos[4]=float[4](177.,266.,436.,615.);
        float sz[4]=float[4](100.,80.,253.,96.);
        for(int j=0;j<4;j++){
            float t=f-ap[j],w=sz[j];
            vec2 anchor=vec2(xpos[j],528.+(j==2?-53.:14.));
            float d=(p.x-anchor.x)/w;
            float overlap=sm(.0,1.,t*.45-d*.45+.15)*(1.-S(9752.+float(j),9759.));
            float b=letter(p,7+j,anchor,w,0.);
            c=mix(c,mix(paper,cyan,.4*(1.-sm(.1,3.,t))),overlap*b);
        }
    }else{
        float ap[3]=float[3](9759.,9777.,9798.);
        float ypos[3]=float[3](332.,526.,696.);
        float sz[3]=float[3](209.,208.,94.);
        for(int j=0;j<3;j++){
            float t=f-ap[j],w=sz[j];
            vec2 anchor=vec2(1522.,ypos[j]);
            float d=(p.y-anchor.y)/w;
            float overlap=sm(.0,1.,t*.42-d*.58+.13)*(1.-S(9824.,9829.));
            float b=letter(p,11+j,anchor,w,0.);
            c=mix(c,mix(ink,lapis,.46*(1.-sm(.1,3.,t))),overlap*b);
        }
    }
    return c;
}
vec3 counter(vec3 c,vec2 px){
    float e=S(9679.,9689.);
    vec2 r=px-vec2(1032.,441.);
    float l=length(r);
    float a=atan(r.y,r.x);
    float line=abs(l-8.-27.*(1.-e)*sin(a+.5)-780.*(1.-e));
    c=mix(c,mix(paper,cyan,.25),edge(line,.78+1.1*e)*sm(-.06,.68,cos(a-1.5))*(1.-S(9689.,9692.)));
    return c;
}
const vec3 ultramarine0=vec3(.038,.132,.461),az0=vec3(.016,.25,.822),milk0=vec3(.966,.985,1.);
vec2 eyecenter(){return vec2(1032.,441.);}
vec2 portraitST(vec2 p){
    bool macro=f>=9759.;
    return turn(macro?.029:-.047)*(p-eyecenter())/(macro?7.67:1.526)+pupil;
}
vec2 mirrorX(vec2 p){return vec2(abs(mod(p.x,2.)-1.),p.y);}
float arcTime(){return f-9688.;}
vec3 depthcity(vec2 p){
    float t=arcTime();
    vec2 a=(p-vec2(720.,540.))/1080.;
    float v=.59*ease(9688.,9727.)+.44*S(9717.,9759.)+.43*ease(9759.,9781.)+.38*S(9778.,9815.);
    vec2 q=turn(.42-.59*v)*(a+vec2(-.1,.12));
    vec2 high=.49+.48*tanh((q+vec2(.03-.004*t,.32-.49*v))*vec2(1.06,1.67));
    vec3 flame=texture(tide,high).rgb;
    vec3 c=mix(ultramarine0,flame,.72);
    float vault=a.y-.28*a.x+.28*a.x*a.x+.32-.23*v;
    vec2 cityST=vec2(.53+.46*a.x-.013*t,.40-vault*.55);
    vec3 place=texture(city,mirrorX(cityST)).rgb;
    c=mix(c,mix(ink,cyan,place.r),sm(.17,.2,-vault+.11*place.r));
    // Shadow side of an arc: the upper silhouettes come from a different distance.
    for(int i=0;i<3;i++){
        float k=float(i);
        vec2 b=turn(.21+.19*k-.24*v)*(a+vec2(.11*k,.0));
        float bend=b.y+.38*b.x*b.x+.13*v;
        vec2 st=vec2(.76+b.x*(.39-.05*k)-(.026+.012*k)*t-.4*k,
           i==0 ? (.54+bend-.32*v) : (i==1?(.58-.15*v-1.18*bend):.32+.96*bend-.34*v));
        st.x+=.21*sin(.082*t+2.*k);
        vec4 layer=i==0?sampleCut(spires,mirrorX(st)):(i==1?sampleCut(billow,mirrorX(st)):sampleCut(lattice,mirrorX(st)));
        if(i==2)layer*=sm(.256,.277,st.y);
        vec3 image=layer.rgb/max(layer.a,.01);
        if(i==0)image=mix(ink,mix(az0,paper,.37),image.r);
        if(i==2)image=mix(ink*.50,cyan*.63,image.g);
        c=mix(c,image,.84*layer.a);
    }
    vec2 cap=turn(-.48+.41*v)*a;
    // Fast vertical buttresses drift past behind the profile. Each is crossed once.
    for(int i=0;i<6;i++){
        float j=float(i);
        float crossing=9691.+j*16.+(i==1?-2.:0.);
        float w=(f-crossing)*(.129-.013*sin(j*2.24));
        if(abs(w)>2.)continue;
        vec2 panel=turn(.51*sin(.77*j)-.12)*cap;
        float x=panel.x-w-.28*panel.y*panel.y;
        vec2 st=vec2(.51+panel.y*.24+j*.74,.265+(x+.10)*.77);
        vec4 building=sampleCut(lattice,mirrorX(st));
        float border=sm(-.12,-.10,x)*(1.-sm(.39,.92,x));
        vec3 tint=mix(mix(ultramarine0,az0,.52),paper,building.r);
        if(mod(j,2.)<1.)tint=mix(ink,az0,.26*building.g);
        c=mix(c,tint,border*building.a);
        c+=cyan*.59*edge((x+.093)*1080.,2.1);
        if(x<-.10&&x>-.24)c=mix(ink,az0,.24+.27*place.g);
    }
    vec2 a0=(p-vec2(419.,506.))/vec2(463.,341.);
    float calm=1.-sm(.43,1.32,length(a0));
    c=mix(c,ink*.73+c*vec3(.12,.14,.19),.36+.62*calm);
    return c;
}
vec3 irisprint(vec3 pigment,vec2 z){
    vec2 d=z-pupil;
    d.x-=.346*d.y;
    float radial=length(d*vec2(1.,.51));
    float iris=(1.-sm(14.8,16.6,radial))*sm(-23.,-20.,z.y-pupil.y+.426*(z.x-pupil.x));
    if(iris<.0001)return pigment;
    float t=arcTime();
    float nearView=step(9759.,f);
    float l=S(9807.,9829.);
    float surge=.5*ease(9759.,9777.)+.64*S(9773.,9799.);
    vec2 lake=turn(.012*t+.45*surge+.28*l)*(d+vec2(6.-.072*t+3.8*sin(.082*t),3.4-3.1*surge-4.*sin(.125*t)))*vec2(.014,.008);
    lake/=1.+.17*sin(.134*t)+.44*l;
    vec3 echo=texture(city,lake+.5).rgb;
    vec3 skyLight=texture(cloud,.45+lake+vec2(.133*sin(t*.08),.05)).rgb;
    float rr=length(lake)+.013*(echo.g-.5);
    vec3 field=mix(mix(ink,az0,.84),echo,.78);
    field=mix(field,mix(ink,skyLight,.36),1.-sm(.114,.138,rr));
    field+=.48*cyan*edge((rr-.132)*217.,.82)*sm(-.09,.13,lake.x-.64*lake.y);
    vec2 st=vec2(.51+.018*d.x-.10*t,.22+.022*d.y-.21*sin(.246*t));
    vec4 rib=sampleCut(spires,mirrorX(st));
    field=mix(field,mix(ink,paper,rib.g),.62*rib.a);
    float ray=d.y+.43*d.x+32.-73.*ease(9758.,9779.)+62.*S(9793.,9819.);
    field+=vec3(.91,.99,1.)*(.56*exp(-abs(ray)*.52)+.27*exp(-abs(ray-3.)*1.3));
    field+=vec3(.81,1.,1.)*soft(d-vec2(-3.6+.4*l,-11.),vec2(1.76,3.));
    field+=vec3(.15,.36,.37)*soft(d-vec2(.0,20.),vec2(10.,4.5));
    return mix(pigment,field,iris*(.64+.18*nearView));
}
// Cast and reflected light only. All foreground edges use one frozen screen-to-art transform.
vec3 illumination(vec3 paint,vec2 p,vec2 z,float closeup){
    float t=arcTime();
    float rake=(p.x-.38*p.y+2125.*ease(9687.,9701.)-2402.);
    float dark=mix(sm(-70.,75.,rake),1.,S(9702.,9713.));
    vec3 lit=paint*vec3(.99,1.006,1.059);
    vec3 c=mix(ink*.72+lit*vec3(.18,.22,.53),lit,dark);
    c+=vec3(.49,.65,.78)*exp(-abs(rake)*.018)*(1.-S(9702.,9713.));
    float facet=sm(.23,.6,(paint.r+paint.g)*.55);
    for(int i=0;i<8;i++){
        float j=float(i);
        float impact=9704.+j*17.58+(i==1?2.:0.);
        float d=(f-impact);
        if(abs(d)>16.)continue;
        float speed=(i==0||i==4||i==5?.143:.192);
        vec2 axis=turn(.29+.42*sin(2.73*j)+.11*closeup)*((p-vec2(934.,510.))/1080.);
        if(i==2||i==6)axis=vec2(-axis.y,axis.x);
        float slope=axis.x-d*speed+.37*axis.y*axis.y;
        float size=i==5?.48:.32+.14*sin(j*1.84);
        vec2 u=vec2(.38+.36*axis.y+.083*j,.277+(slope+size)*.51);
        vec4 arch=sampleCut(lattice,mirrorX(u));
        float wide=sm(-.06,.038,slope+size)*(1.-sm(.11,.24,slope-size));
        float slot=sm(-.082,.011,slope+size)*(1.-sm(-.013,.067,slope+size-.147));
        float mark=sm(-.008,.021,slope+size-.176)*(1.-sm(-.001,.012,slope+size-.195));
        float shade=wide*(.46+.35*arch.a+.22*slot+.19*mark);
        c*=1.-shade*mix(vec3(.50,.38,.086),vec3(.67,.46,.146),closeup);
        c+=facet*vec3(.27,.24,.18)*exp(-abs(slope+size+.036)*33.);
        c+=vec3(.065,.12,.138)*exp(-abs(slope-size+.081)*73.);
    }
    if(closeup>0.){
        vec2 k=(p-vec2(808.,620.))/1080.;
        float theta=.49*S(9774.,9817.);
        float beam=k.y-.39*k.x+.22*k.x*k.x-.1-.51*sin(.22*t+.37);
        vec3 speck=texture(tide,vec2(.49+.44*sin(.089*t)+.18*k.x,abs(beam))).rgb;
        float stripe=1.-sm(.01,.26,abs(beam-.13*speck.g));
        c=mix(c,mix(lapis,paper,.48+.45*speck.g),.20*stripe*facet);
        float hatch=sin(.72*(z.x+z.y))*sin(.72*(z.x-z.y));
        c=mix(c,ink,.15*sm(.40,.85,hatch)*sm(61.,162.,length(z-pupil)));
        c=mix(c,mix(lapis,milk0,sm(.14,.89,c.r)),.18);
        c=mix(c,milk0,.47*soft((p-vec2(1519.,533.)),vec2(214.,619.)));
    }
    return irisprint(c,z);
}
vec3 nearflight(vec3 c,vec2 p){
    float marks[8]=float[8](9696.,9715.,9725.,9743.,9768.,9786.,9804.,9817.);
    float angles[8]=float[8](-.32,.72,-.93,.38,1.09,-.42,.2,.9);
    for(int i=0;i<8;i++){
        float j=float(i);
        float tick=f-marks[i];
        if(abs(tick)>8.) continue;
        float side=i==4||i==6?-1.:(i%2==0?1.:-1.);
        float z=1.-.036*tick;
        vec2 a=turn(angles[i])*(p-vec2(986.,517.))/1080.;
        float along=a.x*z+tick*.293;
        float gap=side*a.y*z-.57+.26*a.x*a.x+.15*sin(2.3*j);
        float lip=gap-.42*along*along-.23*along;
        vec2 local=vec2(.47+.23*along,.269+.865*lip);
        if(lip<-.15||lip>.86||abs(along)>2.)continue;
        vec4 relief=sampleCut(lattice,local);
        float weight=sm(-.125,-.104,lip)*(1.-sm(.44,.83,lip));
        vec3 coat=mix(ink,lapis,.31*relief.r);
        if(i==2||i==5||i==7)coat=mix(milk0,cyan,.79-.52*relief.r);
        if(lip<0.){relief.a=1.;coat*=.88;}
        if(lip<-.08)coat=mix(coat,i%2==0?rose:cyan,edge((lip+.09)*1080.,2.));
        c=mix(c,coat,relief.a*weight);
    }
    return c;
}
vec3 reflection(vec2 p){
    float t=arcTime();
    float detail=step(9759.,f);
    vec2 z=portraitST(p);
    vec4 raw=sampleCut(profile,z/art);
    if(opts==17)return raw.rgb*raw.w;
    vec3 c=depthcity(p);
    vec3 paint=clamp((raw.rgb-(1.-raw.a)*vec3(.024,.066,.23))/max(.19,raw.a),0.,1.);
    vec3 pigment=illumination(paint,p,z,detail);
    c=mix(c,pigment,raw.a);
    c=nearflight(c,p);
    if(f<9759.){
        vec2 point=arc(vec2(743.,652.),vec2(560.,729.),vec2(142.,861.),vec2(-122.,484.),ease(9688.,9741.));
        vec2 pet=turn(1.035-.084*t)*(p-point)/vec2(147.,83.+43.*sin(t*.134));
        pet.y+=.39*pet.x*pet.x;
        c=put(c,sampleCut(petal,pet+.5));
        c=counter(c,p);
        c=mix(c,ink,.52*(1.-sm(.43,1.,length((p-vec2(410.,510.))/vec2(390.,293.)))));
    }else{
        c=mix(c,milk0,.86*soft(p-vec2(1522.,523.),vec2(244.,435.)));
    }
    return gazetype(c,p);
}
