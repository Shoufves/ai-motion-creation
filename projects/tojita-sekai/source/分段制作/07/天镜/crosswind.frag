if(mode>=84.&&mode<=87.){
        float t=seed-beat;
        if(mode==87.){
            if(t>1.15||t<-.69)discard;
            vec3 inked=texture(etch,tile(tc*.83+.5*sin(seed*.75))).rgb;
            float gate=smoothstep(.17,1.14,t);
            float smear=.67+.27*inked.g+.12*pat;
            float edge=sin(u*3.14159);
            if(v>smear-gate*.94||v<.06*inked.r+.1*gate||edge<.21+.51*gate)discard;
            c=mix(ink(ix),inked,.13+.59*smoothstep(.08,.92,v));
            c=mix(c,ix==0.?blue:milk,rim(v-.141,.023));
            if(beat>56.)c=mix(c,indigo,pow(v,3.)*.47);
        }else{
            if(t>3.67||t< -1.95)discard;
            vec2 p=tile(vec2(u,.79*v)+.13*sin(seed*1.7));
            vec3 dusk=texture(etch,p).rgb;
            vec3 dawn=texture(feather,vec2(p.y,1.-p.x)).rgb;
            float grit=texture(fiber,vec2(u+seed,2.*v)).r;
            float stroke=inkdots(vec2(253.*u,142.*v)+.14*grit,.27-.16*dusk.r);
            float dis=smoothstep(1.29,3.66,t);
            float z=v+.03*grit+.04*dusk.r;
            float stair=smoothstep(.01,.21,u)*(1.-smoothstep(.771,.98,u));
            if(z>stair*(.63+.39*dawn.g)*(1.-dis)||stair<.06+dis*.64)discard;
            bool dark=ix==4.||ix==1.;
            vec3 other=dark?milk:indigo;
            vec3 sky=dark?dusk:dawn;
            float fresh=.26+.69*smoothstep(.13,.6,z);
            float cut=smoothstep(.43,.48,dusk.r+.061*grit);
            c=mix(ink(ix),sky,mode==84.?fresh:.21);
            if(mode==85.){
                c=mix(c,other,cut*.83);
                c=mix(c,ink(ix),.63*lines(dusk.g*17.+grit*.28,.087));
            }
            c=mix(c,indigo,.24*stroke+.1*lines(92.*v+grit*.31+u*3.,.18));
            c=mix(c,other,rim(z-.092,.019));
            c=mix(c,dye.y>0.?jade:cherry,rim(z-.081,.008));
            if(mode==86.)c=other;
        }
    }
