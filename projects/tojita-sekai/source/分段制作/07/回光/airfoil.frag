if(mode==262.||mode==263.){
    float elapsed=f-seed;
    if(elapsed< -31.||elapsed>15.||f<8283.||f>9337.)discard;
    float wave=smoothstep(-31.,-14.,elapsed)*(1.-smoothstep(8.,15.,elapsed));
    vec2 coord=tile(tc*vec2(1.04,.91)+.042*vec2(dye.y,sin(seed)));
    vec3 bank=texture(etch,coord).rgb;
    vec3 pel=texture(marble,vec2(.54*u,.44*v)+.025*seed).rgb;
    float combi=texture(fiber,tc*vec2(.19,.73)).r;
    vec3 toner=mix(indigo,blue,.22+.41*pel.g+.32*bank.b);
    vec3 sky=mix(milk,vec3(.54,.75,.995),.32*pel.r+.18*bank.b);
    vec3 edge=(dye.y>0.)?jade:cherry;
    float engrave=inkdots(tc*vec2(141.,91.),.21);
    float polarity=mod(ix,2.);
    vec3 high=mix(toner,sky,polarity);
    vec3 low=mix(sky,toner,polarity);
    if(mode==262.){
        vec3 fin=texture(samara,tc).rgb;
        float distance=fin.b;
        float lobe=pow(max(.001,sin(3.14159*u)),.636);
        float outer=.71-.39*u-.1*sin(4.21*u+1.1);
        float b=(v-outer)/(.45*lobe+.02);
        float tooth=1.-abs(b)+.17*(bank.r-.59)+.048*(pat-.43);
        float slip=ix<5.5?tooth:distance;
        if(ix<5.5){
            if(tooth<1.45*(1.-wave)||min(v,1.-v)<.005||u>.995||u<.005)discard;
            float cusp=abs(b)-.75*bank.b-.08*combi;
            float stripe=lines(b*22.+1.8*bank.g+.4*pat,.121);
            c=mix(high,low,.23*bank.r+.038*combi);
            if(ix>2.5)c=mix(c,mix(edge,low,.24),.86*smoothstep(.10,.22,cusp));
            if(ix<2.5)c=mix(c,low,.54*smoothstep(.35,.44,cusp));
            c=mix(c,low,stripe*.21);
            c=mix(c,edge,rim(tooth-.037,.022));
            c=mix(c,milk,rim(tooth-.008,.01));
        }else{
            if(fin.g<.52||distance+.11*bank.r<1.12*(1.-wave))discard;
            vec3 inkA=mix(high,mix(edge,high,.23),.49*engrave);
            if(ix==8.)inkA=mix(toner,edge,.62+.21*pel.b);
            c=mix(low,inkA,fin.r);
            c=mix(c,edge,.84*rim(distance-.009,.045));
        }
    }else{
        float x=u*2.-1.,y=v*2.-1.;
        float groove=texture(floret,tc).r;
        float cut=1.-(x*x+.91*y*y+.26*x*y+.22*abs(y))-.33*bank.r-.051*pel.b-.09*groove;
        if(cut<1.18*(1.-wave)||u>.992||u<.008||v>.997||v<.003)discard;
        float swath=sin(1.98*y+.45*x+.12*pel.r);
        float registration=lines(31.*(swath-.39*x+.13*bank.r),.165);
        c=mix(high,low,.12*bank.r+.17*engrave+.26*registration);
        if(ix>=5.5)c=mix(high,low,groove*.90);
        if(ix==2.||ix==4.)c=mix(c,edge,.56*smoothstep(.21,.62,x+.23*swath));
        c=mix(c,edge,rim(cut-.025,.018));
        c=mix(c,low,rim(cut-.085,.007));
    }
}
