// All planes use the coordinates of the 02 slip. The y=0 reflected ray
// traverses the same clamps and the same local space as the primary ray.
const vec3 ice=vec3(.71,1.,.956), peony=vec3(1.,.156,.449), lapis=vec3(.041,.108,.382);
float deck,stored,hit1,hit2,unlock,rise,thrust,stroke;
vec3 bow,ray;
void mechanism(){
    deck=.89*e(3473.,3540.)+.11*e(3536.,3551.);
    stored=0.;stroke=0.;
    for(int i=0;i<8;i++){
       float n=round(3577.+8.73*float(i));
       stored+=.125*e(n-1.,n+3.);
       stroke=max(stroke,e(n-1.,n+1.)*(1.-e(n+1.,n+8.)));
    }
    hit1=e(3646.,3651.);
    hit2=e(3664.,3669.);
    unlock=e(3692.,3698.);
    rise=e(3699.,3706.);
    thrust=r(3702.,3718.);
    thrust*=thrust;
}
vec3 block(){
    return vec3(-.519-.65*e(3514.,3549.),2.335-.431*e(3494.,3514.)+.335*e(3530.,3551.),-11.32+10.85*deck);
}
vec4 traveller(vec2 d){
    vec2 art=vec2(581.,1501.)+d*1480./1.35;
    float tip=cut(613.,161.,art.x)*cut(620.,330.,art.y);
    art.y+=tip*(32.*sin(art.x*.008+.19*f)+32.*sin(.069*f)+62.*e(3492.,3513.));
    art.x-=tip*(32.+21.*sin(art.x*.009+.133*f));
    art.y-=cut(560.,283.,art.x)*box(art.y,673.,1037.,76.)*(21.+19.*sin(art.x*.009+.158*f));
    return crop(reach,art/vec2(1024.,1536.));
}
void lift(){
    if(f<3471.)return;
    vec3 loc=block();
    float x=loc.x,y=loc.y,z=loc.z;
    float foldIn=e(3545.,3576.);
    float seat=e(3550.,3566.);
    float span=.612-.072*seat;
    // Travelling deck and integral pink shoe. The root remains on the rail until closure.
    if(f<3703.){
        float low=.774+1.021*e(3503.,3472.);
        float push=e(3543.,3554.);
        float stop=y-.21-1.21*e(3699.,3703.);
        if(stop>low){
           section(x-.17,x+.16,low,stop,z-.123,z+.127,3);
           if(push>.0){
              foil(vec2(x-.57,x+.55),vec2(x-.31,x+.34),vec2(low,stop),vec2(z-.329,z-.02),1);
              section(x-.37,x+.37,stop-.14,stop,z-.432,z-.1,2);
           }
        }
    }
    foil(vec2(x-.43,x+.46),vec2(x-span,x+span),vec2(y-.29,y-.076),vec2(z-.514,z+.286),1);
    section(x-span,x+span,y-.08,y,z-.544,z+.312,0);
    section(x-.544,x-.267,y-.145,y-.072,z-.564,z-.513,2);
    float cap=e(3538.,3561.);
    vec3 wall=ho+hullStop*hd;
    if(abs(wall.y-y)<.001){
        vec2 off=wall.xz-loc.xz;
        float d1=length(vec2((abs(off.x)-.126)*1.7,off.y*4.3));
        float foot=1.-cut(.002,.118,d1);
        float penumbra=1.-cut(.07,.52,length(vec2(off.x,off.y*2.4)));
        vec4 castInk=traveller(vec2(-off.x-.67*off.y,-off.y*2.));
        hullColor*=1.-vec3(.69,.58,.31)*max(penumbra*.55+foot*.42,castInk.a);
    }
    vec3 facing=normalize(vec3(-1.,0.,.193));
    vec3 n=cross(facing,vec3(0.,1.,0.));
    float t=dot(loc-ho,n)/dot(hd,n);
    if(t>.01&&t<hullStop&&f<3574.){
        vec3 v=ho+t*hd-loc;
        vec4 g=traveller(vec2(dot(v,facing),-v.y));
        if(g.a>.109){
           float h=cut(.05,1.12,v.y);
           float metalShadow=cut(-.03,.02,v.y+.451*v.x-1.71*(1.-cap));
           vec3 ink=mix(g.rgb,vec3(.07,.107,.264)*g.a,.16*(1.-h)+.24*metalShadow);
           ink*=1.-vec3(.34,.29,.15)*metalShadow;
           g.rgb=ink+vec3(.097,.112,.061)*cut(.64,.87,lum(g.rgb))*(1.-metalShadow);
           hullColor=over(hullColor,g);
           hullStop=t;
        }
    }
    // A fluted ceramic door rises from the carriage, not a change of location.
    if(foldIn<=0.)return;
    float top=y+1.79*foldIn;
    foil(vec2(x-.386,x+.509),vec2(x-.531,x+.358),vec2(y-.17,top),vec2(z+.015,z+.179),3);
    float depth=(z-.462-ho.z)/hd.z;
    if(depth>0.&&depth<hullStop){
        vec2 q=(ho+hd*depth-loc).xy;
        float a=q.x+.125*q.y;
        float w=.539-.062*q.y;
        float edge=q.y+.34*a*a;
        float lip=1.87*foldIn-.143;
        if(edge<lip&&abs(a)<w&&q.y>-.086){
           vec3 pigment=texture(hullMap,vec2(.333+.37*a,.944-.386*q.y)).rgb;
           vec3 flute=texture(hullMap,vec2(.811+.264*a,.922-.43*q.y)).rgb;
           float frame=box(a,-.384,.39,.02);
           vec3 c=mix(lapis+.37*flute,pigment,frame);
           c=mix(c,lapis,band(edge-lip+.055,.044,.006));
           c=mix(c,flute*vec3(.41,.52,.85),box(edge,lip-.52,lip-.128,.005)*frame);
           c=mix(c,ice,band(edge-lip+.24,.013,.005)*frame);
           c=mix(c,peony,.84*box(a,.19,.236,.004));
           c=mix(c,lapis,box(edge,.105,.122,.002));
           c=mix(c,flute,box(a,-.417,-.292,.008)*box(edge,.205,.703,.008));
           c=mix(c,ice,band(edge-(.17+1.13*hit1),.012,.014));
           c*=.78+.22*step(.26,q.y+.813*a);
           hullColor=c;hullStop=depth;
        }
    }
}
vec4 expose(vec4 raw,vec2 local,float layer){
    if(layer>0.||f<3480.)return raw;
    float g=lum(raw.rgb);
    float edge=local.y+.49*local.x;
    float path=e(3482.,3549.)*5.06+stored*3.61;
    float rim=band(edge-path,.011,.19);
    vec3 wall=raw.rgb*(1.-vec3(.29,.184,.075)*box(edge,path-1.49,path-.12,.031));
    wall+=rim*vec3(.16,.21,.24);
    float ready=e(3553.,3578.);
    if(ready>0.){
       float crack=local.x+.31+.046*(local.y-5.);
       float inside=cut(.036,-.024,crack);
       float key=abs(fract((crack-.02)*10.)-.5);
       float lamp=band(edge-path+.33,.39,.47);
       vec3 bars=mix(lapis,vec3(.047,.464,.966),g);
       bars=mix(bars,ice,cut(.592,.92,g+key*.27));
       wall=mix(wall,bars,ready*(1.-inside)*cut(edge-.24,edge+.02,path));
       wall+=vec3(.384,.622,.455)*lamp*ready*(1.-inside)*cut(.44,.931,g)*(.36+.64*stroke);
       float pos=(local.y-6.15)+.4*(local.x+1.68);
       vec2 uv=vec2((local.x+1.756+.008*stored)/3.334+.489,.49-(local.y-6.347)/2.292);
       vec4 body=crop(shoulder,uv);
       vec2 v=vec2(.52+.166*local.x+.09*stored,.6-.37*(local.y-6.08));
       vec4 city=crop(etch,v);
       vec3 ink=mix(vec3(.036,.169,.617),vec3(.458,.938,.955),cut(.15,.89,g));
       ink=mix(ink,vec3(.964,.999,.992),cut(.82,.89,g));
       vec3 cobalt=mix(vec3(.021,.098,.43),vec3(.025,.586,.899),cut(.1,.89,city.r));
       ink=mix(ink,cobalt,city.a*cut(7.0,5.7,local.y)*.73);
       vec3 lit=mix(vec3(.046,.114,.312),ice,cut(.54,.9,body.r));
       if(body.b>.12&&body.b<.59)lit=vec3(.03,.094,.229);
       if(body.b>.59)lit=mix(vec3(.53,.862,1.),vec3(.988,1.,1.),body.b);
       if(body.r>.8&&uv.x<.37)lit=mix(lit,cobalt,.55*city.a);
       float foil=pos-1.549*stored+.747;
       vec3 shadow=mix(vec3(.033,.168,.493),vec3(.079,.547,.971),g);
       if(uv.x<.415)lit=mix(lit,shadow,.39*cut(.05,-.02,foil)*city.a);
       ink=mix(ink,vec3(.961,.997,1.),.52*cut(-.05,.04,foil)*cut(.25,.84,g));
       ink=mix(ink,peony,.86*band(foil,.016,.003)*cut(.53,.31,uv.x));
       ink=mix(ink,lit,cut(.24,.58,body.a));
       vec2 pot=(uv-vec2(.716,.27-.023*stored))*vec2(1.,.686);
       float pin=length(pot);
       float m=.084-.031*stored+.004*stroke;
       float slit=length(pot-vec2(.026*stored+.012,-.019));
       float crown=cut(m+.001,m-.001,pin)*cut(.879*m-.001,.879*m+.001,slit);
       vec3 arc=mix(lapis,peony,.27+.73*cut(-.029,.054,pot.x+pot.y));
       arc=mix(arc,vec3(.98,1.,.99),cut(.001,.094,pot.y+.06*stored)*stroke);
       ink=mix(ink,arc,crown*e(3576.,3589.)*(1.-body.a));
       ink+=vec3(.63,.32,.481)*exp(-pin*25.)*(stored+.27*stroke);
       float caustic=band(length(pot+vec2(.042,.004))-.172+.05*stored,.004,.007);
       ink+=vec3(.051,.162,.114)*caustic*stroke*cut(.91,.65,uv.x)*body.a;
       float front=cut(-.25,-.078,crack)*cut(.95,.71,g);
       float reflect=inside*cut(.041,.31,g)*ready*(1.-front);
       wall=mix(wall,ink,.958*reflect*cut(4.91,5.5,local.y));
       float segment=local.y-7.933+.77*(local.x+.05)+2.781*stored;
       float metal=1.-cut(-.21,.08,-crack);
       wall=mix(wall,peony,metal*box(segment,-.254,-.051,.003)*cut(.31,.71,g));
       wall+=vec3(.11,.58,.47)*metal*band(segment,.042,.13)*stroke;
       if(hit1>.0){
          float spot=length((local-vec2(-1.382,6.39))*vec2(1.01,1.13));
          float r=.038+.52*hit1+.231*hit2+.175*unlock+1.047*rise;
          float lobe=cut(r+.008,r-.005,spot)*cut(r*.721,r*.921,length(local-vec2(-1.124,6.483)));
          vec3 shine=mix(vec3(.013,.221,.997),ice,cut(.05,.84,g));
          wall=mix(wall,shine,hit2*cut(1.82,1.04,spot)*.71);
          wall=mix(wall,vec3(1.,.992,.989),lobe);
          wall+=vec3(.22,.49,.62)*exp(-abs(spot-r)*17.)*(.68+.32*unlock);
          wall=mix(wall,vec3(.944,1.,.993),rise*cut(.31,.88,g)*.97);
          float open=e(3711.,3717.);
          vec2 axis=local-vec2(-1.815,6.466);
          vec2 printPt=turn(1.16*thrust-.446)*axis;
          float notch=length(axis*vec2(.95,.76));
          vec3 bayInk=mix(lapis,vec3(.079,.258,.964),g);
          float scallop=notch+.088*city.r+.115*sin(atan(axis.y,axis.x)*5.)+.042*noise(local*14.);
          bayInk=mix(bayInk,peony,box(scallop,.57,.97,.043)*.93);
          bayInk=mix(bayInk,vec3(.034,.108,.47),cut(.65,.51,scallop));
          vec4 inner=crop(printGirl,.5+printPt*vec2(.832,-.549));
          bayInk=mix(bayInk,vec3(.952,1.,.977),cut(.16,.46,inner.a));
          wall=mix(wall,bayInk,open*inside);
       }
    }
    raw.rgb=wall;
    return raw;
}
void castOff(){
    bow=ho;ray=hd;
    vec2 root=vec2(-1.014,4.819);
    vec2 translate=vec2(-.172*rise-7.588*thrust,-.089*hit1-.081*hit2+.164*unlock+1.117*rise-.39*thrust);
    mat2 inv=turn(-.033*rise-1.16*thrust);
    ho.xy=root+inv*(ho.xy-root-translate);
    hd.xy=inv*hd.xy;
}
// --
 float slack=1.28*unlock;
 section(-2.97-slack*.23,-.93-slack*.23,.901-.237*unlock,1.21-.237*unlock,-1.881,-1.396,2);
 if(f>=3543.){
    float height=.369*e(3543.,3554.)+.18*e(3554.,3577.)-.089*hit1-.081*hit2;
    float top=1.159+height+.252*e(3555.,3569.)-.736*unlock;
    if(top>1.167){
        foil(vec2(-1.925,-.429),vec2(-1.681,-.736),vec2(1.145,top),vec2(-1.22,-.377),1);
        section(-1.693,-.715,top-.11,top,-1.252,-.83,2);
    }
 }
