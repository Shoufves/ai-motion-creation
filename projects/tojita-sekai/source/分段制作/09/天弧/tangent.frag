in float zEye;
in float polarity;
uniform sampler2D Corona,Choir,Underside,Lunaria,Flame;
uniform float era,focus;
uniform int mode,n;
vec4 enamel(vec2 q){
    vec2 u=n%2==0?q:vec2(1.-q.x,q.y);
    if(mode==1)return texture(Lid,u);
    if(mode==2)return texture(Corona,u);
    if(mode==3)return texture(Underside,u);
    if(mode==4)return texture(Choir,u);
    if(mode==5)return texture(Lunaria,u);
    if(mode==6)return texture(Flame,u);
    if(mode==7)return texture(Wakes,u);
    if(mode==8)return texture(Spindle,vec2(u.x,u.y*.709+.084));
    if(mode==9)return texture(Sail,vec2(u.x,u.y*.963));
    float x=u.x-.5;
    float y=u.y-.5;
    float factor=float(n);
    vec2 page=vec2(.516+.93*x,.44+.51*y);
    vec3 paper=texture(Stratum,ping(page+vec2(.15*factor,.0))).rgb;
    vec3 b=texture(Perigee,ping(vec2(.238+.16*factor,.33)+rot(.28)*u*.732)).rgb;
    float trace=lum(paper);
    float tip=ss(.497,.20,abs(x));
    float edge=.137*(trace-.44)+.029*sin(x*17.)+.161*sq(x)*cos(factor);
    float border=.23*tip*(.96+.42*lum(b));
    float d=y-edge;
    float a=ss(border+.004,border-.006,abs(d));
    vec3 cut=billow(page,vec2(233.,93.)*page,1.1*trace);
    vec3 shadow=palette(lum(b),night,lapis,vec3(.12,.557,.97),china);
    if(mode==11)cut=shadow;
    float seam=ss(-.058,-.067,d-.29*x);
    if(mode==12){
        cut=mix(cut,night,seam);
        float track=mezz(vec2(x,y)*vec2(291.,82.),.31);
        cut=mix(cut,vec3(.031,.42,.89),.63*track*seam);
        cut=mix(cut,rose,ss(.027,.02,abs(d-.29*x+.173)));
    }
    cut=mix(cut,n%2==0?china:ice,ss(.025,.008,border-abs(d)));
    a=max(a,tip*ss(.012,.0,abs(y-.293*tip-.027*x)));
    return vec4(cut*a,a);
}
void main(){
    vec4 a=enamel(uv);
    if(a.a<.001)discard;
    vec3 col=clamp(a.rgb/max(a.a,.002),0.,1.);
    float y=lum(col);
    float underside=ss(.22,-.1,polarity);
    if(mode>1&&mode<10){
        vec3 wash=palette(y,vec3(.012,.064,.233),vec3(.022,.268,.657),vec3(.234,.86,.949),china);
        vec3 red=palette(y,vec3(.041,.067,.341),vec3(.691,.056,.31),rose,china);
        if(mode==4||mode==8)wash=lineprint(col,.61);
        if(n>=4)wash=mix(wash,red,.72);
        col=mix(col,wash,.52);
        if(mode==3||mode==4||mode==8)col=mix(col,wash,.52);
        col=mix(col,palette(y,night,lapis,vec3(.08,.42,.979),ice),.79*underside);
        col=mix(col,china,.42*ss(.14,.02,abs(polarity)));
    }
    float occlude=ss(.015,.055,zEye)*ss(1.36,.83,era);
    float gate=1.;
    if(mode!=1)gate=ss(.5,.478,abs(uv.x-.5))*ss(.5,.45,abs(uv.y-.5));
    if(mode==8)gate*=ss(.371,.301,uv.y-.5);
    pixel=vec4(col,1.)*(gate*a.a*occlude);
}
