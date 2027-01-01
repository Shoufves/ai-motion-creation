uniform sampler2D Gem;
vec2 axisPoint(float t){
    vec2 eye=vec2(.017,.009);
    eye+=vec2(-.112,.122)*ss(-1.,9.,t);
    eye+=vec2(.183,-.12)*ss(7.,20.,t);
    eye+=vec2(-.197,-.24)*ss(16.,34.,t);
    eye+=vec2(.41,.356)*ss(27.,48.,t);
    eye+=vec2(-.275,-.175)*ss(42.,67.,t);
    return eye;
}
// Intersect the view ray with a tilted moving stratum. Its image point stays fixed at the given anchor.
vec3 intersect(vec2 p,vec2 anchor,float z,vec2 slope,float spin){
    vec2 s=rot(-spin)*(p-anchor);
    float dist=z/(1.+dot(s,slope));
    vec2 q=dist*s;
    q.x*=sqrt(1.+slope.x*slope.x);
    q.y*=sqrt(1.+slope.y*slope.y);
    return vec3(q,dist);
}
vec3 descent(vec3 old,vec2 p,vec2 q){
    float t=f-10724.;
    float beat=hit.x-22.;
    float du=t+.76*beat+2.74*(1.-ss(3.,8.7,t));
    float accel=du-1.04;
    float shove=hit.y;
    vec2 way=axisPoint(t);
    float v=ss(50.,67.,t);
    vec2 sun=vec2(.023,-.054);
    vec2 far=p-sun;
    float tilt=ss(41.,63.,t);
    float lift=ss(51.,69.7,t);
    float arc=1.-lift;
    float radius=1.+2.194*arc*arc+.654*(1.-tilt);
    vec2 at=vec2(.86-.26*tilt,.92-.082*tilt)*arc;
    vec2 pos0=sun+rot(-.79*arc)*(far-at)/radius;
    vec2 warp=pos0/sz;
    float beyond=ss(.537,.672,max(abs(warp.x),abs(warp.y)))*(1.-ss(63.,70.,t));
    vec3 halo=texture(Nebula,ping(.442+pos0*vec2(.521,.741))).rgb;
    vec3 globe=mix(texture(Gem,ping(.5+warp)).rgb,halo,beyond);
    vec3 c=globe;
    float peel=1.-ss(47.,63.,t);
    vec2 m=pos0-sun;
    float ring=length(m);
    vec3 echo=lowsea(.58*normalize(m+.0001)*sin(15.*ring)+vec2(.12*tilt,-.44*lift));
    float rim=core(ring-.319,.006)*peel;
    float band=ss(.339,.272,ring)*ss(.168,.29,ring);
    c=mix(c,mix(vec3(.052,.181,.639),alba,ss(.082,.444,lum(echo))),peel*band);
    c+=vec3(.69,.96,1.)*rim;

    // The black estuary, at first a hairline in the print, becomes open sky between nightside ridges.
    float ex=ss(40.,70.,du);
    float noon=ss(38.,59.,t);
    vec2 sides=vec2(.06,.05);
    vec3 a=intersect(p,way,.74-.00933*du,vec2(-.31,.41)*sin(ex*3.14),.48-1.37*noon);
    vec2 dark=a.xy*vec2(1.,1.13)+vec2(.144-.16*ex,.174-.253*ex);
    vec3 side=lowsea(dark);
    float territory=abs(a.y+.384*a.x+.044*sin(11.*a.x+noon)+.13*(lum(side)-.19));
    float r=territory-.214*ex*ex*ex-.018;
    r+=.115*lum(side);
    vec3 dusk=mix(side,vec3(.51,.94,1.),ss(.202,.62,lum(side))*.72);
    float change=lum(glass(dark*1.71+vec2(.41,.017*t)));
    dusk=mix(dusk,mix(rose,alba,side.g),ss(.33,.57,lum(side))*ss(.042,.0,abs(r)));
    dusk+=vec3(.38,.59,.66)*ss(.017,.001,abs(r))*(.41+.56*shove);
    float shore=r+.014*(lum(side)-.14)+.017*(change-.57);
    float aa=max(fwidth(shore)*.57,.00035);
    float overprint=ss(71.,63.,du)*ss(.0,.032,a.z);
    c=mix(c,dusk,ss(-aa,aa,shore)*overprint);
    c=mix(c,mix(vec3(.05,.365,.881),alba,ss(.08,.23,lum(side))),
          overprint*core(shore-.0018,.00081+.00036*shove));

    // The shell is cut away along the silhouette of its own fossil inscription, not a rectangular portal.
    float dive=ss(19.,53.,du);
    vec2 ledge=vec2(-.313,.118);
    vec2 dir=vec2(1.207,-.359);
    vec2 pilot=way+dir*(.19-.71*dive)+vec2(.0,.23-.278*dive);
    vec3 b=intersect(p,pilot,.964-.0171*du,vec2(.221,.127)+vec2(-.34,.516)*dive,-.68+.92*dive);
    vec2 raw=b.xy+ledge;
    vec3 ammonite=keel(raw);
    float rough=lum(ammonite);
    float edge=raw.y+.23*raw.x-.093*dive+.123+.106*rough-.74*ss(38.,53.,du);
    float balance=ss(.014,.136,rough);
    float keep=ss(.0,.011,edge)*max(ss(.17,.37,edge),ss(.068,.102,rough));
    float fossil=ss(.491,.438,max(abs(raw.x)*.5625,abs(raw.y)));
    vec3 bone=mix(mix(ultramarine,rose,ss(.01,.39,rough)),alba,ss(.66,.94,rough));
    vec3 age=mix(ammonite,bone,.54+.39*shove);
    age+=vec3(.374,.512,.484)*core(edge-.037,.007);
    c=mix(c,age,fossil*keep*ss(.009,.074,b.z));

    // The glacial river is a real gap in the mountain plate, revealing the previous blue layer.
    float plunge=ss(5.,41.,du);
    vec3 g=intersect(p,way+vec2(.124,-.16)*plunge,1.01-.02331*du,vec2(.411,-.527)*plunge,-.134-1.07*plunge);
    vec2 lith=g.xy+vec2(-.044,.012)+vec2(.176,.293)*(plunge-.672);
    vec3 rock=polar(lith);
    float rank=lum(rock);
    float gorge=lith.y-.448*lith.x-.032+.141*rank;
    float cl=ss(.103,.209,rank)*ss(.006,.041,gorge+.233);
    float taper=ss(.52,.463,max(abs(lith.x)*.5625,abs(lith.y)));
    float range0=ss(.037,.137,g.z)*taper;
    vec3 crush=mix(rock,nitrate(rock,lith),.213+.36*ss(.218,.523,plunge));
    float flash=core(lith.x+.312-1.16*plunge+.621*lith.y,.006+.0031*shove);
    crush=mix(crush,rose,.75*flash*ss(.424,.812,rank));
    c=mix(c,crush,cl*range0);
    if(du<31.){
        // The wind is the front of the plate; its small black eye travels across the frame.
        float sail=ss(-.61,24.1,du);
        vec3 h=intersect(p,way,.927-.03486*du,vec2(.611,-.409)*sail,.13+1.556*sail);
        vec2 coord=rot(-2.256)*h.xy/vec2(1.574,.892)+vec2(.566,.549);
        vec4 whirl=plate(Typhoon,coord);
        float a0=ss(.499,.403,max(abs(coord.x-.5),abs(coord.y-.5)));
        vec3 glint=mix(whirl.rgb,palette(lum(whirl.rgb),night,lapis,ice,alba),.62*ss(.081,.45,sail));
        glint=mix(glint,alba,shove*.24*whirl.a);
        float hole=ss(.018,.097,length(h.xy))*.84+.16;
        c=mix(c,glint,a0*whirl.a*hole*ss(.011,.144,h.z));
    }
    if(t>=3.)return c;
    // The first gust cuts beyond the liquid along the turning white crest.
    vec2 jet=rot(.69-.38*t)*(p-way);
    float phase=atan(jet.y,jet.x);
    float front=length(jet*vec2(.72,1.12))-.404-.187*t-.039*t*t;
    float blade=front-.077*lum(c)-.138*cos(2.*phase+.41)-.011*lum(rock);
    float border=max(.0018,.52*fwidth(blade));
    vec3 exposed=mix(old,c,ss(border,-border,blade));
    return mix(exposed,mix(ice,alba,lum(c)),core(blade+.012,.004));
}
