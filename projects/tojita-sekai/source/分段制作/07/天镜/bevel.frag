// Ease the three exposed shoulders into the same engraved outer bevel.
if(abs(seed-36.195)<.009 || abs(seed-59.528)<.009 || abs(seed-60.82)<.009 || abs(seed-60.195)<.009){
    bool low=seed<40.;
    bool high=abs(seed-60.195)<.009;
    bool pinch=seed>57.&&seed<60.;
    float r=low?.498:pinch?.537:high?.514:.597;
    float x0=(r-u)/(pinch?.256:.181);
    float edge=smoothstep(.0,1.,x0);
    float spine=low?.074:pinch?.208:high?.184:.135;
    spine+=.018*sin(17.*u+seed);
    float w=(pinch?.109:low?.338:high?.294:.428)*edge;
    float x1=(v-spine)/max(w,.0001);
    if(x0<=0. || abs(x1)+.048*inked.r>.984-gate)discard;
    c=mix(ink(ix),inked,.15+.3*smoothstep(.0,1.,abs(x1)));
    c=mix(c,ix==0.?blue:milk,rim(x1-.179,.053)*.91+.37*rim(x1+.79,.021));
    c=mix(c,ink(ix),.52*lines(9.*x1+3.*u,.101));
    col=vec4(c,1.);
    mv=vec4(.5+.5*trail.xy/max(.018,trail.z),depth,mode);
    return;
}
