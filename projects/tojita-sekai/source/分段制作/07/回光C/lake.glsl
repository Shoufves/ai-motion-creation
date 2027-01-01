vec4 mask=texture(low,uv+bend);
    float shore=1.-smoothstep(.336,.357,v);
    float exposure=s(8170.,8195.)*(1.-smoothstep(.30*focus,.53*focus+.025,v+.033*(rough-.5)));
    float hair=texture(mane,uv+bend*.43).a;
    float angle=-.12*hump(8185.,8205.,8227.)+.126*s(8218.,8235.)+.86*s(8229.,8259.);
    float cz=266.*cos(angle)+557.*sin(angle);
    float sc=(1.+s(8229.,8259.)*.31)*(1.+s(8229.,8259.)*clamp((cz-160.)/2040.,-.23,.18));
    float dt=max(0.,(frame-8227.)/37.);
    float crown=.000606*((-557.*cos(angle)+266.*sin(angle))*sc-47.+dt*dt*(1540.+148.*dt));
    float contour=crown+.90*sq(p.x)+.018;
    float crownMask=smoothstep(contour-.021,contour+.044,p.y)*(1.-smoothstep(.248,.329,abs(p.x)));
    float coverHead=mix(mask.a*(1.-smoothstep(.181,.26,abs(p.x))),crownMask,s(8234.,8240.));
    float reflection=max(mask.r,mask.g);
    reflection=max(reflection,hair*(1.-coverHead));
    float lineInk=clamp(reflection*exposure*shore,0.,1.);
    if(kind==4)return vec3(lineInk);
    traceInk=lineInk;
    // The outside world is intact while a single lock is still on the lake.
    // The sky is exposed only with the change to the optical star.
    vec2 local=p-vec2(.071,-.032);
    float turn=dot(local,vec2(.202,.979));
    float path=1.49*s(8260.,8281.);
    float edge=length(vec2(local.x*.793,turn))+.055*(fine-.53);
    // An iris of water inherits the original lake. It expands into the sky
    // from the last glint rather than sweeping a band across the buildings.
    float plane=smoothstep(-.163,.27,path-edge);
    body=mix(body,beyond,plane*s(8260.,8266.));
