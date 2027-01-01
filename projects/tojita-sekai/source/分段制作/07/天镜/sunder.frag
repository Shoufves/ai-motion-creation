if(mode==240.||mode==241.){
    float v0=max(0.,v);
    float dist=u-metres;
    if(beat<98.||abs(dist)>2230.||seed>9300.&&f<9296.)discard;
    float progress=(u-19610.)*.00073;
    float fold=abs(fract(2.76*v0+.00052*u+.31*sin(progress*3.7))-.5)*2.;
    vec2 page=tile(vec2(.49*v0+.27*sin(progress*3.2+ix),.38*progress+.34*v0));
    vec3 under=texture(etch,page).rgb;
    vec3 top=texture(silk,tile(vec2(progress*.57-.11*v0,.15+.78*v0))).rgb;
    float crest=sin(progress*11.93+.7*v0)*.04+pat*.055+.128*under.g;
    float loose=smoothstep(1180.,2210.,abs(dist));
    float head=1.-smoothstep(-72.,203.,u-lead+196.*v0);
    float glint=1.-smoothstep(-194.,347.,dist);
    if(v+crest>.98-loose*1.18)discard;
    float wave=.38+.36*fold+.24*under.r;
    vec3 blueback=mix(indigo,blue,wave);
    vec3 paper=mix(milk,top,.37+.55*smoothstep(.27,.81,v0));
    float opening=smoothstep(.06,.73,glint+.29*fold+.17*head);
    float strike=(ix<1.||ix==3.||ix==5.)?opening:1.-opening;
    c=mix(mix(blueback,under,.17+.42*v0),paper,strike);
    c*=1.-.24*fold;
    c=mix(c,milk,rim(fold-.96,.022)*.42+.12*lines(78.*v0+.48*fold,.105));
    c=mix(c,dye.y<0.?cherry:jade,rim(v-.062,.004));
    if(mode==241.){
        if(v<-.012-.008*pat)discard;
        c=mix(dye.y<0.?cherry:jade,milk,smoothstep(-.012,-.006,v));
    }
    c+=.33*vec3(.42,.87,1.)*exp(-.005*abs(u-lead))*exp(-v0*4.);
}else if(mode==242.||mode==243.||mode==245.){
    bool fast=mode==245.;
    float gate=fast?(seed<114.?.82:.94):1.91;
    if(abs(age)>gate||f>=9338.)discard;
    float k=.5+.5*u;
    vec2 q=tile(vec2(k*.89+.04*sin(seed*3.)+.37*v,.039+.52*v+.213*(ix-1.)));
    vec3 plate=texture(silk,q).rgb;
    vec3 vein=texture(etch,q.yx).rgb;
    float chip=.037*pat+.086*vein.r;
    float edge=abs(u)+.08*plate.r;
    if(edge>.99||v+chip>.91-.38*u*u-.97*smoothstep(.48*gate,gate,abs(age)))discard;
    float fold=abs(fract(v*2.86+.78*u+.286*sin(7.*u+seed))-.5)*2.;
    float fall=smoothstep(-.29,.18,age+u*.081);
    vec3 ink=ix==3.?cherry:ix==2.?jade:ix==4.?indigo:ix==0.?milk:blue;
    vec3 base=ix==0.||ix==2.?indigo:milk;
    float raised=step(.49,fold);
    vec3 e=mix(ink,plate,(.46+.34*raised)*smoothstep(.11,.84,v));
    e*=.83+.17*fold;
    float lines0=lines(v*54.+6.7*fold+u*17.,.156);
    c=mix(e,base,smoothstep(.2,.91,fold)*.27*raised);
    c=mix(c,base,.33*lines0+.77*rim(v-.051,.007));
    c=mix(c,plate,smoothstep(.14,.69,chip*1.6+.5*v));
    c=mix(c,milk,rim(fold-.974,.026)*.47);
    if(mode==243.)c=mix(dye.y<0.?cherry:jade,milk,rim(v+.017,.007));
    if(fast){
        c=mix(c,mix(ink,plate,.21+fold*.42),.35);
        c=mix(c,base,rim(fold-.91,.051)*.57);
    }
}else if(mode==246.){
    if(beat<111.2||beat>115.6||abs(age)>1.86)discard;
    vec2 q=vec2(.19+.63*u,.06+.89*v);
    vec3 bl=texture(flower,q).rgb;
    vec3 et=texture(etch,q).rgb;
    float edge=abs(u-.5)*1.74;
    float cut=1.-smoothstep(.72,.98,edge);
    if(cut<.02)discard;
    vec3 base=mix(indigo,blue,.42+.44*et.g);
    vec3 ink0=mix(base,bl,.28+.63*smoothstep(.17,.82,bl.r));
    ink0=mix(ink0,milk,.34*smoothstep(.55,.94,bl.g));
    c=mix(ink0,bl,.38+.34*cut);
    c=mix(c,seed<2.?jade:cherry,.54*rim(v-.05,.012));
    c=mix(c,milk,.28*rim(edge-.84,.02));
}else if(mode==244.){
    if(beat<108.3||beat>116.91)discard;
    vec2 q=vec2(.5+.484*seed*u,.5-.49*v);
    vec3 blossom=texture(flower,tile(q)).rgb;
    vec3 skin=texture(silk,tile(q)).rgb;
    vec3 vein=texture(etch,tile(q)).rgb;
    float crease=abs(sin((u*.85+.13*v+.046*sin(v*3.36-2.81*u))*12.9));
    float d=length(vec2(u,v));
    if(d+.111*pat>1.43-.92*(1.-smoothstep(108.3,110.7,beat)))discard;
    c=mix(indigo,blue,vein.r*.53+.12*crease);
    c=mix(c,skin,.22*smoothstep(.21,.93,d));
    c=mix(c,blossom,smoothstep(.01,.27,blossom.r)*box(q));
    c=mix(c,milk,.31*smoothstep(.28,.78,blossom.r));
    c*=.82+.18*crease;
    c=mix(c,milk,.42*rim(crease-.081,.026));
    c=mix(c,seed<0.?jade:cherry,rim(u,.004)*(1.-.9*smoothstep(113.25,113.89,beat)*(1.-smoothstep(114.94,115.3,beat))));
}
