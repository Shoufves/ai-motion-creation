if(mode==266.){
    float range=u-metres;
    float side=seed;
    float level=dye.y;
    if(range< -304.||range>1690.||f>9328.)discard;
    if(f>9119.&&f<9149.)discard;
    float off=smoothstep(725.,1680.,range);
    float fall=1.-smoothstep(.67,.998,abs(v));
    // The incoming caustic sweeps backwards almost three times faster than
    // the body of the paper. Its negative is visible through the cutouts.
    bool after=ix>=11.;
    float rate=(level<.5?1.79:(level<1.5?1.34:.39))*(after?.84:1.);
    float scale=(level<.5?363.:level<1.5?488.:790.)*(after?1.41:1.);
    float advect=(u+metres*rate)/scale+ix*.429;
    float w=advect+.119*sin(6.99*advect+3.*v)+.23*sin(2.054*advect-1.02+.27*v);
    float cut=advect+.067*sin(3.87*advect-2.6*v)+.32*cos(2.69*advect+ix)*v+.21*v*v;
    float arc=v+.25*sin(4.16*cut+ix)+.11*sin(w*2.);
    vec2 local=vec2(fract(cut),v*.59+.5+.129*cos(4.*cut+ix));
    vec3 cloud=texture(etch,tile(vec2(.23*w,.53*v+.47))).rgb;
    vec3 print=texture(feather,tile(vec2(.31*advect,v*.5+.5))).rgb;
    vec3 seedling=texture(samara,vec2(local.x,clamp(local.y,.0,1.))).rgb;
    vec3 leaf=texture(floret,tile(vec2(.31*cut,arc*.35+.51))).rgb;
    float fold=sin(6.283185*cut+.091*cloud.r)*.5+.5;
    float chip=sin(3.14159*cut+.54*v+ix*.17);
    float shade=.39*sin(1.674*advect+ix)+.55;
    float volume=fold+.26*cloud.r-.31*abs(arc)+.09*pat;
    float shape=level<.5?.44:level<1.5?.27:.1;
    float mask=volume-shape+.23*(shade-.45)+.15*seedling.g;
    if(ix>=7.&&ix<=10.)mask+=.29*leaf.r-.16;
    if(ix>10.)mask+=.23*(leaf.g-.41);
    if(mask<.02+off+1.3*(1.-fall))discard;
    float cell=mod(floor(cut+.23)+ix,3.);
    float key=mod(level+step(.0,side)+floor(.5*ix),2.);
    if(ix>=7.&&ix<=10.)key=mod(level+step(.0,side),2.);
    vec3 light=mix(milk,vec3(.54,.74,1.),.12*pat+.18*cloud.g);
    vec3 night=mix(indigo,blue,.02+.22*cloud.b+.15*pat);
    vec3 tint=side>0.?jade:cherry;
    vec3 fore=mix(light,night,key);
    vec3 rear=mix(night,light,key);
    float shadow=smoothstep(.53,.63,cloud.g*.84+.08*pat+arc*.13);
    float ridge=lines(55.*mask+2.*cloud.r,.14);
    float dots=inkdots(vec2(advect*107.,v*177.),.245);
    if(level<.5){
        float plane=step(.683,volume+.19*chip);
        c=mix(fore,print,.065+.14*shadow);
        c=mix(c,rear,(.11*shadow+.17*plane)*(1.-.56*seedling.g));
        c=mix(c,tint,.82*rim(mask-.063,.022));
        c=mix(c,fore,seedling.g*.75);
        c=mix(c,rear,seedling.g*seedling.r*.87);
        c=mix(c,light,rim(mask-.019,.009));
    }else{
        float white=smoothstep(.21,.52,.6*cloud.r+.18*pat+.17*sin(advect*5.+arc));
        c=mix(fore,rear,white*.35);
        c=mix(c,print,.16);
        if(after||ix>6.)c=mix(c,mix(fore,rear,leaf.r),.8*leaf.g);
        c=mix(c,tint,.49*rim(mask-.039,.033));
    }
    c=mix(c,fore,.094*ridge+.093*dots);
    c=mix(c,light,.03*level+.44*off);
}
