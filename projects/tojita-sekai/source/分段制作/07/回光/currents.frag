if(mode==264.||mode==265.){
    float elapsed=f-seed;
    if(elapsed< -39.||elapsed>20.||f>9234.)discard;
    float full=smoothstep(-39.,-17.,elapsed)*(1.-smoothstep(4.,18.,elapsed));
    vec2 point=vec2(u,.86*v+.04*sin(u*6.28));
    vec3 grain=texture(fiber,point*vec2(.72,1.9)).rgb;
    vec3 bank=texture(etch,tile(vec2(u,.15+.82*v))).rgb;
    vec3 inkplate=texture(feather,vec2(u,.86*v+.045)).rgb;
    vec3 veins=texture(samara,tc).rgb;
    float margin=pow(max(.0,sin(3.1416*u)),.54);
    float lip=.061*bank.r+.024*pat+.018*grain.r+.022*cos(u*32.+seed);
    float boundary=margin*(.64+.28*inkplate.r)-v-.062*bank.g;
    if(boundary<(1.-full)||v<lip||u<.005||u>.995)discard;
    float scallop=sin(u*14.+seed+2.*v)*.033;
    vec3 sky=mix(milk,vec3(.48,.73,.99),.16*pat+.23*bank.g);
    vec3 night=mix(indigo,blue,.12+.34*bank.b+.21*pat);
    vec3 tint=mod(seed,3.)>.5?jade:cherry;
    float key=mod(ix,2.);
    vec3 high=mix(night,sky,key),low=mix(sky,night,key);
    float pressure=sin(6.*u+seed)*.21+v+scallop;
    float rib=lines(172.*pressure+4.*grain.g+.52*bank.r,.12);
    float etch0=inkdots(tc*vec2(266.,102.),.259);
    float transfer=smoothstep(.31,.53,bank.r+.18*grain.g-.12*u);
    c=mix(high,mix(high,low,.68),transfer*smoothstep(.06,.37,v));
    c=mix(c,mix(low,tint,.49),.87*rim(v-lip-.034,.027));
    c=mix(c,low,.21*rib+.085*etch0);
    if(ix>=2.){
        vec3 print=mix(inkplate,mix(high,low,.79*veins.r),.68*veins.g);
        c=mix(c,print,.85*smoothstep(.01,.52,v+.11*grain.r));
        c=mix(c,tint,.65*rim(pressure-.127,.012));
    }
    if(ix>=4.){
        vec2 xy=vec2(u,.14+v*.79);
        float tr=texture(floret,xy).r;
        c=mix(high,low,tr);
        c=mix(c,tint,.63*rim(v-lip,.019));
        c=mix(c,milk,.14*grain.g);
    }
    if(mode==265.)c=mix(low,tint,.12+.47*veins.r);
    c=mix(c,low,rim(boundary-.012,.011));
    c=mix(c,milk,rim(v-lip-.006,.006));
    float haze=smoothstep(450.,1450.,depth)+.47*(1.-full);
    c=mix(c,mix(blue,sky,.37+.55*bank.r),min(.78,haze*.67));
}
