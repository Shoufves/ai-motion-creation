if(mode==63.||mode==64.){
        float t=seed-beat;
        if(t>1.36||t< -1.24)discard;
        vec2 addr=tile(vec2(u+sin(seed*.45),v*.64+.326));
        vec3 cloud=texture(etch,addr).rgb;
        vec3 lace=texture(feather,tile(vec2(u,v*.57+sin(4.5*u)*.17))).rgb;
        float mark=texture(fiber,vec2(2.*u,.91*v)+seed*.12).r;
        float a=clamp(.08+.73*cloud.r+.064*mark,.01,1.);
        float w=v+.061*(mark-.6)+.055*sin(u*13.)+.093*lace.g;
        float gate=smoothstep(.18,1.33,t);
        if(u<.04+gate*.15||u>.969-gate*.31)discard;
        float j=pow(sin(3.141593*u),.81);
        if(mode==63.&&(w>j*(1.-gate)*(.449+.45*lace.r+.16*mark)||w<.056+gate*.06))discard;
        if(mode==64.&&(gate>.39||u<.18||u>.72))discard;
        float shoulder=smoothstep(.034,.42,v);
        vec3 pigment=ix==0.?mix(milk,lace,shoulder):mix(ink(ix),cloud,.11+.82*shoulder);
        c=mix(pigment,indigo,.29*inkdots(vec2(200.*u,121.*v),.31-.25*cloud.r));
        c=mix(c,ix==0.?blue:milk,rim(w-.093,.02)*.92);
        c=mix(c,dye.y>0.?cherry:jade,rim(w-.113,.009)*.86);
        if(mode==64.)c=mix(milk,blue,1.-smoothstep(.41,.78,mark));
    }else if(mode==65.){
        float dist=u-lead;
        float fire=1.-smoothstep(0.,211.,abs(dist+46.));
        float tide=1.-smoothstep(-218.,.0,dist);
        vec2 addr=vec2(u*.0021,v*.79+.123*sin(.009*u));
        vec3 sky=texture(etch,tile(addr)).rgb;
        vec3 paper=texture(feather,tile(addr+vec2(.11,.0))).rgb;
        float grain=texture(fiber,vec2(u*.024,4.*v)).g;
        float cut=v+.028*grain-.24*sky.r+.038*sin(u*.013);
        if(cut>.39+.43*paper.r||dist>138.+74.*paper.r-v*224.||u-metres>580.)discard;
        float stark=(dye.y>0.?1.-tide:tide);
        c=mix(mix(indigo,sky,.37),mix(milk,paper,.38),stark);
        c=mix(c,blue,lines(.32*grain+u*.004+91.*v,.13)*smoothstep(.07,.32,v)*.46);
        c=mix(c,dye.y<0.?jade:cherry,.91*rim(cut-.036,.013));
        c=mix(c,milk,rim(v-.009,.006));
        c+=vec3(.25,.65,.93)*fire*exp(-5.*v);
    }
