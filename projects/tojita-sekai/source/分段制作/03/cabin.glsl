// Only the outer porcelain loft owns this recess. Work in metres, along the
// actual side of the carrier. The edge, glass, rider and far light have depth.
uniform sampler2D portrait;
vec3 cabin(vec3 ceramic,vec3 W,vec3 R,vec3 ray,vec3 n){
    vec3 local=transpose(pose)*(W-origin);
    if(local.x>-.09)return ceramic;
    vec2 p=vec2(1.243-local.z,-.211-local.y);
    vec2 g=p;
    g.y+=.075*g.x-.13*g.x*g.x;
    float rocker=1.-.179*g.x;
    float heel=length(vec2(min(.0,g.x+.288)*1.19,g.y/rocker))-.595;
    float lid=length(vec2(max(.0,g.x-.128)*.511,g.y/rocker))-.595;
    float distance=max(heel,lid);
    if(distance>.151)return ceramic;
    vec3 bone=texture(shell,vec2(.082+.193*(p.x+.981),.12+.537*(p.y+.673))).rgb;
    vec3 varnish=texture(depthTex,vec2(.099+.094*(p.x+.812),.321+.253*p.y)).rgb;
    float lower=ss(-.37,.412,g.y);
    vec3 iron=vec3(.031,.054,.171)+varnish*.169;
    vec3 lip=mix(iron,ivory*bone,ss(.022,.029,distance)*ss(.117,.104,distance)*(.337+.663*lower));
    lip=mix(lip,ceramic*.736,ss(.123,.138,distance));
    lip=mix(lip,midnight,ss(.018,.002,abs(distance-.073))*.749);
    lip=mix(lip,vermilion*bone,ss(.027,.021,abs(distance-.071))*ss(.372,.382,p.x)*lower);
    lip+=ss(.0,.006,distance)*ss(.022,.019,distance)*(.227+.486*lower);
    vec3 r=transpose(pose)*ray;
    vec3 dir=r/max(.35,r.x);
    // A shallow interior print behind the glass: the face is registered
    // in the cabin, and the painted reflection runs over it, not with it.
    vec3 seat=local+dir*max(.0,-.451-local.x);
    vec2 a=vec2(1.417-seat.z,-.102-seat.y);
    float swing=ss(3850.,3877.,f);
    vec2 b=along(a,.052-.114*swing)*vec2(-526.,526.)+vec2(707.,258.);
    float tips=ss(607.,148.,b.x);
    b.y+=tips*(.174*(644.-b.x)+31.*sin(.012*b.x+.264*f));
    b.x+=14.*tips*sin(.139*f);
    vec4 girl=texture(portrait,clamp(b/vec2(1024.,1536.),.0001,.9999));
    float cut=ss(.117,.772,girl.a)*ss(.0,4.,b.x)*ss(.0,3.,b.y);
    float light=lum(girl.rgb)/max(.05,girl.a);
    float m=miles;
    vec3 reflection=sky(vec3(R.x,abs(R.y),R.z));
    vec2 uv=vec2(.421-.151*g.x+.028*dir.z,.343+.362*g.y-.08*dir.y);
    vec3 matt=texture(stencil,clamp(uv,.01,.987)).rgb;
    float paper=ss(.371,.621,lum(matt));
    vec3 deep=mix(vec3(.024,.076,.202),vec3(.211,.437,.736),ss(-.183,.82,g.x-.76*g.y));
    deep=mix(deep,vec3(.561,.768,.95),paper*.428);
    float hood=ss(.03,.018,abs(p.x-.614-.431*g.y));
    deep=mix(deep,iron,hood*.672);
    vec3 crayon=mix(vec3(.03,.043,.148),vec3(.234,.327,.546),ss(.146,.739,light));
    crayon=mix(crayon,vec3(.95,.954,1.)*bone,ss(.604,.938,light)*.968);
    float shade=fract(.057*m-.174*(p.x+.367*p.y)+.325);
    float glade=window(.231,.30,.565,.586,shade);
    vec3 inside=mix(deep,crayon,cut);
    float band=ss(.44,.32,g.y-.276*p.x);
    inside=mix(inside,inside*vec3(.214,.305,.566),.748*glade);
    // The moving quay changes the reflected sky and the shadow of the rebate.
    float flank=.711*p.x+.398*p.y+.071*m+dir.z*.212;
    float echo=abs(fract(flank*.671)-.5);
    float shine=ss(.114,.111,echo)*ss(.012,.055,echo);
    vec3 cliff=texture(chasm,vec2(.56+.257*sin(p.x-.061*m),.286+.327*(p.y+.533))).rgb;
    vec3 ref=mix(reflection,cliff,.642);
    float frost=.142+.124*ss(.0,.83,abs(g.y))+.424*shine;
    inside=mix(inside,ref,frost*(1.-.32*cut));
    inside+=.12*ss(.017,.004,abs(echo-.016))*band*vec3(.593,.854,1.);
    inside*=.417+.583*ss(-.008,-.119,distance);
    inside*=.723+.277*ss(-.54,-.31,g.y+.033*p.x);
    inside+=ss(.01,.0,abs(distance+.032))*(.167+.151*lower)*ivory;
    // A glazed recess persists in the same place even when the cabin reflects
    // a bright sky. At grazing incidence its occupants are wholly obscured.
    float glance=ss(6.98,2.82,length(eye-W))*ss(3822.,3837.,f);
    float ridge=-.37*dir.z+.66*dir.y+g.x-.46*g.y;
    float glare=ss(.15,.87,ridge+.384*ss(3886.,3896.,f));
    float expose=glance*(1.-.69*glare);
    vec3 pale=mix(ceramic,reflection*.623+vec3(.288,.329,.411),.435);
    pale=mix(pale,ivory*.723+.283*reflection,glare*.56);
    pale*=.788+.177*ss(-.011,-.141,distance);
    float trace=ss(.054,.024,abs(distance+.033));
    pale+=.11*trace;
    // The sunlit edge and recessed gasket remain under the print highlight.
    inside=mix(pale,inside,expose);
    float glazeOpen=clamp(.317+.683*glance+.091*ss(.082,.011,abs(distance)),0.,1.);
    lip=mix(ceramic,lip,glazeOpen);
    vec3 windowed=mix(lip,inside,ss(-.009,-.014,distance));
    return mix(ceramic,windowed,ss(.149,.143,distance));
}
