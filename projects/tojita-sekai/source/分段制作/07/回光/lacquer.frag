uniform sampler2D low,mane,typography,roman;
vec3 breathe(vec3 city,vec2 p){
    float lake=1.-smoothstep(.309,.372,length(p));
    float plunge=s(8226.,8262.);
    float extend=s(8233.,8254.);
    float blink=s(8251.,8270.);
    float mark=s(8254.,8275.);
    float breath=hump(8216.,8236.,8256.);
    float t=frame-8143.;
    vec2 q=p/.756;
    vec3 cloudpaper=texture(ocean,tex(p*.87)).rgb;
    float v=length(p);
    float wash=s(8233.,8258.);
    vec3 beyond=vec3(.014,.04,.15)+.071*cloudpaper;
    vec3 body=mix(city,beyond,extend*smoothstep(.027,.55,length(p)*extend)+blink*(1.-extend*smoothstep(.027,.55,length(p)*extend)));
    if(v>.381&&frame<8233.)return city;
    float arc=length(q*vec2(1.,1.19));
    float fine=texture(ocean,.5+.92*q+vec2(.0036,-.002)*t).g;
    float rough=texture(ocean,.5+.74*q.yx+vec2(.002,-.0027)*t).r;
    float focus=s(8167.,8196.);
    float dist=0.;
    float light=0.;
    // An actual reflection lives under the rolling edge, followed by the glancing locks.
    if(frame<8205.){
        float roll=s(8136.,8143.)*(1.-s(8185.,8204.));
        vec2 h=q*vec2(1.,-1.);
        float k=s(8139.,8175.);
        float scan=(.47+1.71*k)*q.y-.042*sq(q.x)+.014*(fine-.5);
        vec2 st=vec2(h.x*(-1.08+.39*k),scan);
        float l=texture(roman,vec2(.501,.493)+st*vec2(1.194,1.94)).a;
        for(int j=0;j<3;j++){
            float d=clamp((t+2.-8.78*float(j))/32.,.0,1.);
            float side=j==1?-1.:1.;
            float front=.085+(.45-.14*float(j))*(1.-sq(1.-d));
            float y=side*q.y-.23*sq(q.x)+.026*(fine-.5)+.003*sin(18.*q.x+71.*q.y);
            float seam=y-front;
            float env=(1.-smoothstep(.61,1.,d))*smoothstep(.0,.14,d);
            float area=exp(-abs(seam)*22.);
            vec2 page=vec2(.486+.93*q.x+.32*d*q.y,.48-side*seam*4.9);
            float ink=texture(roman,page).a;
            light+=env*roll*(area*(.64+ink)+.58*ink*step(.0,y)+stroke(seam,.0012))*(.28+.52*rough);
            dist+=env*roll*area*side;
        }
        light*=smoothstep(.088,.165,abs(q.y));
        light+=roll*.16*l*smoothstep(.067,.145,abs(q.y));
    }
    float shine=0.;
    for(int i=0;i<4;i++){
        float phase=max(.0,frame-8221.-float(i)*3.8);
        float width=.053+.027*phase;
        float front=.21+phase*.015;
        float curve=q.y-front+.057*sq(q.x/width)+.011*(fine-.5)+.023*(rough-.4)+(.12-.06*float(i))*q.x;
        float gate=smoothstep(.0,4.,phase)*(1.-smoothstep(12.,23.,phase))*(1.-smoothstep(.58*width,width,abs(q.x)))*smoothstep(.073,.158,length(q-vec2(0.,.179)));
        shine+=gate*(.78*stroke(curve,.0016)+.64*stroke(curve-.013,.0007)+.89*exp(-abs(curve)*134.))*(.26+.95*fine);
        dist+=gate*sin(curve*154.)*exp(-abs(curve)*56.);
    }
    body+=lake*vec3(.25,.72,.98)*(.78*shine+light);
    body+=lake*breath*.39*exp(-sq((q.y-.245)/.16)-sq(q.x/.31))*vec3(.16,.416,.78);
    vec2 bend=vec2(.006,.0029)*dist*smoothstep(.209,.332,length(q));
    bend+=.0023*(fine-.5)*(1.-s(8230.,8244.));
    vec4 mask=texture(low,uv+bend);
    float protection=(1.-smoothstep(.20,.291,abs(p.x)))*(1.-smoothstep(.22,.272,length(p-vec2(0.,.046))));
    float a=s(8170.,8195.)*(1.-smoothstep(.3*focus,.53*focus+.025,v+.033*(rough-.5)));
    a=mix(a,1.,extend)*(1.-s(8263.,8275.));
    a*=max(lake,extend);
    vec4 hair=texture(mane,uv+.26*bend);
    vec3 veil=body*(1.-.44*a*mask.a)+vec3(.069,.323,.528)*mask.b*a*1.14;
    veil=mix(veil,ice,a*mask.x);
    veil=mix(veil,vec3(1.,.864,.836),a*mask.y);
    float fall=mix(lake,1.,extend)*(1.-s(8261.,8276.));
    fall*=mix(.92,1.,plunge)*(1.-protection*(1.-s(8227.,8249.)));
    body=veil*(1.-fall*hair.a)+hair.rgb*fall;
    // The slit is found through the locks, before the body of the sky lights.
    vec2 d=R(.202)*(p-vec2(.071,-.032));
    float y=d.y-(.46*sq(d.x)+.14*d.x)*(1.-mark);
    float extent=.007+1.15*mark*mark;
    float cover=(1.-smoothstep(.31*extent,extent,abs(d.x)))*mark;
    body+=mix(azure,rose,step(0.,y))*exp(-abs(y)*86.)*.62*cover;
    body+=vec3(.20,.64,.91)*exp(-length(d)*10.)*blink;
    body=mix(body,ice,max(stroke(y,.00127)*cover,star(d,vec2(.034,.064))*blink));
    return body;
}
