if(mode==61.||mode==62.){
        float distance=seed-beat;
        if(distance>2.11||distance<-.85)discard;
        float du=smoothstep(.39,1.58,distance);
        float dis=smoothstep(-.24,.21,beat-seed+.41);
        vec2 st=vec2(u,.86*v)+vec2(.27*sin(5.12*seed),.141*cos(4.1*seed));
        vec3 cloud=texture(etch,tile(st)).rgb;
        vec3 varnish=texture(feather,tile(st.yx)).rgb;
        float visc=texture(fiber,vec2(.75*u+seed,.82*v)).r;
        float lo=abs(v-.5)*2.;
        float crop=du+.11*(cloud.r-.45);
        if(lo>1.02-crop*1.03||u<du*.72-.021||u>.99-.16*du)discard;
        vec3 body=ink(dye.y);
        vec3 opposite=(dye.y==0.||dye.y==2.)?indigo:milk;
        float fib=inkdots(vec2(u*133.,v*96.),.32-.22*cloud.g);
        float shade=smoothstep(.18,.74,cloud.r+.077*visc);
        float coarse=smoothstep(.73,.81,cloud.g+.091*visc);
        c=mix(body,cloud,.081+.057*shade);
        c=mix(c,opposite,.13*fib);
        if(ix==0.){
            c=mix(c,opposite,.67*coarse);
            c=mix(c,varnish,.18*smoothstep(.39,.86,u));
        }else if(ix==1.){
            float h=lines(11.*cloud.g+visc*.42,.144);
            c=mix(c,opposite,.76*h);
            c=mix(c,opposite,.84*rim(v-.076,.006));
        }else if(ix==2.){
            float h=lines(16.*v+.56*sin(6.*u),.081);
            c=mix(c,opposite,.55*h);
            c=mix(c,indigo,smoothstep(.46,.49,v)*.43);
        }else{
            c=mix(c,opposite,.25*shade);
            c=mix(c,indigo,.79*rim(v-.082,.031));
            c=mix(c,cherry,.97*rim(v-.077,.011));
        }
        float quiet=1.-smoothstep(.21,.79,u);
        c=mix(c,body,quiet*.44);
        c+=.067*(visc-.52);
        if(mode==62.)c=ix==1.?jade:ix==2.?cherry:opposite;
        c=mix(c,opposite,rim(v-.991,.0043)*.8);
    }
