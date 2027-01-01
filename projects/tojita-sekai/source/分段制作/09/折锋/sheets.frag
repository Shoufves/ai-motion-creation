in float eye,mark;
in vec3 worldpt;
uniform vec3 loc,last;
uniform sampler2D Fjords,Seracs,Watershed,Pliocene,Typhoon,Terminus,Rosace,Vitreum,Yonder,Nocturne;
uniform vec2 load;
const vec3 deep=vec3(.011,.057,.201);
const vec3 sun=vec3(1.,.989,.923);
const vec3 indigo=vec3(.022,.172,.58);
void main(){
    float u=uv.x,v=uv.y;
    float first=eye;
    float id=floor(mark+.5);
    if(eye<.11)discard;
    vec3 c=night;
    float frag=scatter(uv*vec2(140.,73.))-.5;
    float fray=.018*frag+.028*(scatter(uv*vec2(34.,23.))-.5);
    float edge=0.;
    if(id<8.){
        float n=floor(id*.5);
        float t=(u-.5)*2.;
        float b=mod(id,2.);
        vec2 q=vec2(u,v);
        float h=.6*cos(.97*n)+.29;
        vec3 cliff=texture(Watershed,ping(vec2(.16+.68*u,.27+.56*v+.22*t+.077*n))).rgb;
        float a=lum(cliff);
        vec3 glass=texture(Vitreum,ping(vec2(.834*u+.373*n,.985*v+.14*t))).rgb;
        if(b<.5){
            vec3 r=texture(Fjords,ping(vec2(.782*u+.05*n,.713-.7*v+.12*t))).rgb;
            float k=lum(r);
            float shore=k+.25*v;
            vec3 icefield=palette(shore,night,indigo,ice,sun);
            c=mix(r,icefield,.42+.3*cos(n*1.5));
            if(n>1.5)c=mix(icefield,cliff,.59);
            c=mix(c,white,penline(shore-.65,.022)*ss(.5,.28,v));
            c=mix(c,rose,penline(v-.048-.047*a,.006));
            edge=.914-.38*abs(t)+.116*(a-.5)+fray-v;
            edge=min(edge,.98-abs(t)-.368*v);
        }else{
            vec2 p=vec2(.04+.342*u+.07*v,.295+.65*(1.-v)+.122*n);
            vec3 walltex=texture(Seracs,ping(p)).rgb;
            float islet=scatter(vec2(198.*u+sin(v*2.)*.32,n));
            float strata=.137*sin(32.*t+n)+.085*cos(61.*t+2.)+islet*.15;
            float stream=.037+.07*scatter(vec2(63.*u,.3*v));
            vec3 shade=mix(deep,indigo,1.0-v*.98);
            c=mix(shade,glass,.48+.1*islet);
            c=mix(c,walltex,ss(.105,.41,lum(walltex))*(.91-.55*v));
            c=mix(c,indigo,.23*mezz(q*vec2(380.,80.),.29));
            c=mix(c,ice,.42*ss(.9,1.,islet)*ss(.76,.16,v));
            c*=.8+.38*(1.-v);
            c=mix(c,sun,ss(stream+.035,stream,v));
            edge=.68+strata+.096*lum(glass)-.29*t*t-v+fray;
            edge=min(edge,.98-abs(t)-.197*v);
        }
        c=mix(c,sun,ss(.052,.011,v));
        c=mix(c,ice,.53*ss(.017,.005,edge));
    }else if(id<10.){
        float a=2.*PI*u;
        float z=id<9.?v:-v;
        float r=.122+z*(z>0.?.54:.067);
        float angle=a+.78*z+.003*(f-10706.);
        vec2 p=vec2(.565,.551)+vec2(.745*r*cos(angle),r*sin(angle));
        vec4 cl=plate(Typhoon,p);
        vec3 sky=imprint(9.*(p-.5));
        float l=cl.a>.1?lum(cl.rgb/cl.a):lum(sky);
        vec3 c0=palette(l,deep,blue,vec3(.47,.8,1.),sun);
        c=mix(c0,cl.rgb,.65*cl.a);
        c=mix(c,sky,.265);
        if(id>8.5){
            vec3 reverse=texture(Nocturne,ping(p*2.6+vec2(.2*v,.4*v))).rgb;
            vec3 inside=texture(Stratum,ping(vec2(.512,.45)+(.37+.24*v)*vec2(cos(a+1.5*v),sin(a+1.5*v)))).rgb;
            float gloss=.42+.41*cos(8.*a-1.862*v+.086*f);
            c=mix(c,mix(reverse,inside,.28+.36*gloss),ss(.0,.52,v));
            c=mix(c,ice,penline(.24-v+.208*l+.064*cos(6.*a),.005)*.34);
            edge=.76-v+.12*sin(4.*a)+.04*sin(11.*a)+fray+.157*l;
        }else{
            edge=min(cl.a-.54+(1.-ss(.21,.405,v)),.76+.127*cos(2.*a)-v+fray);
            c+=.047*load.y*ice;
        }
        c=mix(c,sun,ss(.082,.0,abs(z))*.65);
    }else if(id<12.){
        float k=u*2.-1.;
        float z=worldpt.z;
        float sign0=id>10.5?1.:-1.;
        float bend=2.*fract((z-320.+.26*k*(id>10.5?34.:56.))/51.)-1.;
        float ridge=abs(bend);
        vec2 p=vec2(.214+2.08*(v-.33)+.14*k,.286+2.21*k+.28*v+.074*sin(v*9.));
        vec3 r=texture(Rosace,ping(p)).rgb;
        vec3 g=texture(Fjords,ping(.29+p*1.26)).rgb;
        vec3 t=texture(Terminus,ping(vec2(1.23*v,.513+.63*k))).rgb;
        vec3 sky=imprint((uv-.5)*4.29);
        float w=lum(r);
        float l=lum(g);
        float h=lum(t);
        float decor=ss(.244,.335,w);
        if(id<10.5){
            vec3 wash=texture(Vitreum,ping(p*.76+vec2(.63,.17))).rgb;
            vec3 a=mix(mix(blue,night,.83),mix(wash,mix(china,sky,.19),.56),decor);
            a=mix(a,g,.31+.26*ss(.35,.15,abs(w-.37)));
            vec3 b=mix(sky,r,.22);
            c=mix(a,b,ss(.429,.457,k+.183*v+.181*sin(6.33*v)+.11*l));
            c=mix(c,ice,penline(.481-k+.028*l,.009));
            c=mix(c,rose,penline(.111+k-.15*sin(v*5.)+.077*l,.009)*.77);
            edge=.68-abs(k-.102)+fray+.115*decor+.112*sin(13.*v);
            if(k<-.16&&w<.112&&v>.32)discard;
        }else{
            vec3 reg=palette(l,deep,blue,china,white);
            c=mix(mix(sky,reg,.28),reg,ss(.416,.452,abs(k)+.21*h));
            vec3 split=texture(Watershed,ping(vec2(v*1.78,.387+1.315*k+.431*v))).rgb;
            c=mix(c,split,ss(.65,.0,abs(k-.15))*.737);
            c=mix(c,t,.77*ss(.112,.22,h));
            c=mix(c,rose,.92*penline(k-.265*sin(4.*v)+.055+.03*h,.009));
            edge=min(.72-abs(k)-.078*sin(16.*v)+fray,.832-v+.061*k+.057*l);
            if(h<.082&&abs(k)>.26)discard;
        }
        c*=.76+.193*ss(.01,-.014,bend*sign0)+.085*ridge;
        c=mix(c,china,ss(.04,.012,ridge)*.71);
        edge=min(edge,v-.019-.16*abs(k)*abs(k)-.091*l);
        edge=min(edge,.91-v+fray+.048*sin(k*12.));
    }
    if(edge<.0)discard;
    float mist=ss(59.,149.,eye);
    if(id<7.5)mist=ss(32.,105.,eye);
    if(id>9.5)mist=ss(76.,135.,eye);
    if(id>7.5&&id<9.5)mist=ss(62.,128.,eye);
    vec3 air=texelFetch(Yonder,ivec2(gl_FragCoord.xy),0).rgb;
    if(mist>.994)discard;
    pixel=vec4(mix(c,air,mist),1.);
}
