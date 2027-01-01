uniform sampler2D Gentian;
vec4 leaflayer(){
    vec2 q=uv-.5;
    float side=float(n);
    if(mode==31){
        vec4 flower=texture(Gentian,uv);
        vec3 g=flower.rgb/max(.001,flower.a);
        float pigment=lum(g);
        vec3 brush=palette(pigment+.117*g.b,vec3(.011,.11,.32),vec3(.006,.26,.72),
                          vec3(.029,.778,.991),vec3(.73,1.,.946));
        brush=mix(brush,mix(g,vec3(.35,.943,.764),.13),ss(.0,.19,g.g-g.r)*ss(.02,-.09,g.b-g.g));
        brush=mix(brush,g,ss(-.02,.01,g.r-g.b)*.91);
        g=mix(brush,g,.47);
        if(n==1)g=mix(g,vec3(.52,.979,.852)*g.b,.33);
        return vec4(g*flower.a,flower.a)*ss(9.,5.31,bend.z);
    }
    if(mode==32){
        // Three different torn edges surround open holes, not a transparent rectangle.
        vec2 cUV=vec2(.03,.23)+uv*vec2(.966,.6)+side*vec2(.1,.13);
        vec3 cloud=texture(Stratum,ping(cUV)).rgb;
        vec3 rise=texture(Fjords,ping(rot(.63)*cUV+vec2(.335,.17))).rgb;
        float b=lum(cloud),a=lum(rise);
        float w=abs(q.y+.16*q.x-.24*q.x*q.x);
        float span=.27+.102*sin(-2.21+q.x*3.)+.205*(a-.38)+.05*b;
        float ink=ss(-.003,.009,span-w);
        ink*=ss(.46,.125,abs(q.x)-.065+.137*(a-.72));
        float tip=q.x+.29*q.y-.13;
        float speed=.038*b+.031*a;
        float abyss=ss(.0,.007,tip-speed)*ss(.238,.232,tip+speed);
        float lay=ss(.661,.65,b)*ss(.49,.48,a)*.94;
        ink*=1.-abyss*ss(.32,.55,b);
        ink*=ss(.486,.443,abs(q.y))*ss(.495,.459,abs(q.x));
        float dotter=mezz(cUV*vec2(173.,83.),.41-.27*a);
        vec3 paint=billow(cUV,cUV*vec2(174.,77.),b*1.19-.086);
        vec3 back=mix(vec3(.02,.098,.37),vec3(.019,.269,.683),.22+.78*dotter);
        paint=mix(paint,back,ss(-.11,.062,tip-.23+q.y+.12*a));
        paint=mix(paint,mix(jade,china,b),ss(.01,.002,abs(tip-.289+.005*a)));
        if(n==1)paint=palette(a-.086*dotter,vec3(.011,.11,.32),lapis,jade,china);
        if(n==2)paint=mix(paint,mix(rose,china,ss(.51,.806,a)),ss(.16,.19,q.y)*ss(.144,.055,q.x));
        return vec4(paint,1.)*ink*(1.-lay)*ss(9.,4.1,bend.z);
    }
    if(mode==33){
        vec2 v=vec2(uv.x,.637+q.y*.564-.117*q.x*q.x);
        vec4 roof=texture(Spindle,v);
        vec3 dye=lineprint(roof.rgb/max(.01,roof.a),.82);
        float bite=abs(q.y-.006-q.x*.023);
        float cut=ss(.242,.231,bite+.076*lum(roof.rgb))+.51*ss(.019,.01,bite-.27);
        float gate=ss(.49,.42,abs(q.x))*ss(.5,.46,abs(q.y))*min(1.,cut);
        return vec4(dye*roof.a,roof.a)*gate*ss(9.3,5.08,bend.z);
    }
    return vec4(0.);
}
vec4 tintplate(vec4 val){
    if(mode==31||mode==32||mode==33)return leaflayer();
    if(val.a<.0005)return val;
    vec3 raw=val.rgb/val.a;
    if(mode==4||mode==8||mode==10||mode==12||mode==25||mode==27){
        float v=mezz(uv*vec2(218,117),.39);
        vec3 dye=lineprint(raw*.97+.071-.067*v,.86);
        if(mode==12)dye=mix(dye,raw,ss(2.3,3.5,bend.z));
        if(mode==25)dye=mix(dye,mix(rose,white,raw.r),ss(.09,.34,raw.r-raw.g));
        return vec4(dye*val.a,val.a);
    }
    if(mode==24||mode==29){
        vec3 dust=texture(Perigee,ping(uv*1.543)).rgb;
        vec3 dish=palette(lum(raw)+.16*(lum(dust)-.48),night,vec3(.025,.207,.653),
                       vec3(.27,.905,.847),china);
        vec3 dye=mix(raw,dish,ss(.04,.37,lum(raw))*.68);
        dye=mix(dye,rose,.46*ss(.18,.42,raw.r-raw.b));
        return vec4(dye*val.a,val.a);
    }
    return val;
}
