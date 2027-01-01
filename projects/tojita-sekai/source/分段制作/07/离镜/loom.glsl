// A quill fixed to the underside of the sky. The thick spar is a quay on one
// side and a rack of printing teeth on the other. One end always touches ink.
vec3 river(vec3 base,vec2 q,float flow,float open){
    float x=q.x;
    float h=q.y;
    float z=.32*sq(x)-.031*x;
    float k=h-z;
    float lift=smoothstep(-.16,.58,-x);
    float lint=dust(vec2(.158*x+.34*flow,1.97*k));
    float cloud0=cloud(vec2(.24*x+.49*flow,.79-.61*k));
    float sail=cotton(vec2(.27*x+.27*flow,.68-.76*k));
    float width=(.03+.071*abs(x)+.23*lift)*open;
    float border=abs(k)-width;
    vec3 sea0=print3(.21+.49*cloud0+.39*sail,lead,china,white);
    vec3 under=print3(.27+.59*stone(vec2(.36*x+.13*flow,.57-.54*k)),ink,cobalt,ice);
    vec3 col=mix(base,under,stroke(k,width+.046+.016*lint));
    col=mix(col,vellum,stroke(k,width+.021));
    col=mix(col,sea0,stroke(k,width));
    col=mix(col,mint,stroke(border-.027,.009)*smoothSign(k));
    col=mix(col,mint,stroke(k+.67*width,.009));
    col=mix(col,white,stroke(k,.006));
    return col;
}

// Split jaws around an open negative space. The travelling bolt leaves the
// left face of the lower jaw and drops behind the opposite tooth.
vec3 heddle(vec3 back,vec2 uv,float wind,float aperture){
    float x=uv.x;
    float y=uv.y+.14*uv.x-.11*sq(uv.x);
    float side=sign(y);
    float width=.39+.32*aperture;
    float leaf=abs(y)+abs(x)*.55-width;
    float shoulder=abs(y)-.22*x-.73;
    float edge0=max(abs(x)*.91-1.71,shoulder);
    float brush0=dust(vec2(.26*x,.61*y));
    float hard=stone(vec2(.36*x,.69*y));
    float rolled=texture(kiln,flip(vec2(.53*x-.17*wind,.87-.77*leaf))).r;
    float folded=leaf-.14*brush0;
    float engrave=fract(4.41*x+wind*side);
    vec3 tooth=print3(.12+.41*hard+.45*rolled,ink,cobalt,ice);
    tooth=mix(tooth,lead,smoothSign(folded-.34)*.78);
    tooth=mix(tooth,white,stroke(folded-.18,.057));
    tooth=mix(tooth,ice,stroke(engrave-.36,.061)*stroke(shoulder+.16,.14));
    tooth=mix(tooth,mint,stroke(leaf-.087,.023));
    tooth=mix(tooth,ink,stroke(leaf-.019,.035));
    tooth=mix(tooth,vellum,stroke(edge0+.046,.033));
    float plate0=smoothSign(-edge0)*smoothSign(leaf);
    vec3 col=mix(back,tooth,plate0);
    float horizon=y-.12*x+.056*sq(x);
    vec2 cloth=vec2(x+.84*wind,.53-horizon*2.64);
    float silk=cloud(cloth*.41);
    float brocade=cotton(cloth*.68);
    float ink0=texture(town,flip(cloth*.32+.51)).a;
    float thread=horizon-.13*brush0;
    float last=thread-.056*brocade;
    vec3 spun=print3(.19+.43*silk+.35*brocade+.18*ink0,cobalt,ice,white);
    spun=mix(spun,china,stroke(thread+.09,.023));
    spun=mix(spun,mint,stroke(last-.061,.013));
    float gate=max(smoothSign(-leaf),smoothSign(-x));
    col=mix(col,spun,stroke(last,.12+.17*abs(x))*gate);
    col=mix(col,white,stroke(last,.019+.016*silk)*gate);
    col=mix(col,ink,smoothSign(x)*stroke(leaf+.034,.026)*smoothSign(-edge0));
    return col;
}

