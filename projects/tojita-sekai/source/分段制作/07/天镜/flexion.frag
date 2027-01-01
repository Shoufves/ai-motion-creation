if(mode==66.){
        float t=seed-beat;
        if(t>2.15||t< -2.)discard;
        vec3 a=texture(etch,tile(vec2(.14+u*.81,v*.67)+sin(seed)*.15)).rgb;
        vec3 h=texture(feather,tc).rgb;
        float chip=texture(fiber,2.*tc).r;
        float vel=smoothstep(.01,2.1,t);
        float r=v+.218*a.g+.037*(chip-.5);
        float reach=1.-vel;
        if(r>.86-.76*vel||r<.056+.21*vel||abs(u-.5)>.49-.29*vel)discard;
        c=mix(ink(ix),ix==0.?h:a,smoothstep(.14,.67,v)*.94+.046);
        c=mix(c,ix==0.?indigo:milk,rim(r-.112,.006)*.9);
        c=mix(c,indigo,inkdots(182.*tc,.26-.17*a.g)*.3);
        c=mix(c,milk,.42*lines(72.*v+.14*chip+3.*sin(12.*u),.098)*smoothstep(.41,.77,a.g));
    }
