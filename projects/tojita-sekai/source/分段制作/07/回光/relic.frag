if(mode==269.||mode==270.||mode==271.){
    if(f>=9338.||f<9160.)discard;
    vec3 dark=mix(indigo,blue,.086+.42*pat);
    vec3 silver=mix(milk,vec3(.61,.79,.94),.12+.31*pat);
    if(mode==269.){
        float r=length(tc);
        vec2 q=vec2(.494,.496)+.5*tc*vec2(1.,-1.);
        vec3 pet=texture(floret,q).rgb;
        float close=smoothstep(9214.,9269.,f);
        float delta=(f-9299.-seed*1.75)*.079;
        float away=smoothstep(-.03,1.,delta);
        float slit=pow(sqrt(abs(u))+.91*sqrt(abs(v)),2.);
        float bite=.011+.008*pat+.076*away;
        if(pet.g<.5||max(abs(u),abs(v))>.99||r>1.46*close||slit<bite)discard;
        float dot0=inkdots(tc*123.,.24);
        float heart=length(tc*vec2(1.,1.1))+.018*sin(9.*atan(v,u));
        vec3 rose=mix(jade,cherry,smoothstep(-.05,.02,v+.21*u));
        vec3 chroma=mix(blue,rose,.42*dot0+.23*pat);
        vec3 primary=mix(milk,dark,pet.r);
        vec3 reverse=mix(chroma,milk,pet.r);
        float turn=smoothstep(.035,.11,delta+.31*r-.32+.081*pat);
        c=mix(primary,reverse,max(turn,1.-smoothstep(.1,.176,heart)));
        c=mix(c,rose,pet.r*(1.-smoothstep(.049,.27,heart)));
        c=mix(c,rose,.91*rim(pet.b-.027,.038));
        c=mix(c,milk,rim(slit-.091,.009));
    }else{
        float t=f-seed;
        float show=smoothstep(-28.,-11.,t)*(1.-smoothstep(3.,11.,t))*(1.-smoothstep(9333.+1.7*cos(seed),9338.,f));
        if(seed>9295.)show*=smoothstep(-8.,-4.,t)*smoothstep(9292.,9297.,f);
        if(show<.01)discard;
        vec3 mask=texture(samara,tc).rgb;
        vec3 colour=(ix==2.||ix==3.)?(ix==2.?jade:cherry):blue;
        vec3 print=texture(etch,tc).rgb;
        float open=.96*(1.-show)+.066*(.43-print.r);
        float ridge=lines(57.*(v-.074*sin(5.*u))+.19*pat,.12);
        float tear=smoothstep(-3.25,.18,t+.49*sin(u*8.));
        if(mode==270.){
            if(mask.g<.54||mask.b<open||min(min(u,v),1.-max(u,v))<.002)discard;
            if(ix==3.&&v<.15*print.r+.052)discard;
            float coat=mod(ix,2.);
            vec3 ground=mix(silver,dark,coat);
            vec3 vein=mix(dark,milk,coat);
            vec3 neg=mix(mix(dark,colour,.42+.33*pat),milk,mask.r);
            c=mix(ground,vein,mask.r);
            c=mix(c,neg,tear);
            c=mix(c,print,.128+.089*ridge);
            c=mix(c,colour,rim(mask.b-.025,.055)*show*.63);
            if(ix>=2.)c=mix(c,colour,.23*mask.r);
        }else{
            vec3 pet=texture(floret,tc).rgb;
            float egg=length((tc-.5)*vec2(1.83,2.18));
            float peel=.46+.32*sin(3.14*u)-.31*abs(u-.5);
            if(egg+.086*print.g>1.0-open||v>peel||v<.135+.10*print.r||min(u,1.-u)<.017)discard;
            vec3 paint=mod(dye.y,2.)<.99?cherry:jade;
            float switch0=step(.51,sin(dye.y+.7));
            c=mix(mix(milk,dark,switch0),mix(dark,milk,switch0),pet.r);
            c=mix(c,paint,.46*pet.r*tear);
            c=mix(c,paint,rim(v-.135,.011)+.61*rim(v-peel,.036));
        }
    }
}