vec3 brush(vec3 room,vec2 q,float phase0,float spread,float rotate0,float raised,float iris){
    vec3 col=room;
    float d=q.x;
    float y=q.y;
    float t=sat((d+.26)/1.97);
    float bulge=sin(PI*t);
    float lip=.063+.65*pow(t,.84)+.51*sq(t);
    float ridge=y-lip;
    float width=.19*bulge+.28*sq(bulge)+.19*(1.-t);
    float rail=abs(ridge)-width;
    float edge0=d+.26;
    float shade=dust(vec2(.74*d,.42*y-.11*phase0));
    float panel=texture(kiln,flip(vec2(.57*d-.12*phase0,.99-.61*y))).r;
    float facet=stone(vec2(.88*d+.13*phase0,.83-.55*ridge));
    // Negative chamber inside a long painted hull.
    float inside=length(vec2((d-.926)*1.74,(ridge-.036)*3.03))-.91;
    vec3 underside=print3(.071+.46*panel+.21*facet+.14*shade,ink,lead,china);
    col=mix(col,underside,smoothSign(-rail)*smoothSign(edge0)*smoothSign(1.705-d));
    vec3 relief=print3(.08+.59*panel+.44*facet,ink,china,white);
    col=mix(col,relief,stroke(inside,.18));
    col=mix(col,white,stroke(inside+.075,.042));
    col=mix(col,room,smoothSign(-inside-.14));
    if(d>-.26&&d<1.74){
        float dye=rail-.047*shade;
        col=mix(col,ink,stroke(rail,.039));
        col=mix(col,ice,stroke(dye+.004,.015));
        col=mix(col,ridge>.0?cobalt:mint,stroke(dye+.056,.011));
    }
    // Brassless rake. Each ivory vane grows out of the same three-sided tower
    // that was printed on the harbour, and the root stays below the spine.
    for(int i=0;i<10;i++){
        float j=float(i);
        float u=(j+.46)/10.;
        float fanOpen=sat(3.61*spread-u*2.61);
        float shoulder=.24+1.19*u;
        float arch=.15+.91*u;
        float tilt=(.58+.31*u)+.73*fanOpen+.097*sin(phase0*2.1+j*.91);
        vec2 pt=vec2(shoulder,arch);
        vec2 a=rot(q-pt,tilt);
        float h=(.86+.25*sin(PI*u)-.42*u)*(.33+.79*fanOpen);
        float s=a.x/h;
        float chord=max(.0,1.-s);
        float w=(.051-.023*u)*pow(chord,.49);
        float blade=a.y-.097*s*chord;
        float mask0=stroke(blade,w)*smoothSign(s)*smoothSign(1.-s);
        vec3 face=mix(lead,white,step(.0,blade));
        face=mix(face,(i%6)==2?vermilion:mint,stroke(s-.68,.019));
        face=mix(face,ink,stroke(blade,.003));
        col=mix(col,face,mask0);
        col=mix(col,lead,stroke(blade+.76*w,.0021)*mask0);
        vec2 pin=rot(vec2(d-shoulder,y-arch),-.41+.37*u);
        float fall=-pin.x;
        float reach=.44+.27*raised+.31*bulge-.37*u;
        float bar=pin.y+.11*fall*fall;
        float stop=fall/reach;
        float half0=(.052-.018*u)*(1.-.61*sat(stop));
        float rule=stroke(bar,half0)*smoothSign(stop)*smoothSign(1.-stop);
        vec3 dot0=glaze(bar/half0,.16,((i%3)==0)?china:ice);
        col=mix(col,dot0,rule*.91);
        col=mix(col,white,stroke(bar,.005)*rule);
    }
    float rack=y-.155-.76*(d-.24);
    float hold=smoothSign(d+.28)*smoothSign(1.59-d);
    float dome=.052+.13*bulge;
    vec3 paint=glaze(rack/dome,.24+.23*shade,mint);
    float slot=fract(d*6.2+phase0*.134);
    paint=mix(paint,lead,stroke(slot-.43,.12)*stroke(rack,.081));
    col=mix(col,ink,stroke(rack,dome+.019)*hold);
    col=mix(col,paint,stroke(rack,dome)*hold);
    // The lower rocking blade and a centred hinged roller.
    float root=sat((d+.32)/1.92);
    float heel=y+.069+.38*root*(1.-root)-.71*sq(root)-.17*raised*root;
    float thick=.081+.11*sin(root*PI);
    float guide=smoothSign(d+.32)*smoothSign(1.6-d);
    float teeth=fract(d*19.-.34*phase0);
    vec3 body=print3(.16+.48*facet+.32*shade,ink,lead,ice);
    body=mix(body,ice,stroke(heel-.31*thick,.009));
    body=mix(body,vermilion,stroke(heel+.61*thick,.007));
    body=mix(body,white,stroke(teeth-.39,.08)*stroke(heel,.048));
    col=mix(col,ink,stroke(heel,thick+.021)*guide);
    col=mix(col,body,stroke(heel,thick)*guide);
    // Negative tip above the sky stroke.
    vec2 nib=rot(q-vec2(.13,.112),.81);
    float groove=nib.y-.18*nib.x*nib.x;
    float taper=max(.0,1.-abs(nib.x+.071)/.51);
    vec3 glaze0=glaze(groove/max(.001,.149*taper),.13,ice);
    col=mix(col,glaze0,stroke(groove,.149*taper)*smoothSign(taper-.014));
    vec2 lip0=rot(q,.36)/vec2(.291,.314);
    float hole=abs(lip0.x*.55)+abs(lip0.y+.14*lip0.x-.11*sq(lip0.x));
    col=mix(col,room,smoothSign(.43+.32*iris-hole));
    return heddle(col,lip0,-rotate0-.41,iris);
}
