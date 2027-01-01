uniform sampler2D Gem,Pendulum,Underside,Choir,Corona,Flame,Hollows;
uniform vec4 rest;
uniform vec3 sweep;
float imprint(float x,float w){return ss(w+.002,w-.001,abs(x));}
vec3 worldAt(vec2 p){
    vec2 s=p-vec2(.023,-.054);
    vec3 b=texture(Gem,ping(.5+p/sz)).rgb;
    vec3 v=texture(Nebula,ping(.442+p*vec2(.521,.741))).rgb;
    return mix(b,v,ss(.321,.502,length(s)));
}
vec3 negative(vec2 p,vec3 c){
    vec3 n=texture(Nebula,ping(.48+p*vec2(.428,.699))).rgb;
    vec3 a=texture(Stratum,ping(vec2(.48,.48)+rot(.277)*p*vec2(.46,.63))).rgb;
    float j=lum(n),k=lum(a);
    vec3 dusk=n*vec3(.77,.966,1.31)+.42*night;
    float d=p.y+.491*p.x-.16*p.x*p.x-.28-.069*(k-.5);
    vec3 land=billow(p,p*vec2(122.,118.),k);
    vec3 sky=mix(dusk,land,ss(-.018,.01,d));
    float e=ss(-.008,.003,p.y-.68*p.x-.12+.11*k);
    float r=ss(10806.,10831.,f)*ss(10884.,10853.,f);
    float b=ss(10866.,10886.,f)*ss(10922.,10906.,f);
    sky=mix(sky,mix(china,ice,.73*k),ss(1.,.8,j)*e*.96*r);
    sky=mix(sky,mix(lapis,mix(china,rose,.67*a.g),e),b*ss(.206,.72,k)*.82);
    sky+=vec3(.92,.56,.44)*exp(-128.*abs(d+.003));
    vec2 level=rot(-.26+.31*sweep.x)*p;
    vec4 carved=plate(Underside,vec2(.66-.482*level.x,.16+level.y+.065*sweep.x));
    vec3 col=palette(lum(carved.rgb),night,lapis,ice,china);
    sky=over(sky,vec4(mix(carved.rgb,col*carved.a,.62),carved.a));
    vec2 grove=rot(-.61)*p+vec2(.21,.151-.21*sweep.y);
    vec4 leaf=plate(Flame,vec2(.72,.41)+grove*vec2(.53,.83));
    sky=over(sky,vec4(mix(leaf.rgb,jade*leaf.a,.27),leaf.a)*ss(10838.,10868.,f));
    return mix(c,sky,ss(10794.,10809.,f));
}
float sung(float t,float accent,float lng){
    float u=(t-accent)/lng;
    return ss(-.02,.07,u)*ss(1.,.076,u);
}
float reveals=0.;
vec3 resonate(vec3 base,vec2 p){
    float m=rest.z, tilt=rest.w;
    float yaw1=sweep.x, gape=1.+sweep.y;
    vec2 pend=rot(-tilt)*(p-rest.xy);
    float period=f-10794.;
    float ring1=sung(f,10812.,26.)+sung(f,10847.,20.)+sung(f,10882.,20.)+sung(f,10917.,20.);
    vec2 q=pend/m;
    q/=1.+.088*yaw1*q.x+.098*sweep.y*q.y;
    vec2 x=q;
    x.y/=(1.+sweep.y*ss(-.29,-.055,q.y));
    x.x-=.022*ss(-.066,-.81,x.y);
    float r=.54-.235*ss(-.045,-.51,x.y);
    float longitude=clamp(x.x/r,-1.,1.);
    float skin=sqrt(max(0.,1.-sq(longitude)));
    float delta=x.y+.102*sqrt(max(.0,1.-sq(x.x/.539)));
    float roll=yaw1*.58*r*skin*ss(-.013,-.142,delta);
    vec2 uv1=vec2(.486+x.x/1.77778+roll*.5625,.869+x.y);
    vec4 art=plate(Pendulum,uv1);
    float ellipse=length(x/vec2(.531,.1002));
    float hole=ss(.981,.938,ellipse);
    vec2 farp=vec2(.514,.529)+q*vec2(.533,1.32);
    vec3 inside=texture(Nebula,ping(farp)).rgb;
    float flash=ss(.0,.023,1.-ellipse)*exp(-7.1*abs(ellipse-.913));
    vec3 blueink=mix(vec3(.015,.037,.212),inside*vec3(.63,.82,1.46),.718);
    blueink+=vec3(.024,.278,.47)*flash*(.52+.25*ring1);
    float sweepLight=ss(.176,.013,abs(x.x-.325*x.y-.23+1.73*yaw1));
    vec3 glaze=mix(art.rgb,art.a*lineprint(art.rgb,.91),.252*ss(.16,.315,abs(longitude)));
    glaze+=vec3(.294,.106,.072)*art.a*ring1*ss(.213,.036,abs(delta+.029));
    glaze+=art.a*sweepLight*ss(-.036,-.103,delta)*vec3(.122,.187,.22);
    if(f>10880.){
        vec4 lit=plate(Hollows,uv1);
        float order=lit.g*20.;
        float onset=10882.36+2.1951*order;
        float phase=f-onset;
        float insideBay=ss(-.85,.81,phase-2.61*(1.-lit.b));
        float gold=.64+.36*ss(.03,.93,lit.b);
        float fire=ss(-1.,1.13,phase)*ss(7.,1.,phase);
        float amp=mix(.63,.98,fire);
        float faceOn=ss(10917.,10929.,f);
        float ninth=ss(15.36,15.96,order);
        float hold=1.-.54*faceOn*(1.-ninth);
        vec3 ink=mix(ice,mix(china,vec3(1.,.806,.69),.5),gold*gold);
        vec3 ceramic=mix(ink,vec3(1.,.639,.451),.44*ss(.07,.037,abs(uv1.y-.708)));
        float inside=lit.r*insideBay*ss(.49,.278,lum(art.rgb));
        float arc=length((uv1-vec2(.481,.7107))*sz);
        float trace=10917.69+4.38*clamp((.214-arc)/.214,0.,1.);
        float seal=ss(-.83,.47,f-trace)*ss(6.,1.,f-trace);
        vec3 typ=mix(art.rgb,lineprint(art.rgb,.16),.84);
        glaze=mix(glaze,typ,ss(10881.,10921.,f)*ss(.523,.692,uv1.y)*.44);
        glaze=mix(glaze,ceramic,inside*amp*hold);
        glaze=mix(glaze,mix(vec3(.076,.146,.57),white,lit.b),inside*ninth*faceOn*ss(10923.,10931.,f));
        glaze+=lit.a*insideBay*fire*art.a*vec3(.12,.331,.316);
        glaze+=vec3(.22,.418,.502)*seal*(1.-ninth)*art.a*ss(.243,.1,arc);
        float target=sung(f,10926.4,10.)+.68*sung(f,10930.8,6.);
        glaze+=vec3(.65,.522,.374)*exp(-66.*abs(arc-.022))*target;
    }
    vec3 c=over(base,vec4(glaze,art.a));
    vec2 clapper=vec2(.018,.016)+vec2(.316*sin(sweep.z),.281*(cos(sweep.z)-1.));
    vec2 a=pend-m*clapper;
    vec2 h=rot(-.739*tilt)*a;
    vec2 gem=vec2(.023,-.054)+h/(m*.165);
    vec3 face=texture(Gem,ping(.5+gem/sz)).rgb;
    float inner=length(gem-vec2(.023,-.054));
    float cord=imprint(a.x+.86*sweep.z*a.y,.0044*m)*ss(.0,-.023,a.y);
    blueink=mix(blueink,mix(ice,china,ss(-.126,.031,q.y)),cord);
    face=mix(face,blueink,ss(.371,.486,inner)*ss(10795.,10798.,f));
    vec3 cup=mix(blueink,face,ss(.423,.327,inner));
    cup=mix(face,cup,ss(10795.,10801.,f));
    c=mix(c,cup,hole);
    float flare=ss(.023,.003,abs(ellipse-1.))*ss(0.,-.091,x.y);
    c+=vec3(.328,.862,.984)*flare*sweepLight*(.36+ring1);
    if(f<10799.){
        // Hand the actual moving planet over to the lip, not a second painted moon.
        vec2 sampled=.5+gem/sz;
        float aperture=ss(1.079,.987,ellipse);
        c=mix(c,face,aperture*(1.-ss(10795.,10799.,f)));
    }
    if(f>10928.){
        // Two receding archivolts are cut around the actual centre window in Angelus.
        vec2 w=(uv1-vec2(.481,.7107))*sz;
        float az=atan(w.y,w.x);
        float radius=.02015;
        float arc=length(vec2(w.x,min(0.,w.y)))-radius;
        arc=max(arc,w.y-.0327);
        float side=ss(10928.,10935.,f);
        float edge=ss(10934.,10940.,f);
        float u=arc/.0071;
        float carving=ss(-.003,-.0006,arc)*ss(.043,.005,arc);
        float shade=ss(.12,.18,u)*ss(.93,.82,u);
        float seam=ss(.072,.012,abs(fract(11.1*az)-.5))*ss(.001,.0,w.y);
        vec3 blueprint=mix(china,vec3(.095,.41,.75),shade);
        blueprint=mix(blueprint,mix(ice,china,.52),shade*ss(.37,.487,u));
        blueprint=mix(blueprint,lapis,shade*seam);
        blueprint=mix(blueprint,rose,ss(.033,.009,abs(u-.091)));
        blueprint=mix(blueprint,lapis,ss(.024,.004,abs(u-.80)));
        c=mix(c,mix(lineprint(c,.61),blueprint,ss(.94,.83,u)),edge*carving);
        reveals=side*ss(.00017,-.00017,arc);
    }
    return c;
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec2 q=rot(.24*rest.w+.52*sweep.x)*p;
    vec3 c=negative(q,worldAt(p));
    c=resonate(c,p);
    pixel=vec4(paper(c),1.-reveals);
}
