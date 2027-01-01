uniform sampler2D Names,English,Watershed,Pliocene;
const vec3 frost=vec3(.968,.994,1.),pearl=vec3(1.,.982,.947);
float stepcut(float d,float w){
    float a=max(.00029,.65*fwidth(d));
    return ss(w+a,w-a,abs(d));
}
vec4 block(vec2 p,int i,float centre){
    vec2 t=(p-vec2(centre,150.))/vec2(416.,384.)+.5;
    if(max(abs(t.x-.5),abs(t.y-.5))>.498)return vec4(0.);
    vec2 at=(t+vec2(i%3,i/3))/vec2(3.,2.);
    return textureGrad(Names,at,dFdx(t)/vec2(3.,2.),dFdy(t)/vec2(3.,2.));
}
vec3 paint(vec3 c,vec4 k,float alpha,float intensity,float gesture){
    float n=k.b/max(.005,k.a)*5.1;
    vec3 surface=mix(pearl,frost,ss(.12,.69,n));
    surface=mix(surface,mix(vec3(.32,.58,1.),white,intensity),ss(.53,1.,n));
    surface=mix(surface,mix(rose,white,intensity),ss(1.05,1.72,n));
    surface=mix(surface,mix(ice,white,intensity),ss(2.19,2.95,n));
    surface=mix(surface,frost,ss(3.07,3.91,n));
    return mix(c,mix(surface,vec3(1.),gesture),alpha*k.a);
}
float seed(vec2 p){
    return ss(1.04,.921,sqrt(abs(p.x))+sqrt(abs(p.y)));
}
float pr(float k){
    float t=max(.0,k);
    return floor(t)+1.-pow(1.-fract(t),3.);
}
float answer(float t){
    float k=.0;
    for(int i=0;i<10;i++){
        float a=float[10](11059.,11068.,11072.,11076.,11079.,11082.,11085.,11088.,11090.,11091.)[i];
        k+=ss(a-.61,a+1.91,t);
    }
    return k;
}
vec3 entrance(vec3 c,vec2 p){
    float u=ss(11007.,11023.,f);
    float full=ss(11019.,11044.,f);
    float jp=ss(11039.,11051.,f);
    float last=ss(11058.4,11061.9,f);
    float urge=ss(11059.,11081.,f);
    float kick=answer(f);
    float depart=pow(max(.0,(f-11079.)*.232),3.);
    float cutbeats=.00222*pr(clamp((f-11023.)/2.195,.0,14.));
    float unfurl=ss(11046.,11063.,f);
    float speed=.049+.741*u+.157*full-.087*jp+.042*unfurl+.039*urge+cutbeats+depart;
    vec2 q=(p+vec2(.0,.026*urge+.0018*kick))/speed;
    float side=sign(q.x);
    // Both faces bend in perspective. The inner counters are small, not cropped by a matte.
    float throat=.044+.084*jp+.044*last+.103*urge+.008*kick;
    float edge=.879-.033*jp+.021*last+.028*urge;
    float m=(abs(q.x)-throat)/(edge-throat);
    float h=clamp(m,.0,1.18);
    float gate=ss(11007.,11017.,f);
    float shape=.57+.43*ss(11008.,11036.,f);
    float waist=.177+.041*jp+.019*last+.029*urge;
    float convex=(waist+(.109*h+.484*h*h)*shape)*(1.-.091*jp+.118*unfurl);
    float y=(q.y+(.069*urge+.004*kick)*ss(.91,.02,h))/convex;
    float bend=.037*(1.-h)*side*ss(11014.,11037.,f);
    float t=m+.139*m*(1.-h)+bend*y;
    float cutover=ss(.05,-.05,1.-h-.29*y-1.48*jp+.16);
    float tint=ss(11047.,11077.,f);
    if(m>-.177&&m<1.32&&abs(y)<1.31){
        if(cutover<1.){
            float x=side<0.?mix(578.,3.,t):mix(596.,1126.,t);
            float z=side<0.?mix(176.,132.,ss(.54,1.,h)):mix(144.,150.,h);
            float weight=side<0.?mix(168.,222.,ss(.14,.99,h)):mix(206.,194.,ss(.0,.97,h));
            vec2 uv0=(vec2(x,z+y*weight)+vec2(90.,42.))/vec2(1280.,384.);
            vec4 k=texture(English,uv0);
            float take=side<0.?ss(578.,574.,x):ss(597.,604.,x);
            take*=ss(.44,-.11,abs(y)-.69)*ss(-.03,.005,t);
            float key=ss(-.022,.032,.21+2.1*gate-.33*h-.21*y);
            float pre=ss(.017,.001,abs(y-.53+.158*t));
            c=paint(c,k,(1.-cutover)*take*key,tint,pre);
        }
        if(cutover>.0){
            float x=side<0.?mix(513.,6.,t):mix(484.,961.,t);
            vec2 v=vec2(x,151.+y*247.);
            for(int i=0;i<5;i++){
                if((i<3)!=(side<0.))continue;
                float mid=float[5](112.,310.,439.,607.,829.)[i];
                vec4 k=block(v,i,mid);
                c=paint(c,k,cutover,tint,.25*last);
            }
        }
    }
    if(f>=11058.78){
        float step0=.73+.27*ss(11058.78,11061.35,f);
        float forward=.53+.562*ss(11058.6,11067.,f)+.557*ss(11065.,11081.,f)+.095*kick;
        float passage=1.+.00193*pow(max(.0,f-11078.),4.);
        vec2 place=vec2(-.005,.043*(1.-step0)+.021*urge);
        vec2 point=(p-place)/passage;
        float bend=.21*point.x*point.x;
        vec2 v=vec2(1059.,152.)+vec2(point.x,point.y+bend)*vec2(925.,465.)/forward;
        v.y+=21.*(1.-step0);
        vec4 k=block(v,5,1020.);
        float j=ss(-.023,.045,1.40*step0-.019-(v.x-933.)/288.);
        float glint=stepcut(v.x-942.-232.*fract(.16*kick+.011*(f-11059.)),14.);
        if(f>11061.)c=mix(c,night,k.a*ss(11082.,11068.,f));
        c=paint(c,k,j,ss(11063.,11081.,f),.76*glint);
    }
    return c;
}
// The two paper edges curl in opposite directions. Only white relief is left behind them.
vec3 limitpage(vec3 c,vec2 p){
    float inroll=ss(11083.,11090.,f);
    float blast=ss(11092.5,11103.,f);
    float t=clamp((f-11078.)/23.,.0,1.);
    float d=1.+.37*blast;
    vec2 q=p/d;
    float x=q.x;
    float y=q.y;
    float s=sign(y);
    float side=sign(x);
    float bend=.068+.255*x*x;
    float dist=abs(y)-bend;
    float ink=0.;
    for(int i=0;i<2;i++){
        float j=float(i);
        vec2 g=rot(.17*(j-.4))*vec2(x,y);
        vec2 uv1=vec2(.5+.58*g.x-.24*t*s,.17+.687*abs(g.y)+.056*sin(3.4*g.x+t)+.153*j);
        vec3 stone=texture(Watershed,ping(uv1)).rgb;
        float a=lum(stone);
        float edge=abs(g.y)-.11-.123*sq(g.x)-.077*sin(5.3*g.x+.58*s+2.*t);
        float crest=.28*ss(.022,.66,abs(x))+.045;
        float outline=stepcut(edge+.081*(a-.44),.0023);
        float whitecut=ss(.015,.041,edge)*ss(crest,crest-.024,edge)*ss(.33,.362,a)*ss(.65,.619,a);
        float light=ss(.043,.69,abs(x));
        float texture0=ss(.512,.557,a)*ss(.011,.024,edge)*ss(.137,.009,edge)*ss(.807,.749,a);
        ink=max(ink,(outline+.61*texture0+whitecut)*light);
    }
    float rift=y+.035*side*sqrt(abs(x))+.092*x*x*x;
    float thread=stepcut(rift,.0015+.0026*abs(x));
    float crest=stepcut(dist,.0009)*ss(.012,.36,abs(x));
    float star=seed(q/vec2(.049+.153*blast,.033+.104*blast));
    float line=stepcut(y,.00095)*ss(.69,.0,abs(x));
    ink=max(ink,max(crest,star+.87*line+.83*thread));
    float emerging=ss(.0,.22,1.27*inroll+.42*abs(x)-.456);
    return mix(c,white,clamp(ink*emerging,0.,1.));
}
void main(){
    vec2 p=(uv-.5)*sz;
    vec3 c=voidfield(p,vec3(p,1.));
    c=limitpage(c,p);
    if(f>=11008. && f<11093.)c=entrance(c,p);
    pixel=vec4(c,1.);
}