// --
 castOff();
 lift();
// --
 float approach=e(3458.,3517.);
 float rolling=e(3495.,3552.);
 float drop=e(3665.,3696.);
 float eye=e(3694.,3717.);
 float leave=e(3701.,3718.);
 if(f<3537.){
    arc-=.163*approach;
    ctr.x-=152.*approach;
    ctr.y+=18.*approach;
    radius-=2.13*approach;
    lens+=22.*approach;
    y-=.86*approach;
 }else if(f<3577.){
    arc=.187+.06*rolling;
    radius=5.964-.721*e(3537.,3576.);
    ctr=vec2(1131.-61.*rolling,399.);
    y=3.11+.151*e(3545.,3578.);
    lens=1307.;
 }else if(f<3647.){
    arc=.074+.17*stored;
    radius=3.627-.277*stored;
    y=6.344+.054*stored;
    lens=1344.;
    ctr=vec2(1316.+36.*stored,412.);
 }else{
    arc=.275+.032*drop-.105*eye;
    ctr=vec2(922.-33.*drop+90.*leave+762.*thrust,409.+32.*eye+23.*leave);
    radius=15.614-.672*drop+2.67*eye;
    y=4.353+.143*drop+.501*eye;
    lens=1432.;
 }
 x=vec3(cos(arc),0.,-sin(arc));z=vec3(sin(arc),0.,cos(arc));
