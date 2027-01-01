// Two actual creases cut from the painted sky. y points down the frame.
vec2 hinge(float s,float side){
    if(side<0.)return mix(vec2(-.595,-.688),vec2(.709,-1.081),.5+.5*s);
    return mix(vec2(.982,-.647),vec2(.726,.597),.5+.5*s);
}
vec2 inward(float side){
    vec2 delta=hinge(1.,side)-hinge(-1.,side);
    return normalize(vec2(-delta.y,delta.x));
}
float span(float s,float side){
    float r=side<0.?min(1.18*(s+1.),.521*(1.-s)):min(.635*(1.+s),1.065*(1.-s));
    r+=side<0.?-.173*max(.0,1.-abs(s+.03)*5.38):-.20*max(.0,1.-abs(s-.594)*6.19);
    float rough=tag(s*.84+side*1.45)*(side<0.?.94:.61);
    return max(.0,r+rough*ease0(1.,.74,abs(s)));
}
vec3 tip(float s,float side,float t,out vec3 paper){
    vec2 origin=hinge(s,side);
    vec2 n=inward(side);
    float length0=span(s,side);
    // The lower spur releases later. It keeps its print coordinates while the
    // crease advances into the sheet, so the tip briefly outruns the far edge.
    float slip=side<0.?.0:ease0(10911.,10929.,f-6.7*s);
    float loose=slip*ease0(.87,.14,abs(s-.191));
    float d=t*length0;
    float force=ease0(10802.,10825.,f-5.*s);
    float settle=ease0(10825.,10867.,f+7.*s);
    float late=ease0(10893.,10949.,f-12.*s);
    float flick=ease0(10927.,10949.,f-8.2*s);
    float a=side<0.? .085+.775*force+1.141*settle+.43*late:
        .041+.093*settle+.54*late+1.31*flick;
    if(side>0.)a+=.35*ease0(10805.,10813.,f-3.*s)-.29*ease0(10813.,10840.,f);
    float incline=a+.132*s+.28*t;
    float fold=min(d,.164+.049*s);
    float free0=d-fold;
    float crease=side<0.?.43+.28*force:.29+.225*late;
    float turn=incline+crease+.422*free0;
    float alt=sin(incline)*fold+sin(turn)*free0;
    float along=cos(incline)*fold+cos(turn)*free0;
    float recede=loose*(1.-ease0(10940.,10956.,f-4.*s));
    float arc=.274*recede*t*t;
    alt+=arc;
    along+=.14*recede*t*(1.-ease0(10929.,10942.,f));
    paper=vec3(origin+n*d,free0<.00001?incline:turn);
    return vec3(origin+n*along,-.003-max(.0,alt));
}
