if(mode>=201.&&mode<=203.){
    float length0=62.+92.*smoothstep(66.,67.6,beat)+64.*smoothstep(68.,78.,beat)-111.*smoothstep(94.,96.3,beat);
    float t=(lead-u)/length0;
    if(t<.0||t>.999||beat<66.13)discard;
    vec3 gl=texture(etch,vec2(.45*t+.22,v*.42+.5)).rgb;
    float cut=abs(v)+.079*gl.r+.053*sin(35.*t+gl.g);
    if(cut>.982-.21*t*t)discard;
    float edge=abs(v)+.22*t*t;
    c=mix(milk,mode==201.?cherry:jade,smoothstep(.32,.56,edge));
    c=mix(c,blue,.52*lines(edge*8.+.32*t+.31*gl.g,.12)*smoothstep(.23,.88,edge));
    c=mix(c,indigo,smoothstep(.76,.9,edge));
    c=mix(c,milk,rim(v+.68,.036));
    c+=vec3(.11,.53,.82)*exp(-t*4.);
    if(mode==203.)c=mix(milk,jade,cut*.33);
}else if(mode>=211.&&mode<=213.){
    float t=seed-beat;
    float range=mode==212.?1.48:3.16;
    if(abs(t)>range||beat<66.01)discard;
    vec2 r=tile(vec2(.11+u*.94+.21*sin(seed*1.694),.42*v+.5+.06*sin(u*5.2)));
    vec3 print=texture(silk,r).rgb;
    vec3 twilight=texture(etch,.02+.96*r).rgb;
    vec3 white=texture(feather,r).rgb;
    float edge=sin(u*3.14159);
    float age=smoothstep(.34*range,range,abs(t));
    float curl=v+.039*(pat-.5);
    float stripe=lines(v*48.+.21*pat+12.*sin(3.*u+seed),.159);
    float hatch=inkdots(vec2(224.*u,94.*v),.27-.15*white.g);
    float d=abs(curl+.19*sin(4.35*u+seed));
    if(mode==212.){
        if((1.-white.r)*edge<.083+.75*age+.56*d*d)discard;
        bool rev=ix<.5||ix==2.;
        c=mix(rev?blue:milk,rev?twilight:white,.17+.21*white.r);
        c=mix(c,ix==2.?jade:indigo,stripe*.23*smoothstep(.58,.83,white.g));
    }else{
        if(d>(.16+.73*edge)*(1.-age)-.18*twilight.g||edge<.072+.26*age)discard;
        float strand=sin(seed*3.)*.19;
        float spine=abs(curl-strand);
        vec3 p=ix==0.?milk:ix==1.?blue:ix==2.?jade:ix==3.?cherry:indigo;
        vec3 ink0=ix==0.||ix==2.?indigo:milk;
        float bright=smoothstep(.16,.54,spine);
        c=mix(p,print,.16+bright*.83);
        if(seed>76.&&seed<82.)c=mix(ink0,p,smoothstep(.19,.35,print.r));
        c=mix(c,ink0,stripe*.21+hatch*.19);
        c=mix(c,ink0,rim(spine-.081,.014));
        c=mix(c,ix==3.?jade:cherry,rim(spine-.102,.007));
        if(mode==213.)c=ix==1.?jade:ink0;
    }
}else if(mode==214.||mode==215.){
    float s=sin(u*3.14159265);
    if(abs(v)>.91*s||u<.013||u>.984||beat<66.||abs(seed-beat)>12.)discard;
    vec2 r=vec2(u,v*.5+.5);
    vec3 print=texture(silk,r).rgb;
    vec3 cloud=texture(etch,r).rgb;
    float hatch=lines(47.*v+cos(u*16.),.084);
    float curl=abs(v)+.027*pat;
    vec3 reverse=ix==0.||ix==2.?indigo:milk;
    c=mix(ink(ix),print,.065+.69*smoothstep(.15,.73,curl));
    c=mix(c,reverse,.31*hatch+.81*rim(curl-.064,.012));
    c=mix(c,ix==3.?jade:cherry,rim(curl-.089,.01));
    if(mode==215.)c=mix(milk,jade,.4*cloud.g);
}else if(mode==217.||mode==218.){
    float delta=u-metres;
    float pressure=u-lead;
    if(beat<86.||abs(delta)>1870.)discard;
    vec2 plane=tile(vec2(.00071*u+.19*v,.86*v));
    vec3 page=texture(silk,plane).rgb;
    vec3 leaf=texture(etch,plane).rgb;
    float r=v+.067*leaf.g+.036*pat;
    float brittle=.51+.29*leaf.r+.1*sin(.013*u);
    if(r>brittle-.95*smoothstep(960.,1850.,abs(delta))||u<16134.+876.*v||u>21430.-1372.*pow(v,.63)-178.*sin(9.*v))discard;
    float delayed=1.-smoothstep(-230.,77.,pressure);
    float fire=exp(-abs(pressure)*.0072);
    float ridged=lines(102.*v+.14*pat+sin(.025*u)*.6,.19);
    float burn=.094+.038*sin(.011*u);
    vec3 pale=mix(milk,page,.36+.61*smoothstep(.07,.33,v));
    vec3 deep=mix(indigo,blue,.36*leaf.g+.32*smoothstep(.08,.73,r));
    c=mix(deep,pale,delayed*.94);
    c=mix(c,mix(milk,blue,delayed),ridged*.13);
    c=mix(c,mode==217.?jade:cherry,rim(r-burn,.009+.018*delayed));
    c=mix(c,milk,rim(v-.011,.011));
    c+=fire*vec3(.58,.84,1.)*exp(-v*3.);
    if(f>9125.&&f<9145.){
        float punch=(f-9125.83)/1.465;
        float note=clamp(floor(punch),0.,5.);
        float attack=smoothstep(-.04,.6,fract(punch));
        float hot=(1.-smoothstep(9135.,9144.,f))*smoothstep(9125.79,9126.21,f);
        float result=u-18009.-71.*(note+attack)+v*208.+31.*(leaf.g-.5);
        float flash=1.-smoothstep(24.,102.,abs(result));
        float leaflit=1.-smoothstep(-76.,32.,result);
        float step0=sin(6.28318*((u-17790.-v*44.)/88.));
        vec3 cool=mix(jade,milk,.58+.35*leaf.r);
        c=mix(c,cool,hot*leaflit*smoothstep(.0,.79,step0)*(.61+.23*page.r));
        c=mix(c,mix(cherry,milk,.79),hot*flash*(1.-smoothstep(.21,.54,v)));
        c=mix(c,milk,hot*pow(1.-fract(punch),2.)*leaflit*(1.-smoothstep(.23,.57,v)));
    }
}else if(mode==220.){
    if(beat<66.1||abs(beat-seed)>5.)discard;
    vec3 lil=texture(flower,tc).rgb;
    vec2 pic=vec2(.016+.418*u,.014+.463*v);
    if(ix==3.)pic.y=.504+.478*v;
    vec3 glaze=texture(silk,pic).rgb;
    bool line=ix==0.||ix==2.;
    float fringe=(line?glaze:lil).r;
    float falloff=smoothstep(.0,.26,u*(1.-u)*4.)*smoothstep(.0,.29,v*(1.-v)*4.);
    float wing=length((tc-vec2(.394,.5))*vec2(1.88,1.97))+.13*sin(12.*v+u*6.+glaze.r)+.16*glaze.r;
    if(fringe<.22+.85*smoothstep(3.3,5.,abs(beat-seed))+.98*(1.-falloff)+.93*smoothstep(.68,.97,wing+pat*.06))discard;
    if(length(pos-org)<58.+25.*pat)discard;
    c=line?glaze:lil;
    if(ix==1.)c=mix(blue,milk,smoothstep(.23,.86,fringe));
    c=mix(c,ix==1.?jade:cherry,.39*rim(fringe-.3,.01));
}else if(mode==221.||mode==222.){
    if(beat<92.||abs(u-metres)>2100.)discard;
    vec2 q=tile(vec2(.2+u*.0015+.14*sin(v*3.82),.13+.41*v));
    vec3 oil=texture(silk,q).rgb;
    float burn=1.-smoothstep(-125.,208.,u-lead+v*223.);
    float wake=1.-smoothstep(-48.,225.,u-metres+57.*v);
    if(v>.44+.42*oil.r+.14*pat||v>.8-.82*smoothstep(1210.,2096.,abs(u-metres)))discard;
    float vein=lines(15.*v+4.6*oil.g,.12);
    vec3 dark=mix(indigo,blue,.48*oil.g);
    vec3 bright=mix(blue,oil,.73+.22*vein);
    c=mix(dark,mix(bright,oil,vein*.61),.07+.51*wake+.42*burn);
    c=mix(c,mode==222.?jade:cherry,.94*rim(v-.21-.06*oil.r,.017));
    c=mix(c,milk,rim(v,.016));
    c+=vec3(.69,.74,.94)*exp(-abs(u-lead+v*195.)*.009);
}