// --
 ho=bow;hd=ray;
// --
void main(){
    mechanism();
    vec2 p=uv*plate;
    float touchY=801.-615.*604./956.-2.;
    vec2 water=vec2(p.x,p.y-touchY+421.);
    vec2 sky=water;
    sky.x+=24.*e(3450.,3537.)-97.*thrust;
    if(f>=3537.&&f<3577.)sky=vec2(800.,421.)+(sky-vec2(791.,421.))*.823;
    if(f>=3577.&&f<3647.)sky=vec2(800.,421.)+(sky-vec2(776.,421.))*.764;
    vec3 bayLight=seaView(sky);
    if(f>=3665.){
        float h=abs(water.y-419.);
        float ex=cut(3679.,3699.,f)*cut(3717.,3701.,f);
        bayLight=mix(bayLight,mix(lapis,vec3(.176,.526,1.),lum(bayLight)),ex*(.43+.26*cut(14.,334.,h)));
        bayLight+=vec3(.254,.546,.573)*exp(-h/26.)*unlock;
        float counter=e(3711.,3718.);
        bayLight=mix(bayLight,mix(vec3(.027,.074,.29),vec3(.041,.29,.925),cut(.41,.97,lum(bayLight))),.95*counter);
    }
    vec3 c=portScene(water,bayLight);
    float a=texture(typeMap,uv).r*(1.-e(3458.,3481.));
    vec3 txt=mix(c,vec3(11.,30.,93.)/255.,a);
    if(f<3489.){
        float x=399.+512.*e(3457.,3484.);
        float v=p.y-touchY-2.1;
        float n=length(vec2((p.x-x)*.255,v));
        float glow=e(3451.,3458.)*(1.-e(3477.,3489.));
        txt+=vec3(.262,.67,.76)*exp(-n/11.)*glow;
        txt=mix(txt,vec3(.997,1.,.983),glow*exp(-n/39.)*band(v,1.,.916));
    }
    color=vec4(txt+.026*dust(floor(p)+mod(floor(f/3.),31.)),1.);
}
