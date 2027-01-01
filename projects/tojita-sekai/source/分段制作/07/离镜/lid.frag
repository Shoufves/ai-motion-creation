// The underside of a glass sky. The apex, not the texture, remains registered
// with the following shot. A luminous grain approaches from lower left.
vec3 folded(vec2 p,float speed,float open){
    float x=p.x;
    float y=p.y;
    float a=abs(x);
    float lint=dust(vec2(.151*x-.078*speed,2.9*y));
    float water=sea(vec2(.317*x+.11*speed,.31+.36*y));
    float silk=cloud(vec2(.47+.276*x-.114*speed,.73-.48*y));
    float fog=cotton(vec2(.54+.22*x+.044*speed,.77-.48*y));
    float city=stone(vec2(.65+.23*x+.05*speed,.61-.34*y));
    float up=y+.16*a*a-.01*lint;
    vec3 deep=print3(.071+.43*silk+.22*fog+.15*lint,ink,lead,china);
    vec3 deck=print3(.06+.34*city+.35*water+.23*lint,ink,cobalt,ice);
    float seal=smoothstep(-.63,.47,up);
    vec3 col=mix(deck,deep,seal);
    // Reflected city, engraved upside down into the bulge of the wall.
    vec2 bg=vec2(.471+.314*x-.072*speed,1.-.98*up);
    vec4 inv=texture(town,flip(bg));
    vec3 ridge=print3(.16+.66*inv.r+.17*silk,ink,china,ice);
    col=mix(col,ridge,inv.a*smoothstep(.03,.47,up)*.23);
    float fold=up-.15-.039*x*x;
    float shell=(a+.41)*.19+.11*open;
    float offset=up+shell;
    float arc=.36*x*x-.61*y;
    float strake=fract(arc*7.+.14*speed);
    col=mix(col,ice,.071*stroke(strake-.41,.021)*smoothstep(.2,.9,up));
    col=mix(col,ink,.37*smoothSign(fold)*smoothSign(-fold+.14+shell));
    float glint=pow(max(0.,1.-abs(up-.11)),3.);
    col+=vec3(.035,.061,.124)*glint;
    float chamber=1.-smoothstep(.09,.48,abs(up));
    col=mix(col,ink,.55*chamber);
    float frost=.51*silk+.5*city+.5*lint;
    col=mix(col,print3(frost,lead,cobalt,china),stroke(up-.068,.028+.023*a));
    col=mix(col,ice,stroke(up-.101-.016*a,.0029));
    col=mix(col,china,stroke(up-.124-.036*a,.0014));
    float sand=.017*lint*(.42+a);
    float taper=smoothstep(.24,1.46,a);
    col=mix(col,vermilion,stroke(up-.021+sand,.005+.019*taper)*(.32+.68*step(.0,x)));
    col=mix(col,mint,stroke(up+.016+sand,.007+.014*taper)*(.41+.59*step(x,.0)));
    col=mix(col,white,stroke(up+sand,.008+.006*a));
    col+=vec3(.24,.32,.51)*exp(-22.*abs(up));
    float edge0=offset+.038+.099*silk+.056*lint;
    vec3 cold=print3(.15+.51*silk+.46*water,ink,cobalt,ice);
    col=mix(col,cold,smoothSign(-edge0)*.57);
    col=mix(col,mint,stroke(edge0,.003)*.42);
    col=mix(col,ice,stroke(offset-.041,.0016));
    // At grazing incidence the same sky becomes a blue printed ribbon.
    float near=y+.69+.27*x+.071*x*x-.047*speed;
    vec2 va=flip(vec2(.269*x-.56*speed,.84+near*.6));
    vec4 inked=texture(town,va);
    float gate=inked.a*smoothstep(0.,.145,-near)*smoothstep(-1.,-.9,near)*(1.-smoothstep(-.24,-.08,up));
    col=mix(col,print3(inked.r,ink,lead,china),gate*.68);
    return col;
}
vec3 trill(vec3 base,vec2 q,float roll0){
    if(f<8828.||f>=8844.)return base;
    // Frame-accurate transients in the upper and lower bands of the mix.
    float knots[7]=float[7](8828.05,8832.44,8834.67,8836.48,8839.06,8841.18,8842.99);
    vec3 col=base;
    for(int i=0;i<7;i++){
        float j=float(i);
        float t=knots[i];
        float lag=f-t;
        if(lag<-.36)continue;
        float go=hit(t-.73,1.46);
        float force=.44+.079*j;
        float flare=1.-ease(t+.37,t+3.19);
        float spread=.16+.126*j+.083*flare;
        float squeeze=1.-.87*drive(8844.,4.);
        float side=i%2==0?-1.:1.;
        float wind=.057+.23*spread;
        float x=-q.x;
        float y=q.y+.21*x*spread+.057*sq(x)-side*x*wind*squeeze;
        float extent=1.21*(1.-go)+.021;
        float ray=smoothSign(x-extent);
        float width=(.009+.021*x)*(.44+flare)*force;
        float dry=dust(vec2(x*.54-j*.11,2.14*y));
        float u=y+.091*dry*smoothstep(.0,1.18,x);
        float wave=stroke(u,width)*ray;
        float edge=stroke(u-.044*side*x,width*.37)*ray;
        vec3 shade=i==3?vermilion:(i%2==0?mint:ice);
        vec3 brush=print3(.69+.47*dry,china,shade,white);
        col=mix(col,brush,wave);
        col=mix(col,white,stroke(u,.37*width)*ray);
        col=mix(col,shade,edge);
        col+=vec3(.047,.091,.113)*ray*exp(-23.*abs(y))*flare;
        vec2 tip=vec2(x-extent,y);
        col+=vec3(.26,.43,.61)*exp(-26.*length(tip))*flare;
    }
    return col;
}

