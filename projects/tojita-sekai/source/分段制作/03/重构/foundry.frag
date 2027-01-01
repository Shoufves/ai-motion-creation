#version 330
in vec3 normal,pt,eye;
in vec2 uv;
in float id,accent;
uniform float distanceTravelled,f,edition;
uniform sampler2D engraving,ornament,sunrise,city;
uniform mat4 view;
out vec4 frag;
#ifdef FROST
vec3 ink=vec3(.026,.077,.218);
vec3 snow=vec3(.965,.998,1.);
vec3 gold=vec3(.295,1.,.786);
vec3 madder=vec3(.961,.064,.457);
vec3 wine=vec3(.076,.202,.641);
vec3 cobalt=vec3(.05,.19,.966);
vec3 jade=vec3(.022,.781,.994);
#else
vec3 ink=vec3(.016,.018,.082);
vec3 snow=vec3(1.,.965,.786);
vec3 gold=vec3(1.,.822,.09);
vec3 madder=vec3(.828,.04,.176);
vec3 wine=vec3(.317,.018,.241);
vec3 cobalt=vec3(.132,.067,.619);
vec3 jade=vec3(.002,.81,.88);
#endif
void main(){
    vec3 n=normalize(normal);
    vec3 v=normalize(transpose(mat3(view))*eye);
    vec3 r=reflect(v,n);
    float sky=texture(sunrise,.5+.435*r.xy).g;
    vec2 inv=vec2(dot(pt,vec3(.092,0.,.093)),pt.y*.15);
    float hatch=texture(engraving,inv).r;
    vec4 dr=texture(ornament,uv);
    float l=clamp(dot(n,normalize(vec3(-.382,.629,.526)))*.54+.41+.13*sky+.1*hatch,0.,1.);
    float incidence=abs(dot(n,v));
    float z=-eye.z;
    float phase=pt.z+distanceTravelled;
    float charge=smoothstep(-5.,-1.2,phase)-smoothstep(-1.,2.3,phase);
    float light=smoothstep(.0,.35,charge);
    // Faceted nacre as separately registered stains, not conventional phong shading.
    vec3 dark=mix(ink,wine,.35+.32*sin(.12*pt.z));
    vec3 mid=accent<.5?cobalt:accent<.61?madder:accent<.79?vec3(.15,.47,1.):gold;
    vec3 high=accent<.5?vec3(.59,.61,1.):accent<.65?vec3(1.,.51,.22):snow;
    vec3 pig=mix(dark,mid,smoothstep(.24,.31,l));
    pig=mix(pig,high,smoothstep(.66,.69,l));
    pig=mix(pig,snow,smoothstep(.86,.884,l));
    float shine=pow(max(0.,dot(r,normalize(vec3(.15,.85,-.1)))),12.);
    vec3 col=pig;
    if(id<.5){
        float scale=sin(uv.x*18.85+3.88*sky);
        col=mix(dark,pig,.61+.19*scale+.27*sky);
        col=mix(col,mix(gold,snow,sky),shine);
        col=mix(col,sky>.47?snow:dark,.38*hatch+.24*dr.r);
        if(incidence<.18)col=mix(snow,mid,.3);
    }else if(id<1.5){
        col=mix(ink,dark,.34+hatch*.37);
        if(l>.6)col=mix(col,cobalt,.42*sky);
        if(incidence<.125)col=high;
    }else if(id<2.5){
        col=mix(ink,mix(mid,high,sky),.45+.15*l+.31*dr.r);
        col=mix(col,mix(gold,snow,.85*sky),clamp(.29+light*.88,0.,1.));
        if(l<.14)col*=.42;
    }else if(id<3.5){
        col=mix(ink,high,.07+.19*l+.71*dr.r);
        if(dr.b>.7 && l>.3)col=snow;
        col=mix(col,ink,.49*hatch);
    }else if(id<4.5){
        float slit=sin(uv.x*62.);
        float stamp=texture(city,vec2(uv.x,uv.y)).r;
        col=mix(mix(ink,cobalt,.31*hatch),pig,clamp(.29*l+.77*stamp+.37*sky,0.,1.));
        if(slit>.82 && uv.y<.78)col=ink;
    }else if(id<5.5){
        vec4 pane=texture(city,uv);
        if(pane.a<.47)discard;
        col=mix(ink,high,pane.r);
    }else{
        col=mix(ink,mid,sky);
        col=mix(col,snow,pow(sky,2.));
        col=mix(col,ink,hatch*.19);
        if(uv.x>.988||uv.x<.012||uv.y<.017)col=mix(mid,gold,.45);
    }
    if(id<1. || id>2.5){
        col+=.034*(hatch-.56);
        float etch=sin(8.*gl_FragCoord.x+gl_FragCoord.y*2.);
        col+=.021*etch;
        if(incidence<.045)col=ink;
    }
    float nink=texture(engraving,vec2(uv.x*1.07,uv.y*.81)).r;
    float tooth=sin(gl_FragCoord.x*1.19+gl_FragCoord.y*.5)*sin(gl_FragCoord.y*1.26-gl_FragCoord.x*.53);
    float vcol=dot(col,vec3(.23,.61,.16));
    col=mix(ink,col,.7+.28*smoothstep(.24,.47,vcol));
    col=mix(col,mid,.18*(nink+.39));
    if(vcol<.26 && vcol>.067)col=mix(col,mix(ink,mid,step(.27,tooth)),.45);
    if(nink>.61 && id<1.)col=mix(col,high,.56);
    if(vcol>.38)col=mix(col,snow,.17*smoothstep(.29,.45,tooth));
    if(id<4.5&&abs(phase+7.)<1.4&&l>.19)col=mix(col,mix(gold,snow,step(.45,sky)),.62);
    if(id<4.5&&l<.21)col=mix(col,ink,.4);
    float fog=smoothstep(12.,72.,z);
    col=mix(col,mix(vec3(.52,.27,.92),vec3(1.,.69,.43),smoothstep(0.,22.,pt.y)),fog*.85);
    // The bellows pass through the aperture; distant tracery becomes a flat sky first.
    float hi=smoothstep(.23,.72,vcol);
    float plane=dot(eye,vec3(1.,.48,.08))/max(.15,z);
    float advance=clamp(.25+.42*sin(.1*distanceTravelled),.05,.78);
    vec3 bone=mix(vec3(1.,.85,.47),vec3(1.,.985,.875),smoothstep(.03,.6,vcol));
    vec3 black=mix(vec3(.015,.018,.094),vec3(.16,.052,.34),smoothstep(.11,.47,vcol));
    vec3 sunset=mix(vec3(.85,.0,.164),vec3(1.,.292,.004),smoothstep(.2,.61,vcol));
    float bright=smoothstep(-.1,.13,plane+advance);
#ifdef FROST
    // White hydraulic faces fold into the mint water, then the pink catches fire in depth.
    bone=mix(vec3(.565,.962,.889),vec3(1.,.994,1.),smoothstep(.03,.61,vcol));
    black=mix(vec3(.023,.047,.181),vec3(.089,.261,.735),smoothstep(.11,.48,vcol));
    sunset=mix(vec3(.895,.012,.436),vec3(1.,.383,.667),smoothstep(.2,.61,vcol));
    if(f<3858.) {
        col=mix(black,bone,bright);
        col=mix(col,pig,.24*float(id<1.5));
        if(id>1.5&&id<2.5)col=mix(sunset,snow,hi*.44);
        if(z>18.)col=mix(col,vec3(.127,.663,1.),smoothstep(18.,47.,z));
    }else if(f<3871.){
        col=mix(vcol>.389?snow:ink,sunset,(plane<.02?.0:.84));
        if(id>1.5&&id<2.5)col=gold;
    }else if(f<3884.){
        col=mix(black,bone,step(-.27,plane));
        if(id>2.5)col=mix(col,mix(ink,bone,hi),.28);
        if(id<.5 || (id>1.5&&id<2.5)){
            float flare=smoothstep(.23,.36,sin(.21*pt.z+1.1));
            float key=step(-5.6-(f-3871.)*3.,phase);
            col=mix(mix(ink,cobalt,hi),mix(madder,vec3(1.,.337,.718),hi),key);
            if(id>1.5)col=mix(col,gold,flare);
        }
        if(z>16.)col=mix(col,vec3(.992,.25,.588),smoothstep(16.,35.,z));
    }else if(f<3897.){
        col=mix(mix(vec3(.02,.065,.266),cobalt,hi),vec3(.039,.889,.739),smoothstep(.33,.46,vcol));
        if(id>1.5&&id<2.5)col=vec3(1.,.475,.754);
        if(z>20.)col=mix(col,ink,smoothstep(16.,55.,z));
    }else{
        col=mix(ink,snow,smoothstep(.31,.39,vcol));
        col=mix(col,mix(vec3(.026,.301,.784),gold,.78),step(.16,plane));
        if(z>19.)col=mix(col,vec3(.192,.139,.951),smoothstep(19.,34.,z));
    }
#else
    if(f<3858.) {
        col=mix(black,bone,bright);
        col=mix(col,pig,.22*float(id<1.5));
        if(id>1.5&&id<2.5)col=mix(sunset,snow,hi*.36);
        if(z>18.)col=mix(col,vec3(1.,.211,.022),smoothstep(18.,47.,z));
    }else if(f<3871.){
        vec3 printed=vcol>.389?snow:ink;
        col=mix(printed,sunset,(plane<.02?.0:.83));
        if(id>1.5&&id<2.5)col=gold;
    }else if(f<3884.){
        col=mix(black,bone,step(-.27,plane));
        if(id>2.5)col=mix(col,mix(ink,bone,hi),.28);
        if(id<.5 || (id>1.5&&id<2.5)){
            float flare=smoothstep(.23,.36,sin(.21*pt.z+1.1));
            float key=step(-5.6-(f-3871.)*3.,phase);
            col=mix(mix(ink,cobalt,hi),mix(madder,vec3(1.,.174,.015),hi),key);
            if(id>1.5)col=mix(col,gold,flare);
        }
        if(z>16.)col=mix(col,vec3(1.,.226,.03),smoothstep(16.,35.,z));
    }else if(f<3897.){
        col=mix(mix(vec3(.023,.035,.25),cobalt,hi),vec3(.08,.88,.89),smoothstep(.33,.46,vcol));
        if(id>1.5&&id<2.5)col=vec3(1.,.818,.09);
        if(z>20.)col=mix(col,ink,smoothstep(16.,55.,z));
    }else{
        col=mix(ink,snow,smoothstep(.31,.39,vcol));
        col=mix(col,mix(sunset,gold,.4),step(.16,plane));
        if(z>19.)col=mix(col,vec3(.98,.04,.08),smoothstep(19.,34.,z));
    }
#endif
    frag=vec4(col,1.);
}
