uniform sampler2D Aeolian,Enamel,Vitreum,Nocturne,Terminus,Watershed;
in vec3 worldpt;
in float eye;
in float mark;
uniform vec3 loc,last;
uniform sampler2D Yonder,Shard,Typhoon,Vault;
uniform vec2 load;
uniform int family;
float ridge(float d,float w){
    float a=max(.00048,.57*fwidth(d));
    return ss(w+a,w-a,abs(d));
}
vec3 scheme(float k,vec3 a,vec3 b,vec3 c){
    return mix(mix(a,b,ss(.15,.48,k)),c,ss(.497,.743,k));
}
vec3 silk(vec2 t){return texture(Vitreum,ping(t)).rgb;}
vec3 nerve(vec2 t){return texture(Nocturne,ping(t)).rgb;}
vec3 enamel(vec2 t){return texture(Enamel,ping(t)).rgb;}
const vec3 milk=vec3(1.,.973,.909),sky=vec3(.019,.287,.804),coral=vec3(.996,.178,.336);
const vec3 crayon=vec3(.028,.039,.289),ink=vec3(.006,.013,.127);
vec3 shaft(vec2 t){
    float u=t.x,v=t.y;
    vec2 d=vec2(u-.5,v-.5);
    float w=mark-loc.z;
    float h=load.y;
    vec3 e=silk(vec2(.04+u*1.03,.96-.726*v));
    float g=lum(e);
    float key=ss(.31,.516,g);
    float phase=t.x+.086*t.y;
    float edge=.0;
    vec3 color=vec3(.0);
    if(family==1){
        // Along the underside of the first lunar impression; the grain gets coarser at the lip.
        vec2 r=vec2(.079+.84*v,1.-u);
        vec3 fissure=enamel(r);
        float a=lum(fissure);
        edge=v-.018-.045*(1.-g)-.043*sin(8.*u+v);
        color=mix(silk(vec2(u,.93-.72*v)),fissure,ss(.017,.012,abs(a-.6))+.27*ss(.62,.8,a));
        color=mix(color,china,ss(.121,.36,v)*.37+.27*key);
        color=mix(color,sky,ridge(edge-.084,.005));
    }else if(family==2){
        // A single, long current of chalk. Its plunging tip does not meet the opposite wall.
        vec4 cliff=texture(Aeolian,vec2(1.-u,v));
        if(cliff.a<.37)discard;
        edge=cliff.a*.075;
        color=mix(cliff.rgb,scheme(lum(cliff.rgb),night,sky,china),.39);
    }else if(family==3){
        vec2 e0=vec2(u+.32*v,.926-.87*v-.14*u);
        float j=lum(nerve(e0));
        edge=v-.073-.063*j;
        float chord0=sin(21.*u+13.*v+g);
        vec2 printuv=vec2(.04+.938*u,.92-.88*v);
        color=enamel(printuv);
        color=mix(color,ice,ss(.32,.62,j));
        color=mix(color,coral,ridge(chord0,.034)*ss(.139,.062,v));
        color=mix(color,ice,ridge(edge-.022,.0036));
    }else if(family==4){
        edge=v-.055-.105*sq(sin(5.*u));
        vec3 a=texture(Watershed,ping(vec2(v*.66,u))).rgb;
        float k=lum(a);
        color=scheme(k,sky,vec3(.21,.685,.881),milk);
        color=mix(color,ink,ridge(.18*sin(8.*u)+.32-v,.095)*ss(.72,.24,g));
        color=mix(color,rose,ss(.23,.06,edge)*ridge(g-.427,.127));
    }else if(family==5){
        float r=v+.19*sin(3.*phase)-.23;
        float k=r*8.-floor(3.*u);
        vec2 a=vec2(1.-u,.86-v);
        float s=lum(enamel(a));
        edge=v-.022-.035*step(.27,s)-.055*ss(.22,.4,s);
        float stop=ss(.97,.67,u)*ss(.001,.079,u);
        color=mix(ink,china,ss(.06,.23,r));
        color=mix(color,enamel(a),ss(.08,-.03,k)*.91);
        color=mix(color,ice,ridge(r+.021,.013));
        float stamp=ss(.77,.28,s)*mezz(t*vec2(262.,74.),.41);
        color=mix(color,lapis,stamp*.57*stop);
    }else if(family==6){
        vec3 nightsea=nerve(vec2(.96-.91*u,.31+.76*v));
        float lens=lum(nightsea);
        edge=v-.091+.097*lens;
        vec3 a=mix(nightsea,vec3(.137,.66,.939),.47*ss(.067,.17,lens));
        color=mix(a,white,ss(.31,.58,lens)*.81);
        color=mix(color,milk,ridge(edge-.079,.023)*ss(.1,.35,u));
        color=mix(color,ice,ridge(edge-.008,.002));
    }else if(family==7){
        float n=.203-.196*sin(5.*u)+.1*sq(v);
        vec3 c=texture(Terminus,vec2(v,1.-u)).rgb;
        float b=lum(c);
        edge=v-.067+.067*b;
        color=mix(c,scheme(g,crayon,ice,milk),.72*ss(.013,-.073,v-n));
        color=mix(color,coral,ridge(v-n-.03,.0021));
    }else{
        float index=floor((1.-u)*11.);
        float brace=fract((1.-u)*11.);
        float w=.26+.028*index;
        float chord=sin(8.*u+2.*v)*.08;
        edge=v-.109-chord;
        color=mix(lapis,china,ss(w-.001,w+.002,v));
        float fill=.13*ss(.17,.57,v)*mezz(t*vec2(167.,108.),.42);
        color=mix(color,ice,fill+ss(.017,.012,abs(v-w+.029)));
        color=mix(color,crayon,ridge(edge-.042,.0047));
        color=mix(color,mix(rose,china,g),ridge(edge-.012,.011));
        color=mix(color,milk,ss(.06,.0,abs(brace-.72))*ss(.74,.28,v));
    }
    if(edge<.0)discard;
    if(family!=2){
        float caps=ss(.10,.0,u)+ss(.89,1.,u);
        if(v>.99-1.01*caps-.026*g||v<caps*.45)discard;
        color=mix(color,mix(white,rose,h),ridge(edge,.006));
    }
    float slide=.73*worldpt.z+.27*mark-loc.z-17.-.133*loc.z;
    float after=ss(9.,.0,abs(slide+11.*h));
    color+=vec3(.076,.147,.141)*after*(.32+load.x);
    return color;
}
vec3 stamp(vec2 t){
    int node=family-11;
    float seed=float(node);
    float x=t.x-.5,y=t.y;
    vec2 p=t;
    float p0=fract(.147*seed+.17);
    float e=.3+.674*fract(seed*.683);
    vec2 k=vec2((p.x+seed*.13)*.913,.161+.91*y);
    vec3 air=silk(k);
    vec3 bone=enamel(vec2(t.y+.071*seed,.75-x));
    vec3 shadow=nerve(vec2(.79-.59*t.y,.22+1.03*t.x));
    float etch=lum(air);
    float a=lum(bone);
    float b=lum(shadow);
    float border=2.*abs(x);
    float arris=y-.11*x*x-.081*pow(border,3.)-.056*etch;
    float lip=(.159+.17*p0)*ss(.54,.148,abs(x+.23-p0*.46));
    vec3 c=sky;
    if(node==0||node==2){
        float stroke=arris-.042*sin(11.*x+.71);
        float h=etch+.18*b;
        if(stroke<0.||stroke>lip+.27*h)discard;
        c=mix(air,scheme(h,ink,ice,milk),.54+load.y*.3);
        c=mix(c,node==0?rose:white,ridge(stroke-.019,.0036));
    }else if(node==1||node==3){
        vec4 field=texture(Aeolian,vec2(p.x,1.-p.y));
        float band=field.a;
        if(node==3)band*=ss(.28,.17,y+.19*x);
        if(band<.43)discard;
        c=node==1?field.rgb:scheme(lum(field.rgb),ice,lapis,night);
    }else if(node==4||node==5){
        float cut=arris-.053*b;
        float r=abs(x+.263*y-.036);
        float hoof=cut-.27*(1.-ss(.002,.462,r));
        if(cut<.0||hoof>.01+.065*b)discard;
        c=mix(ink,shadow,ss(-.12,-.02,hoof));
        c=mix(c,mix(white,ice,ss(.21,.47,etch)),ss(.34,.61,b));
        c=mix(c,node==4?ice:coral,ridge(cut-.026,.005));
        c=mix(c,china,ridge(hoof+.012,.0017));
    }else if(node<10){
        vec2 cal=vec2(t.x+.122*(seed-6.),1.-t.y);
        if(node%2==0)cal=vec2(1.-t.x,t.y+.18);
        vec3 ch=enamel(cal);
        float hole=lum(ch);
        float cut=y+.091*x;
        float decay=ss(.491,.34,abs(x-.043));
        if(hole<.125||cut<.048+.029*etch||cut>(.097+.22*hole)*decay)discard;
        c=mix(ch,scheme(hole,night,coral,china),.478);
        if(node==8)c=mix(ice,crayon,ss(.16,.54,hole));
        if(node==9)c=mix(blue,china,ss(.32,.56,hole));
    }else if(node<17){
        // The shadows of the engraved soundboard on the far wall. Different ribs have different cuts.
        float lean=x+.18-.071*(seed-10.);
        float hush=ss(-.391,.003,lean)*ss(.41,-.015,lean);
        float cleft=.109*ss(.011,.092,abs(lean-.024));
        float step1=ss(-.13,.13,x);
        float branch=.134*sin(9.*x+2.3*e)+.048*b;
        float channel=arris-.46*abs(branch);
        float length0=.084+.19*hush+.047*ss(-.13,.21,x)+.039*etch;
        float bend=channel-.152*hush-.025*etch;
        if(channel<-.019||channel>length0+.03*step1||border>.966-1.21*y)discard;
        float cut=channel-.045*step1;
        float vein=step(.121+.069*e,cut);
        c=mix(ink,node%2==1?white:sky,vein);
        if(node%3==1)c=scheme(a,ink,coral,china);
        if(node==10||node==15)c=scheme(b,blue,milk,ice);
        if(node==13)c=mix(ice,crayon,ss(.05,.25,etch));
        c=mix(c,china,ridge(channel,.005)+.32*ridge(bend,.003));
        c=mix(c,node%2==0?rose:ice,ridge(channel+.012,.004));
        if(bend>.023&&etch>.72&&node%2==1)discard;
    }else if(node<21){
        vec2 g=rot(-.24+(.41*seed-7.04))*(t-.5)+.5;
        vec3 sky0=texture(Watershed,ping(g)).rgb;
        float h=lum(sky0);
        float height=.31+.57*h;
        float leaf=y-.091-.124*sin(x*7.14)-.17*h;
        if(abs(leaf)>.22*height*ss(.493,.186,abs(x)))discard;
        c=node==19?mix(ice,white,h):sky0;
        c=mix(c,scheme(h,ink,sky,milk),.62);
        c=mix(c,ice,ridge(leaf-.009,.0016));
    }else{
        // Compressed porcelains: broad negative folds become the verticals of the last door.
        float mainCut=.29*pow(1.-abs(x)*1.89,1.71)+.034;
        float corrugate=.022*ss(.4,.78,bone.r)*ss(.42,.1,abs(x));
        float side=abs(x+.36-.031*seed);
        float angle0=.14*(1.-p0)+.11;
        float walk=arris-.148*abs(x+.13)+corrugate;
        if(walk<.0||walk>mainCut||abs(x)>.478-y*.344)discard;
        float k=ss(.081,.078,walk+.044*b);
        c=mix(node%2==0?china:ice,ink,k);
        if(node==21)c=mix(rose,china,ss(.15,.24,etch));
        if(node==23||node==26)c=scheme(lum(bone),ink,rose,white);
        if(node==25||node==27)c=mix(shadow,ice,.62*ss(.05,.47,b));
        if(node==28)c=scheme(lum(air),sky,lapis,ink);
        c=mix(c,ice,ridge(walk-.066,.0073));
        c=mix(c,milk,ridge(walk-.004,.0027));
    }
    return c;
}
vec3 bevel(vec2 t){
    float x=t.x-.5,y=t.y-.5;
    float clip0=ss(.5,.23,abs(x))*ss(.5,.26,abs(y));
    float r=length(t-.5);
    if(family==51||family==52){
        bool light=family==51;
        vec2 view=vec2(light?.407*(1.-t.x):1.-.425*t.x,.499+y*.978);
        vec3 a=texture(Terminus,view).rgb;
        if(lum(a)<.119||abs(y)>.409+.085*lum(a))discard;
        return mix(a,ice,load.y*.172*ss(.197,.075,lum(a)));
    }
    if(family==53||family==54){
        vec3 a=enamel(t);
        if(lum(a)<.137||abs(y)>.468-.61*pow(abs(x),3.)||abs(x)>.497-1.15*y*y)discard;
        if(family==53)return mix(a,scheme(lum(a),ink,rose,milk),.25);
        return mix(lapis,mix(china,ice,a.b),ss(.43,.467,a.r));
    }
    if(family==55){
        vec3 e=silk(t);
        float u=y+.1+.62*x;
        if(u<.03-.075*lum(e)||u>.25+.064*e.r||abs(x)>.46-.78*y*y)discard;
        return mix(e,ice,ridge(u-.054,.0051));
    }
    if(family==56||family==57||family==58){
        vec2 pt=t;
        // The left and right tips are broken off the one central soundboard.
        if(family==56)pt=vec2(.473*t.x,.268+.73*t.y-.14*(1.-t.x));
        if(family==57)pt=vec2(.205+t.x*.55,.112+.814*t.y);
        if(family==58)pt=vec2(.685+.325*t.x,.512*t.y);
        vec4 relief=texture(Shard,pt);
        float fracture=abs(x)+.074*abs(y)+.029*lum(nerve(t));
        if(relief.a<.6||fracture>.491||abs(y)>.49-1.33*pow(x*x,1.41))discard;
        vec3 c=relief.rgb;
        if(family==56)c=mix(c,scheme(lum(c),ink,blue,ice),.815);
        if(family==58)c=mix(c,scheme(lum(c),coral,crayon,china),.633);
        float clearcoat=ridge(x+.23*y+.26-.84*load.y,.021);
        return mix(c,ice,clearcoat*.322);
    }
    if(family==59||family==60||family==61){
        vec2 pos=family==59?vec2(t.x*.78,t.y*.71):family==60?t:vec2(.47+.525*t.x,.27+t.y*.724);
        vec4 force=texture(Typhoon,pos);
        if(force.a<.532||r>.344+.19*force.g||abs(y)>.492)discard;
        if(family==59)return mix(force.rgb,scheme(lum(force.rgb),night,lapis,sky),.77);
        if(family==61)return mix(force.rgb,ink,ss(.95,.43,force.r)*.737);
        return force.rgb;
    }
    vec3 etched=texture(Vault,vec2(t.x,t.y*.439)).rgb;
    float amount=lum(etched);
    float limit=.093+.087*sq(1.-2.*abs(x))+.293*amount;
    float b=y-.28*sq(x);
    if(b<-.14-.085*amount||b>limit||abs(x)>.488-.59*abs(y))discard;
    vec3 a=family==62?scheme(amount,ink,ice,china):scheme(amount,sky,china,milk);
    return mix(a,etched,.436);
}
void main(){
    float z=eye;
    vec3 c;
    if(family==50){
        c=mix(rose,vec3(1.,.82,.765),ss(.079,.0,abs(uv.y-.46)));
    }else if(family>=70)c=striking(uv);
    else if(family>50)c=bevel(uv);
    else if(family<10)c=shaft(uv);
    else c=stamp(uv);
    // Veiling light belongs to the air between the viewer and the actual relief.
    vec2 ray=(worldpt-loc).xy/max(.005,worldpt.z-loc.z);
    vec2 dest=(last-loc).xy/(last.z-loc.z);
    vec2 d=ray-dest;
    float r=length(d*vec2(.90,1.04));
    float life=1.+.00356*loc.z;
    float ridgeAir=family<10?1.42:family>50?1.62:1.04;
    float opening=ss(198.,226.,loc.z)*ss(311.,267.,loc.z);
    float cloud=1.-.29*opening;
    float dist=z/(life*ridgeAir*cloud);
    float class0=family==50?1.:.0;
    float inAir=ss(12.,46.,dist);
    if(family>=70 && family<92){
        float release=family>=90?7.71:11.42;
        inAir=ss(release,release+(family>=90?6.8:8.),mark-f);
        // Silhouettes are occluded by a moving bank rather than uniformly dissolved.
        if(family>=88){
            float wisp=lum(texture(Stratum,ping(uv*vec2(.89,1.31)+vec2(.16,.24))).rgb);
            float ed=family>=90?.482*abs(uv.y-.5):.61*uv.y;
            float height=inAir*2.193-ed-.694*(1.-wisp);
            if(height>.776)discard;
            inAir=.922*ss(.025,.812,height);
        }
    }
    float channel=r+.12*abs(d.x+.28*d.y);
    float squeeze=ss(112.,152.,loc.z)*ss(224.,190.,loc.z);
    float vein=abs(.913*d.x-.57*d.y)+.014*(.45-lum(c))+.023*d.y;
    float slit=vein+.32*abs(.213*d.x+1.32*d.y);
    float mist=ss(.186-.028*squeeze,.058,slit)*ss(8.,28.,z);
    if(family>=51)mist*=.53;
    if(family>=70 && family<92)mist*=ss(4.,16.,mark-f)*.61;
    float fog=1.-(1.-inAir)*(1.-mist);
    if(family==50){
        if(z<.1)discard;
        fog=ss(25.,68.,dist);
        c=mix(c,milk,.32*load.x);
    }
    vec3 beyond=texelFetch(Yonder,ivec2(gl_FragCoord.xy),0).rgb;
    float tooth=ss(.26,.0,lum(c))*.135*ss(7.,.1,dist);
    vec3 plate0=c*(1.-tooth);
    plate0=mix(plate0,mix(blue,white,.13+.76*opening),.321*fog*(1.-class0));
    vec3 air=mix(plate0,beyond,fog);
    if(family!=50){
        float s=mark-loc.z;
        float accent=load.y*ss(3.,21.,s)*ss(78.,23.,s);
        float edgeLight=ss(.14,.017,abs(uv.y-.014-.047*lum(c)));
        air+=vec3(.21,.398,.584)*accent*edgeLight*(1.-fog);
    }
    pixel=vec4(air,1.);
}