void main(){
    float t=phase(8775.,8844.);
    float a=hit(8775.,6.),b=hit(8784.,4.),c=hit(8792.7,4.);
    float d=hit(8799.5,5.),e=hit(8809.9,4.),g=hit(8818.7,4.);
    float h=hit(8827.4,4.),j=hit(8836.1,4.);
    float speed=.23*a+.27*b+.45*c+.19*d+.21*e+.49*g+.61*h+.81*j+1.4*t;
    float open=.41*a+.23*b+.36*c;
    float near=t*t*.51+.17*g+.17*h+.15*j;
    float hold=1.-ease(8826.,8844.);
    vec2 target=vec2(.24888889,.1);
    vec2 centre=target+hold*vec2(.32-.24*a-.45*b+.4*c,.39-.17*a+.11*b-.29*c);
    float tilt=.13962634+hold*(.37-.21*a-.33*b+.24*d);
    vec2 p=rot(pos-centre,tilt);
    float zoom=.57+.21*open+.22*near;
    vec3 col=folded(p/zoom,speed,near);
    float distance0=.014+.87*(1.-t)+.29*(1.-drive(8844.,13.))+.13*hold*(1.-open);
    float roll0=.706+hold*(.09*sin(t*5.)+.32*(1.-d)+.17*open);
    vec2 star=centre-vec2(cos(roll0),sin(roll0))*distance0;
    vec2 v=rot(pos-star,roll0);
    // Offset foreground shelves prevent the approach reading as one flat zoom.
    for(int i=0;i<3;i++){
        float k=float(i);
        float w=phase(8775.+17.*k,8802.+17.*k);
        if(w>=1.||w<=0.)continue;
        vec2 v=rot(p,-.41+.33*k);
        float h=v.y-1.52+3.68*w+.199*sq(v.x);
        float col0=stone(vec2(.37*v.x-.211*speed,.81-.42*h));
        float ink0=cloud(vec2(.21*v.x+.162*speed,.61-.46*h));
        float q=h+.119*(ink0-.46)+.073*dust(vec2(.31*v.x,.74*h));
        vec3 film=print3(.11+.51*col0+.39*ink0,ink,k==1.?cobalt:lead,ice);
        film=mix(film,k==1.?mint:vermilion,stroke(q-.13,.019));
        float gate=stroke(q,.21+.073*abs(v.x))*smoothstep(.023,.42,abs(v.x));
        col=mix(col,film,gate*smoothstep(.13,.41,length(pos-star)));
    }
    float x=max(.0,-v.x);
    float u=v.y-.058*x*x;
    float wind=dust(vec2(.19*x-.52*speed,5.28*u));
    float wave=cloud(vec2(.51*x-.41*speed,.54+u*1.37));
    float width=(.002+.034*x+.019*x*x);
    float part=smoothSign(x-.001);
    float w=u/width;
    float curl=sin(.91*x+.64*speed);
    vec3 plume=print3(.61*wave+.21*wind+.24,lead,china,ice);
    col=mix(col,plume,part*stroke(w+.39*wind,1.61)*.88);
    col=mix(col,vermilion,part*stroke(w-1.45-.49*curl,.154));
    col=mix(col,mint,part*stroke(w+1.18-.54*curl,.14));
    col=mix(col,white,part*stroke(u+.011*x*wind,.003+.009*x));
    col=mix(col,ice,part*stroke(u-.174*x-.07*x*x,.0016)*.66);
    col=mix(col,china,part*stroke(u+.143*x+.15*x*x,.0019));
    col=trill(col,v,roll0);
    col=spark(col,pos-star,.089+.055*(1.-open)+.025*j,.14,1.17);
    finish(col);
}
