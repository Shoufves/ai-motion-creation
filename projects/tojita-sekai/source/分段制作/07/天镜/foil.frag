if(mode==225.){
    if(abs(age)>2.65||beat<66.3)discard;
    vec2 q=vec2(u*.41+.48,.24+.62*v);
    vec3 wing=texture(silk,q).rgb;
    vec3 cloud=texture(etch,tile(vec2(q.x+.69,q.y+seed*.59))).rgb;
    float bore=v+.056*pat+.088*cloud.r;
    float fold=bore+.47*u*u+.052*sin(u*8.1+seed);
    if(fold>1.1-1.33*smoothstep(1.28,2.58,abs(age)))discard;
    float print=smoothstep(.23,.88,wing.r);
    float grain=lines(75.*bore+2.3*wing.r,.104);
    float lift=smoothstep(-.96,-.18,age+u*.28+.33*v);
    float pos=smoothstep(.17,.69,print+.075*grain);
    vec3 back=mix(indigo,ix==1.?jade:blue,cloud.g);
    vec3 velum=mix(milk,wing,.29+.68*smoothstep(.25,.6,pos));
    vec3 face=mix(back,velum,.5+.5*dye.y);
    vec3 rear=mix(velum,back,.5+.5*dye.y);
    c=mix(face,rear,lift);
    c=mix(c,milk,.17*grain);
    c=mix(c,ix==3.?cherry:jade,rim(v-.036,.009));
    c=mix(c,milk,rim(v-.057,.006));
    c=mix(c,wing,smoothstep(.14,.66,v)*.74);
}else if(mode==224.){
    if(abs(age)>1.36||beat<66.18)discard;
    vec2 q=vec2(.5*u+.5,v);
    vec3 rib=texture(silk,vec2(.47+.49*q.x,.03+.57*q.y+.15*sin(seed))).rgb;
    float j=abs(u);
    float d=v+.13*rib.g+.039*pat;
    if(j>.97||d>.84-.107*j*j-.97*smoothstep(.61,1.35,abs(age)))discard;
    vec3 ground=ink(ix);
    vec3 opposite=ix==4.||ix==1.?milk:indigo;
    float line=lines(v*63.+1.76*pat,.09);
    c=mix(ground,rib,.06+.48*smoothstep(.28,.96,d));
    c=mix(c,opposite,(.47*line+.71*rim(d-.57,.018)));
    c=mix(c,ix==0.?blue:milk,rim(v,.014));
}else if(mode>=230.&&mode<=234.){
    if(beat<99.)discard;
    float j=seed;
    float rip=beat-dye.y;
    if(mode==234.){
        float t=f-9330.-.47*j;
        if(t< -5.||j>0.&&t>17.)discard;
        float rim0=abs(v);
        float lum=1.-smoothstep(.18,.96,rim0);
        vec3 grain=texture(etch,tc*.31+.49).rgb;
        c=mix(cherry,vec3(1.,.739,.794),.51*lum+.32*grain.g+.082*v);
        c=mix(c,indigo,.96*smoothstep(.84,.99,rim0));
        c=mix(c,milk,.59*rim(v-.11*u*u,.03));
        if(j>0.)c=mix(c,blue,step(.5,fract(j*.719))*.76);
    }else if(mode==232.){
        c=ix==0.?cherry:ix==1.?milk:indigo;
        if(ix<.1){
            vec2 r=abs(vec2(cos(u),sin(u))*v);
            c=mix(c,milk,1.-smoothstep(.87,.96,sqrt(r.x)+sqrt(r.y)));
        }
    }else if(mode==231.){
        c=mix(indigo,milk,.26+.28*u);
        c=mix(c,indigo,rim(u+.58,.13));
        c=mix(c,mod(seed,4.)<1.?jade:cherry,rim(v-.277,.014));
    }else{
        if(v<.264||mode==233.&&(rip< -2.13||rip>1.3))discard;
        float screen=(u+j)/22.;
        float fire=smoothstep(-.3,.01,rip)*(1.-smoothstep(.07,.91,rip));
        float place=(screen-.5)*2.;
        vec2 pict=vec2(.494+place*.475,.014+.961*(1.-v)/.736);
        vec3 leaf=texture(silk,pict).rgb;
        vec2 key=vec2(.452+place*.65,.018+.958*(1.-v)/.736);
        vec3 bloom=texture(flower,key).rgb;
        vec3 et=texture(etch,pict).rgb;
        float ink0=smoothstep(.11,.31,bloom.r);
        vec3 enamel=mix(indigo,blue,.31+.4*et.g);
        c=mix(enamel,leaf,.89);
        vec3 shadow=mix(indigo,blue,.55*leaf.b);
        c=mix(shadow,c,.69+.31*step(.5,place));
        vec3 iris=mix(cherry,milk,smoothstep(.38,.99,bloom.g));
        c=mix(c,mix(bloom,iris,.78),ink0);
        float spine=abs(2.*u-1.);
        c=mix(c,indigo,.26*spine+.19*step(.5,u));
        c+=.128*lines(v*183.,.22)*vec3(.47,.63,.93);
        c=mix(c,milk,rim(v-.919,.0035)+rim(v-.296,.0055));
        c=mix(c,indigo,step(.948,v)+step(v,.278));
        c=mix(c,mix(jade,cherry,step(.5,mod(seed,3.))),rim(v-.958,.009));
        c=mix(c,milk,rim(u,.016)+rim(v-.952,.0029)+rim(v-.98,.0017));
        c=mix(c,cherry,.59*smoothstep(.69,.95,abs(u-.5)*1.95)*rim(v-.929,.008));
        c=mix(c,milk,.67*fire*(.27+.73*spine));
        if(mode==233.){
            float rim1=.036+.096*pat;
            if(v<.28+.72*(1.-smoothstep(-2.17,-1.61,rip))||v>.986-.055*et.g-.2*abs(u-.5))discard;
            c=mix(c,leaf,.57);
            c=mix(c,milk,rim(u-.81,.018)+rim(u-.74,.004));
        }
    }
}
