// Relief proofs, travelling in the common perspective of the torn paper.
// Screen coordinates are divided by each sheet's instantaneous magnification.
vec4 incision09(vec2 q, float z, vec2 n, int style, float seed, float width) {
    vec2 r=q*z;
    float x=dot(r,vec2(n.y,-n.x)),y=dot(r,n);
    if(y<.049 || y>.98 || abs(x)>1.48)return vec4(0.);
    float bias=.143*(seed-.46);
    float cut=abs(x-bias);
    float face=.134+.173*cut-.124*max(.0,x-.19)+.098*max(.0,-x-.35);
    if(style==1)face=.116+.22*abs(x+.22)-.30*max(.0,x-.15)+.32*max(.0,x-.57);
    if(style==2)face=.087+.069*cut+.229*max(.0,x+.04);
    if(style==3)face=.143+.095*cut+.25*max(.0,-x-.24);
    float skew=.27*(seed-.5);
    float d=y-face-skew*x;
    float tall=(.19+.20*abs(x+.16))*width;
    if(d<-.102||d>tall+.29)return vec4(0.);
    vec2 uv0=vec2(.147+seed*.669+.688*x,.875-1.27*d-.539*x+.128*seed);
    float m=density09(uv0);
    float b=density09(vec2(.673-.428*x-.36*y,.17+1.48*y+.17*seed));
    float relief=.124*(m-.52)+.058*(b-.55);
    float split=d+relief;
    float lip=hard(split)*hard(tall-d+.104*(b-.5));
    float slit=d-.053-.146*x;
    float apex=hard(m-.409)*(1.-hard(m-.817));
    float slope=hard(.438-b);
    float groove=hatch09((y-.26*x)*119.,.103);
    float glint=band09(split,.0,.015);
    float core=0., hole=0., barb=0., shine=0.;
    if(style==0){
        // The first torn surface is a positive peak split into two black forks.
        float cleft=d-.119-.29*abs(x+.103);
        float step0=band09(cleft,-.043,.033);
        core=mix(max(1.-apex,step0),max(apex,.32*groove),hard(-cleft));
        core=max(core,max(glint,hard(.042-d-.283*x)*slope));
        hole=max(band09(slit,.002,.021),step0*hard(.37-b));
        barb=band09(slit,-.056,-.042+.077*x)*hard(x+.074);
        shine=blade((slit+.066)/z,.00124);
    }else if(style==1){
        // An inverted shore: the old city can be seen in the missing emulsion.
        float v=.217+1.71*d-.34*x+.094*seed;
        vec2 port=vec2(.47+x*.69,v);
        float towers=lum(texture(Port,clamp(port,vec2(.001),vec2(.998))).rgb);
        float shore=hard(towers-.11)*band09(v,.012,.976)*band09(port.x,.01,.99);
        float cliff=d-.109-.083*x;
        core=mix(max(1.-apex,hard(.034-split)),max(apex*.97,.49*groove),hard(cliff));
        core=mix(core,hard(towers-.57),shore);
        core=max(core,band09(cliff,-.028,.007));
        hole=max(band09(slit,.031,.058),slope*hard(cliff)*.96);
        barb=band09(d+.147*x,-.037,.007)*hard(-x+.321);
        shine=blade((cliff+.041)/z,.00143);
    }else if(style==2){
        // Reverse print, with a large open gouge across its black body.
        float snow=d+.306*x-.152;
        float foot=band09(snow,-.087,.04);
        core=max(glint,max(max(foot*(1.-.96*apex),.44*groove),apex*hard(d-.11+.069*x)));
        core=max(core,hard(.082-d-.087*x)*max(apex,slope));
        hole=max(band09(snow,.012,.095),band09(slit,-.003,.014));
        barb=band09(d-.086*x,-.063,-.045-.071*x)*hard(.081-x);
        shine=blade((snow-.107)/z,.0019)+blade((snow-.114)/z,.00063);
    }else{
        // Thin offbeats are cleavage lines with a tapering white tip.
        float scarp=d-.07-.264*x;
        core=max(1.-hard(b-.672),band09(scarp,-.019,.028));
        core=mix(core,max(glint,apex+.37*groove),hard(d-.045+.116*x));
        hole=band09(d-.067+.198*x,.0,.081);
        barb=band09(scarp,.004,.009+.081*x)*hard(x-.051);
        shine=blade((scarp-.013)/z,.00098)+blade((scarp+.005)/z,.00179);
    }
    float paper=max(lip*(1.-hole),barb);
    float stroke=clamp(shine+barb,0.,1.);
    float shape=max(paper,stroke)*ss(1.44,.67,abs(x))*ss(.05,.104,y);
    float etch=clamp(max(core,stroke),0.,1.);
    vec3 col=mix(navy09*(.23+.61*slope),paper09,etch);
    return vec4(col,shape);
}

