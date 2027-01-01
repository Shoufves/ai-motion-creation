// The globe is kept at tangent scale but only the broken plates carry cloud ink.
    vec2 surface=vec2(atan(rd.x,rd.z),asin(rd.y));
    float sweep=(f-10110.)*.00139;
    bool inverse=f>=10390.;
    vec2 sweepUV=rot(inverse?.59:-.32)*surface*vec2(.44,.827)+vec2(.52,.61)+vec2(sweep,.015*s);
    vec2 uvBrush=rot(-.62)*surface*vec2(.33,.744)+vec2(.28,.48)+vec2(.004*s,-sweep*.37);
    vec3 papercloud=texture(Stratum,ping(sweepUV)).rgb;
    vec3 contour=texture(Stratum,ping(uvBrush)).rgb;
    float pigment=.63*lum(papercloud)+.22*lum(cirrus)+.15*lum(crest);
    vec2 trace=rot(.31)*sweepUV*vec2(227.,129.);
    vec3 upper=vec3(.01,.049,.202);
    vec3 lower=vec3(.026,.132,.446);
    float etch=mezz(uvBrush*vec2(181.,79.),.20+.34*lum(contour));
    vec3 silksky=mix(upper,lower,.62+.23*etch+.22*stars.b);
    float longstroke=surface.y+.457*surface.x+.048*surface.x*surface.x+.1;
    float whitened=ss(.69,.722,lum(contour)+.112*lum(stars));
    float aisle=ss(.098,.095,abs(longstroke-.109))+.54*ss(.021,.017,abs(longstroke+.083));
    silksky=mix(silksky,vec3(.06,.43,.8),whitened*(.14+.49*aisle));
    silksky=mix(silksky,mix(vec3(.025,.29,.719),vec3(.16,.883,.878),ss(.436,.653,lum(contour))),
                 .91*ss(.034,.0,abs(d))+.153*ss(.149,.005,abs(d)));
    vec3 intaglio=billow(sweepUV,trace,pigment*1.24-.05);
    float cut=(surface.x*.19+surface.y*.26)-.143*smoothstep(3.,12.,s)+.087;
    vec3 flour=mix(china,vec3(.721,.933,1.),.14+.56*ss(.97,.26,lum(papercloud)));
    intaglio=mix(intaglio,flour,ss(.126,.431,d)*.49+ss(.07,.01,d)*.76);
    float chip=ss(-.004,.002,cut+.041*(lum(papercloud)-.5));
    float chop=ss(.016,.010,abs(cut-.057+.004*stars.b));
    intaglio=mix(intaglio,mix(vec3(.1,.35,.793),jade,lum(papercloud)),.79*(1.-chip)*ss(.064,.128,d));
    intaglio=mix(intaglio,china,.58*chop);
    float shore=ss(-.002,.002,d);
    vec3 result=mix(silksky,intaglio,shore);
    if(inverse){
        vec3 polar=palette(.61*lum(contour)+.52*lum(crest)-.093*etch,night,
                          vec3(.076,.238,.627),vec3(.51,.701,.99),china);
        polar=mix(polar,china,ss(.21,.032,d)*.89);
        result=mix(mix(night,vec3(.076,.177,.435),.17+.42*etch+.39*stars.b),polar,shore);
    }
    float exposed=ss(.023,.0,abs(d-.003)+.01*(lum(papercloud)-.56));
    result=mix(result,mix(ice,china,ss(.34,.82,lum(contour))),.73*exposed);
    result=mix(result,china,ss(.0043,.0013,abs(d)));
    result+=vec3(.53,.224,.154)*glare*exp(-35.*abs(d));
    return min(result,1.);
