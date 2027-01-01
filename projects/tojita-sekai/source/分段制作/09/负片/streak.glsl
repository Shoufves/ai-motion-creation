// Finite exposures. Each slit has straight edges and travels along a fixed sightline.
// Coordinates are in picture heights. No angular animation or screen-space bloom.
float blade(float d,float w){
    float a=max(.00035,.75/W);
    return ss(w+a,w-a,abs(d))*min(1.,1.3*w/a);
}
float wedge(float v,float l,float h,float softness){
    return ss(l-softness,l+softness,v)*ss(h+softness,h-softness,v);
}
vec3 exposure(vec2 p,float a,float at,float duration,float beta,float width,float mode){
    vec2 axis=vec2(cos(a),sin(a));
    vec2 q=vec2(dot(axis,p),dot(vec2(-axis.y,axis.x),p));
    float k=(f-at)/duration;
    if(k< -1.8||k>1.6||q.x<.006)return vec3(0.);
    // In perspective the cross-section recedes to a common point. The trace is the
    // segment between shutter close and shutter open, not a traveling sine wave.
    float reach=.61*exp(k*2.47);
    float behind=reach*(.042+.16*mode);
    float dist=q.x;
    float w=width*dist;
    float v=q.y-beta*dist;
    if(abs(v)>3.6*w+.014)return vec3(0.);
    float lead=dist+v*(mode-.42)*2.7;
    float span=wedge(lead,behind,reach,.002+reach*.014);
    float u=dist/reach;
    float raw=clamp(v/max(.0002,w),-4.,4.);
    float endcut=ss(.04,.19,u)*ss(1.04,.83,u);
    float shade=ss(.0,.78,u);
    float under=blade(v+.62*w,w*1.68)*wedge(dist,behind*.66,reach*.97,.012);
    vec3 c=vec3(.014,.046,.156)*under;
    // Broken triangular counters in the wider blades become the serifs of the name.
    float lip=blade(v,w*(.31+.61*shade));
    float layers=ss(.055,.139,width);
    float offset2=v+w*.8;
    float tiling=offset2/(.0075+.026*mode);
    float tooth=ss(.15,.06,abs(fract(tiling)-.5));
    float bridge=wedge(raw,.39,.78,.008)*wedge(u,.095,.741,.02);
    lip*=1.-layers*bridge*(.69*tooth+.26);
    float cleave=wedge(v,-.36*w,-.185*w,.00085)*wedge(u,.14,.79,.032);
    lip*=1.-cleave*layers;
    float silver=exp(-abs(v)*163.)*.48*wedge(u,.047,.85,.073);
    lip+=silver;
    float slit=ss(.27,.09,abs(raw+.29-(u-.5)*1.06))*ss(.16,.27,u);
    float notch=ss(.69,.8,u-.15*raw)*ss(.23,.32,raw);
    float body=lip*(1.-.93*slit)*(1.-notch);
    float stencil=blade(v-.84*w,.0007+.026*w)+blade(v+1.1*w,.00066+.043*w);
    float tail=blade(v+.08*w,.00124+.009*w)*wedge(dist,behind*.38,reach*1.27,.009);
    float fracture=blade(v+.593*w,.0015)*span*ss(.12,.32,u);
    float key=(body+stencil)*span*(.22+.8*endcut)+tail+fracture;
    // Companion marks: a dense edge, a long empty interval, one dark reverse.
    for(int j=0;j<7;j++){
        float g=float(j);
        float seed0=hash(vec2(at*.019,g+3.));
        float spread=(j<5?1.16+g*.135:-1.46-(g-5.)*.622);
        float slip=reach*(.28+seed0*1.33);
        float off=dist*sign(spread)*(.002+.013*seed0);
        float side=blade(v-spread*w-off,(.00045+.0032*seed0*seed0)*(.32+dist));
        key+=side*wedge(dist,slip*.075,slip,.001+slip*.026)*(.42+.56*seed0);
    }
    float visible=ss(-1.73,-.55,k)*ss(1.49,.68,k)*ss(.015,.125,dist);
    return visible*max(c,vec3(clamp(key,0.,1.)));
}
vec3 voidfield(vec2 p,vec3 ray){
    if(f<10930.||f>11056.)return vec3(.0003,.00054,.0011);
    vec2 q=p-vec2(.068,.032)*ss(10989.,10950.,f);
    vec3 c=vec3(0.);
    // A surviving fibre, a lower counterstroke, then a broad negative flank.
    c=max(c,exposure(q,-.426,10948.,7.1,0.,.019,.43));
    c=max(c,exposure(q,2.681,10953.,6.2,.074,.078,.11));
    c=max(c,exposure(q,-.313,10956.,4.2,-.058,.117,.67));
    c=max(c,exposure(q, .623,10960.,5.5,.011,.038,.48));
    c=max(c,exposure(q,-2.693,10963.,5.4,.023,.173,.28));
    c=max(c,exposure(q,-2.951,10965.,5.3,-.034,.019,.55));
    c=max(c,exposure(q,1.974,10968.,4.8,-.082,.057,.40));
    c=max(c,exposure(q,.321,10972.,6.1,.036,.19,.32));
    c=max(c,exposure(q,-.868,10975.,5.8,.003,.047,.33));
    c=max(c,exposure(q,2.87,10979.,4.9,-.008,.139,.09));
    c=max(c,exposure(q,2.58,10981.,5.2,-.051,.072,.53));
    c=max(c,exposure(q,-1.92,10983.,4.6,-.123,.087,.35));
    c=max(c,exposure(q,-.19,10987.,4.1,.04,.104,.18));
    c=max(c,exposure(q,-.405,10988.,4.1,.016,.048,.62));
    c=max(c,exposure(q, .822,10992.,5.8,-.121,.102,.24));
    c=max(c,exposure(q,-2.53,10995.,5.1,.047,.165,.35));
    c=max(c,exposure(q, .185,10999.,5.2,.163,.068,.29));
    c=max(c,exposure(q,2.93,11002.,4.8,-.022,.105,.1));
    c=max(c,exposure(q,-.68,11006.,4.7,.017,.146,.3));
    c=max(c,exposure(q, .522,11009.,4.1,-.064,.036,.23));
    c=max(c,exposure(q,-2.96,11011.,4.2,-.017,.076,.36));
    c=max(c,exposure(q,2.56,11014.,4.2,.03,.032,.48));
    // Narrow afterimages travel in clusters. Their angles are fixed and their
    // longitudinal gaps open up into the clear counter between the two words.
    float r=length(q);
    // Outermost typesetter's strokes travel through the camera. Their cut ends
    // pass first; only the long parallel filament is left in the exposure.
    for(int b=0;b<5;b++){
        float t0=float[5](10959.,10968.,10980.,10992.,11004.)[b];
        float du=f-t0;
        if(abs(du)>7.)continue;
        float spin=float[5](-.393,-2.78,2.743,.362,-.643)[b];
        vec2 pr=rot(-spin)*q;
        float z=exp(.341*du);
        float drift=pr.y-(b%2==1?-.23:.204)*z;
        float axis=pr.x;
        float e=axis/z;
        float k=drift/z;
        float visible=wedge(du,-6.9,6.4,.58)*ss(.015,.11,r);
        float gate=wedge(e+.76*k,.107,1.14,.023);
        float plane=wedge(k,.001,.109,.002)*gate;
        float slit=ss(.006,.0,abs(k-.045-.071*e))*wedge(e,.16,.63,.016);
        float score=ss(.0,.003,k)*ss(.046,.037,k)*ss(.22,.04,abs(fract(k*223.)-.5));
        vec3 light=vec3(1.)*(plane*(1.-.985*slit)*(1.-.89*score));
        float stroke=blade(drift-.116*z,.0026*z+.0005)*wedge(e,.075,2.1,.059);
        stroke+=blade(drift+.055*z,.0015*z)*wedge(e,-.067,1.76,.012);
        stroke+=blade(drift+.015*z,.007*z)*wedge(e,.021,1.33,.027);
        float black=wedge(k,-.062,.121,.002)*wedge(e,.059,1.31,.011);
        c=mix(c,max(vec3(.011,.032,.128)*black,light+stroke),max(black,clamp(stroke,0.,1.))*visible);
    }
    float thin=0.;
    float bluecut=0.;
    for(int i=0;i<8;i++){
        float centre=float[8](-2.83,-2.58,-.32,-.59,.23,.76,2.36,2.89)[i];
        float j=float(i);
        vec2 z=rot(-centre)*q;
        if(z.x<.008||abs(z.y)>z.x*.193)continue;
        float s=z.y/z.x;
        float count=44.+j*5.;
        float id=floor(s*count);
        float u=hash(vec2(id,j+1.));
        float v=hash(vec2(j+9.,id-.73));
        float offset=z.y-z.x*(id+.18+.65*u)/count;
        float speed=.18+.23*v;
        float age=fract((f-10933.)*speed*.213+u+v*.56);
        float end=exp((age-.68)*5.78);
        float k=wedge(z.x,end*(.053+.33*u),end,.019*end+.002);
        float shape=ss(.181,.047,abs(s))*ss(.002,.142,r)*(.11+.89*ss(-.35,.72,cos(.24*f+j*2.51)));
        float point=blade(offset,.0005+.0033*sq(u)*z.x);
        thin=max(thin,shape*point*k*(.44+.56*v));
        bluecut=max(bluecut,k*shape*blade(offset+.004*z.x,.0026*z.x));
    }
    c=max(c,max(vec3(thin),bluecut*vec3(.014,.048,.162)))*ss(10931.,10951.,f);
    return c*ss(11047.,11009.,f);
}
