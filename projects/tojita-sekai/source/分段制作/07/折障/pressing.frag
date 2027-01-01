// Eccentric, elliptic displacement. The picture is engraved on the *same* bent plane as the arch.
uniform sampler2D previous,town,fibre;
uniform vec4 bend;
uniform vec2 focus;
uniform float tmp;
void main(){
    vec2 a=pos()-focus;
    vec2 p=turn(-.1396263)*a;
    float hit=bend.x, recoil=bend.y, closeIt=bend.z,etch=bend.w;
    float rr=length(p*vec2(.72,1.));
    float shift=.52*exp(-5.7*p.x*p.x)*hit-.2*recoil*exp(-3.1*p.x*p.x);
    float y=p.y-shift+.096*p.x*p.x;
    vec2 n=p;
    // Release the displacement before the source runs out; the crest still receives its full impulse.
    float margin=shift>0.?st.y:1.-st.y;
    n.y-=shift*exp(-.67*y*y)*smoothstep(.0,.33,margin);
    float shaft=abs(y);
    vec2 loc=turn(.1396263)*n+focus;
    vec2 addr=vec2(.5)+vec2(.5,-.5)*loc/A;
    vec3 v=texture(previous,addr).rgb;
    vec3 textureA=texture(fibre,st).rgb;
    float track=abs(y)*.71-.02*hit;
    if(track>.83)track=.83+.168*(1.-exp(-5.95238*(track-.83)));
    float w=texture(town,vec2(.54+.19*p.x,track)).g;
    float k=textureA.g;
    vec3 c=mix(v,mix(ink,royal,.46*w+.11*k),tmp);
    c=mix(c,skyTone(.11+.77*w+.09*k),etch*.62);
    float slit=.009+hit*.025+.073*recoil+.28*closeIt;
    float d=shaft-slit;
    c=mix(c,mix(royal,ink,k),1.-smoothstep(.0,.004,d));
    if(d<0.){
        float t=abs(y)/slit;
        c=mix(ink,mint,.29*w+.05*k);
        if(t>.72)c=skyTone(.37*w+.09*k);
        if(abs(t-.76)<.021)c=mint;
    }
    c=mix(c,rose,line(d-.035,.006+.013*recoil));
    c=mix(c,ivory,line(d,.006+.008*hit));
    c=mix(c,aqua,line(d-.104,.0018)*smoothstep(.0,.7,recoil));
    float wave=length(p*vec2(.56,1.38))-hit*2.;
    float swell=smoothstep(.0,.28,hit)*(1.-smoothstep(.65,1.,hit))*.81;
    c=mix(c,aqua,line(wave,.013+.026*k)*swell);
    c=mix(c,rose,line(wave-.117,.007)*swell);
    c=mix(c,ivory,pow(max(0.,1.-length(n)*1.75),2.)*hit);
    color=vec4(c,1.);
}
