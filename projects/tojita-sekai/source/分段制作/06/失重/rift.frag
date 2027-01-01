#version 330
//sky05
//paper
in vec2 screen;
uniform sampler2D city,high,mist,lead;
uniform vec4 force,lens,turn;
out vec4 color;
float dome(float x){return .034*x*x-.008;}
void main(){
    float k=lens.w, dark=lens.z, time=force.z, fracture=force.y;
    float night=turn.z;
    vec2 p=rot(-lens.y)*(screen-vec2(-.079,.074+lens.x));
    float y=p.y+dome(p.x);
    float scale=1.+.035*k+.087*ss(6900.,7040.,f);
    float top=ss(-.002,.002,y);
    float dx=force.x*(top-.5)*2.;
    vec2 q=vec2(p.x*scale+dx+time*.083,p.y*.918);
    vec2 pinion=q*vec2(.19,.29)/1.036+vec2(.46,.458);
    vec4 a=texture(filament,pinion),g=texture(paint,pinion*.71);
    vec4 b=texture(foil,pinion*vec2(1.64,2.17)+g.gr*.071);
    vec3 paper=lightroom(pinion*2.63);
    float l=.39*a.r+.32*a.a+.26*b.b+.24*a.g;
    float arc=y+dome(q.x)-dome(p.x);
    float lee=k*(1.-turn.x);
    vec2 uv=vec2(.51+.212*q.x,.217-arc*.583+.045*time);
    uv-=vec2(.068+.025*time,.09)*lee;
    vec4 cl=texture(cloud,clamp(uv,vec2(.001),vec2(.999)));
    float edge=ss(.5,.36,abs(uv.x-.5))*ss(1.,.91,uv.y);
    vec3 sky=mix(paper,vec3(.574,.811,.99),ss(.18,.97,p.y)*.67);
    sky+=.035*(b.g-.48);
    vec3 lower=chalk(.22+.64*cl.r+.072*l);
    lower=mix(lower,milk,ss(.4,.83,cl.g));
    sky=mix(sky,lower,ss(-.071,-.52,arc)*cl.a*edge);
    float gap=abs(y);
    float haze=ss(.54,.0,gap)*(.24+.38*g.r+.46*a.b);
    sky=mix(sky,vec3(.107,.476,.946),haze*.54);
    sky=mix(sky,blue,.62*exp(-36.*gap));
    sky+=vec3(.14,.16,.18)*exp(-6.*length(p*vec2(.64,1.32)));
    // Top and bottom are separate skins of the earlier sky, moving opposite ways.
    vec4 fine=texture(paint,pinion*3.91);
    vec4 gl=texture(filament,pinion*3.27);
    float stroke=.47*gl.r+.32*fine.g+.21*gl.a;
    vec2 h=vec2(.36+.202*q.x,.05+max(0.,arc)*.81);
    vec4 alt=texture(high,h);
    float height=ss(-.12,.68,y+.104*(a.r-.48));
    vec3 topInk=mix(vec3(.137,.359,.846),vec3(.026,.071,.32),height);
    topInk+=vec3(.035,.14,.206)*(stroke-.45);
    topInk+=mix(vec3(.49,.67,.97),vec3(.76,.95,1.),alt.g)*ss(.13,.9,alt.r)*.46;
    vec3 underInk=mix(vec3(.039,.203,.659),vec3(.468,.719,.978),ss(.0,.85,-y));
    vec3 cumulus=lith(.065+cl.g*.81+.048*stroke,Prussian,azure,fog,milk);
    underInk=mix(underInk,cumulus,ss(-.027,-.298,arc)*edge);
    float lightpos=ss(1.33,.12,abs(q.x-1.13));
    vec3 pigment=mix(underInk,topInk,top);
    float illum=.35*dark*ss(.95,.12,height)+.15*lightpos;
    pigment=mix(pigment,vec3(.83,.919,.998),illum);
    sky=mix(sky,pigment,ss(.0,.83,dark));
    float fall=ss(.87,1.12,uv.y);
    vec4 cc=texture(mist,vec2(.46+.238*q.x+.081*time-.121*lee,-.12-.73*arc+.058*time-.143*lee));
    float mask=cc.a*ss(.18,.66,-y)*ss(1.5,1.,-y);
    sky=mix(sky,mix(vec3(.41,.61,.93),vec3(1.,1.,.985),cc.r),mask*k);
    sky=mix(sky,vec3(.99,.995,1.),.63*fall);
    // The bank falls into the cast shadow of the dome. Preserve the stippled cloud highlights.
    float chord=arc-.134*q.x+.056*(a.b-.53)+.021*(fine.r-.39);
    float umbra=ss(-.02,-.36,chord)*ss(-1.4,-.83,chord);
    vec3 reflected=lith(sky.g*.63+.09*fine.r,vec3(.056,.104,.38),
                        vec3(.104,.282,.624),vec3(.271,.529,.875),pale);
    sky=mix(sky,reflected,lee*.89*umbra);
    // A narrow arc of the painted city appears on the underside of the first broken skin.
    float ripple=ss(6895.,6980.,f);
    float width=fracture*(.006+.033*ss(.0,1.,q.x)+.0037*(fine.g-.5));
    width+=force.w*(.03+.061*ss(-1.2,1.,q.x));
    width*=1.+1.67*turn.x+1.3*turn.w;
    float lowerLip=y+width*(.8+.24*p.x);
    float upperLip=y-width*(.86-.10*p.x);
    float htown=.168+.44*force.w+.62*turn.x;
    float place=.42+(p.x*scale+force.x+time*.083)/(4.8*htown)+.018*time+.046*force.w;
    vec4 town=texture(city,vec2(place,.79+upperLip/htown));
    float valid=ss(0.,.025,place)*ss(1.,.951,place)*ss(.52*htown,.43*htown,-upperLip);
    float opened=ss(-.002,.002,lowerLip)*ss(.002,-.002,upperLip);
    vec3 vault=mix(vec3(.029,.109,.401),vec3(.006,.021,.131),.34+stroke*.38+.25*night);
    float rim=ss(.078,.0,abs(lowerLip)/max(.24,fracture));
    vault+=vec3(.057,.19,.55)*rim;
    vault=mix(vault,vec3(.88,.971,1.),.9*exp(-abs(upperLip)*46.));
    float cityMask=town.a*valid*ss(.1,.9,ripple)*ss(.0,.04,lowerLip);
    vault=mix(vault,mix(vec3(.064,.194,.551),vec3(.792,.942,1.),town.r),cityMask);
    sky=mix(sky,vault,opened);
    if(f<6879.)sky=texture(lead,screen*vec2(.28125,.5)+.5).rgb;
    // A pair of brush-tipped cirrus veils crosses the hairline before it shears.
    float after=1.-ss(6907.,6995.,f);
    if(after>0.){
        float wind=ss(6870.,6878.,f)*after;
        for(int i=0;i<2;i++){
            float n=float(i);
            float signSide=top<.5?-1.:1.;
            float u=p.x*scale+1.55*signSide*force.x-.058*time;
            vec2 where=rot(-.67+1.06*n)*vec2(u+1.01-2.23*n,y-.018*n);
            vec2 local=.5+where*mix(vec2(1.12,2.63),vec2(-1.4,4.24),n);
            vec4 wisp=texture(mist,local);
            float veil=wisp.a*ss(.501,.446,max(abs(local.x-.5),abs(local.y-.5)));
            vec3 inkcloud=mix(vec3(.23,.49,.92),ice,ss(.0,.86,wisp.r));
            sky=mix(sky,inkcloud,veil*wind*(.72-.27*n)*(1.-opened));
        }
    }
    float caustic=ss(.081,0.,abs(lowerLip))*(.46+.4*stroke);
    float mint=ss(.096,.0,abs(upperLip));
    sky+=fracture*vec3(.096,.258,.329)*mint;
    sky+=fracture*vec3(.28,.069,.167)*caustic;
    sky=mix(sky,ice,ss(.006,.0005,abs(upperLip)));
    sky=mix(sky,mix(ice,rose,.45*ss(.19,.54,stroke)*fracture),ss(.005,.0002,abs(lowerLip)));
    // The point is carried by the rift, not by the tracking camera.
    float starx=mix(1.39,1.094,ss(6904.,7049.,f));
    starx=mix(starx,.936-.185*turn.y-1.641*turn.z,turn.x);
    vec2 star=vec2(p.x-starx,lowerLip);
    float reach=ss(6925.,6991.,f)*(.053+.039*ss(7005.,7010.,f));
    float heat=ss(7016.,7023.,f)+.48*ss(7049.8,7053.,f);
    float slice=exp(-abs(star.y)*126.-abs(star.x)*4.);
    sky+=vec3(1.,.85,.49)*slice*reach*4.;
    if(reach>.0)sky=core(star,sky,reach*(1.22+.23*sin(f*.018)),-.096,heat*.37);
    sky+=.026*(fine.a-.44)*k;
    color=vec4(sky,1.);
}