// The latent image has no copy of the background. Only the former slit and
// the printed highlights survive for one or two exposures, spreading outward.
vec3 slip09(vec3 c,vec2 q,float onset,vec2 axis,int style,float seed,float width,float rate){
    float age=f-onset;
    if(age< -4.||age>4.8)return c;
    vec2 n=normalize(axis);
    float z=exp(-rate*age);
    if(dot(q,n)<.002)return c;
    float clear=ss(.018,.085,length(q))*ss(-4.,-1.39,age);
    vec4 v=incision09(q,z,n,style,seed,width);
    for(int j=1;j<=2;j++){
        float time=float(j)*.83;
        vec4 old=incision09(q,z*exp(rate*time),n,style,seed,width);
        float level=(j==1?.268:.079)*ss(-.46,1.02,age)*ss(4.57,3.13,age);
        c=max(c,old.rgb*vec3(.81,.89,1.)*old.a*level*clear);
    }
    return mix(c,v.rgb,clear*v.a);
}
vec3 passage09(vec3 c,vec2 q){
    if(f<10969.){
        c=leaf09(c,q,1);
        c=leaf09(c,q,0);
    }
    if(f>11004.){
        float depth=exp(.77*max(11007.54-f,0.));
        c=leaf09(c,q*depth,5);
    }
    // Reflection of the facing bank. It recedes behind the advancing cuts.
    c=slip09(c,q,11005.75,vec2(.62,-.95),2,.19,1.68,.86);
    c=slip09(c,q,10997.51,vec2(-.25,-1.),2,.62,1.24,.87);
    c=slip09(c,q,10990.61,vec2(.82,-.51),3,.41,.91,.93);
    c=slip09(c,q,10983.48,vec2(.41,.78),1,.43,1.12,.74);
    c=slip09(c,q,10973.39,vec2(.92,-.18),0,.85,.88,.84);
    c=slip09(c,q,10969.68,vec2(-.57,-1.),1,.58,1.18,.86);
    // Farther crests print first. The foremost banks cross them in silhouette.
    c=slip09(c,q,11006.26,vec2(-.17,-1.),3,.72,.74,1.11);
    c=slip09(c,q,11003.56,vec2(-.71,.86),2,.81,1.21,.97);
    c=slip09(c,q,11001.18,vec2(.19,-1.),1,.12,1.45,.92);
    c=slip09(c,q,10998.54,vec2(.94,.36),3,.13,.81,.97);
    c=slip09(c,q,10995.07,vec2(-.91,-.42),0,.73,.70,.98);
    c=slip09(c,q,10992.69,vec2(.31,1.),2,.43,1.35,.83);
    c=slip09(c,q,10988.31,vec2(-.32,-.94),1,.27,.91,.94);
    c=slip09(c,q,10986.24,vec2(.53,.85),3,.87,.74,1.06);
    c=slip09(c,q,10984.07,vec2(-.98,.24),0,.57,1.43,.87);
    c=slip09(c,q,10981.21,vec2(.94,-.37),3,.91,.69,.97);
    c=slip09(c,q,10977.64,vec2(.22,1.),1,.53,.97,.84);
    c=slip09(c,q,10975.06,vec2(-.89,-.46),2,.15,1.38,.78);
    c=slip09(c,q,10971.04,vec2(-.84,.44),3,.69,.72,.91);
    c=slip09(c,q,10966.49,vec2(.79,.62),0,.32,1.5,.78);
    return c;
}
