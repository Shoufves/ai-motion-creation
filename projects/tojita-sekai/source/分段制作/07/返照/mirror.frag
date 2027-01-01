#version 330
in vec2 uv;
out vec4 frag;
uniform float frame;
uniform int kind;
uniform sampler2D sun,palm,bay,clouds,portrait,etch,types,ocean;
const float A=1.77777778;
const float PI=3.14159265;
const vec3 ice=vec3(.87,1.,.993), deep=vec3(.014,.046,.183), rose=vec3(1.,.298,.46);
const vec3 azure=vec3(.11,.78,1.);
const vec2 eye=vec2(.54,.465);
float s(float a,float b){return smoothstep(a,b,frame);}
float lin(float a,float b){return clamp((frame-a)/(b-a),0.,1.);}
float sq(float x){return x*x;}
float outp(float a,float b,float k){return 1.-pow(1.-lin(a,b),k);}
float flash(float t,float t0,float dur){return exp(-max(t-t0,0.)/dur)*smoothstep(t0-.65,t0+.08,t);}
mat2 R(float a){float c=cos(a),d=sin(a);return mat2(c,d,-d,c);}
vec2 xy(vec2 u){return (u-.5)*vec2(A,1.);}
vec2 tex(vec2 p){return p/vec2(A,1.)+.5;}
float box(vec2 p,float w){return smoothstep(0.,w,min(min(p.x,p.y),min(1.-p.x,1.-p.y)));}
float stroke(float d,float thickness){
    float aa=max(fwidth(d)*.56,.00028);
    return 1.-smoothstep(thickness-aa,thickness+aa,abs(d));
}
float star(vec2 p,vec2 size){
    vec2 q=abs(p)/size;
    float v=sqrt(q.x)+sqrt(q.y);
    return 1.-smoothstep(.96,1.05,v);
}
float hash(vec2 p){
    vec3 p3=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));
    p3+=dot(p3,p3.yzx+33.33);
    return fract((p3.x+p3.y)*p3.z);
}
vec4 over(vec4 a,vec4 b){return a+(1.-a.a)*b;}
vec4 cloud(vec2 p,vec2 center,float w,float angle,int part){
    vec2 q=R(angle)*(p-center)/vec2(w,w*.56)+.5;
    float k=box(q,.034);
    if(k<=0.)return vec4(0.);
    vec2 sampleAt=(vec2(part%2,part/2)+q)*.5;
    vec4 ink=texture(clouds,sampleAt);
    ink.rgb=mix(ink.rgb,vec3(.90,.97,1.)*ink.a,.19);
    return ink*k;
}
float grain(vec2 p){return textureLod(etch,fract(p),0.).g-.5;}
float ripple(vec2 q,float r,float a){
    float t=length(q*vec2(.97,1.43))-r;
    return sin(t*142.+a)*exp(-abs(t)*36.);
}
float pressure(){
    float t=frame-8142.85;
    float beat=mod(t+.38,8.780488);
    return exp(-beat*.398)*s(8142.,8143.)*(1.-s(8256.,8274.));
}
vec4 song(vec2 p){
    if(frame>8074.5)return vec4(0.);
    float fade=1.-s(8058.,8072.);
    float shine=s(8011.3,8021.5);
    float drift=s(8014.,8059.);
    p.y-=.018-.012*drift;
    p.y+=.198*s(8053.,8072.);
    p.x*=1.085-.123*drift;
    p=R(.008-.011*drift)*p;
    float k[6]=float[6](8015.,8016.,8018.,8027.,8040.,8052.);
    float xs[6]=float[6](-.451,-.27,-.082,.113,.317,.493);
    float ys[6]=float[6](.014,.015,-.012,.012,-.009,.018);
    float sizes[6]=float[6](.231,.121,.262,.143,.226,.147);
    vec4 outp1=vec4(0.);
    float collapse=s(8050.,8069.);
    for(int i=0;i<6;i++){
        float on=s(k[i]-4.,k[i]+4.5);
        vec2 loc=vec2(xs[i],ys[i]);
        float wiggle=sin(frame*.51+float(i)*1.6)*.0014;
        vec2 q=p-loc+vec2(0.,wiggle-.033*(1.-on));
        q.y+=collapse*collapse*.027*(3.-float(i));
        q.x+=(.045-.015*float(i))*(1.-on);
        q=R((1.-on)*.1)*q;
        vec2 size=sizes[i]*vec2(.97+.08*on,1.03+.13*(1.-on));
        vec2 g=q/size+.5;
        vec2 uv0=vec2(i%3,i/3);
        float m=box(g,.04);
        if(m<=0.)continue;
        vec2 T=(g+uv0)/vec2(3,2);
        float letter=texture(types,T).r;
        float a=smoothstep(-.15,.16,1.39*on-g.y-.14)*m;
        float chrom=texture(types,T+vec2(.0025,.0014)).r;
        float trace=texture(types,T-vec2(.003,.003)).r;
        vec3 ink=mix(vec3(.045,.187,.493),vec3(.003,.031,.17),shine);
        ink=mix(ink,vec3(.14,.49,.84),.34*smoothstep(-.12,.10,q.y));
        outp1=over(vec4(ink,1.)*letter*a,outp1);
        outp1=over(outp1,vec4(azure,1.)*chrom*.62*a);
        outp1=over(outp1,vec4(rose,1.)*trace*.72*a);
    }
    // Two thin folds of the false horizon, parted at the sun.
    float right=outp(8023.,8050.,2.8);
    float w=.05+.737*right;
    float h=.026*sin(p.x*4.3)-.013;
    float line=stroke(p.y-h,.00075)*smoothstep(.55,.59,abs(p.x))*(1.-smoothstep(w-.009,w,abs(p.x)));
    float node=star(vec2(abs(p.x)-w,p.y-h),vec2(.016,.023));
    line+=node;
    line+=stroke(p.y+.138+.012*p.x,.00065)*(1.-smoothstep(.17,.177,abs(p.x+.076)))*s(8020.,8039.);
    line+=star(p+vec2(.076,.137),vec2(.012,.012))*s(8021.,8038.);
    outp1=over(outp1,vec4(.033,.125,.35,1.)*min(1.,line)*.95*shine);
    outp1*=fade*s(8014.,8016.);
    return outp1;
}

// The lens pitches through the horizon, then its aim locks to the island's basin.
vec3 landscape(vec2 p){
    float t=frame-8010.;
    float move=s(8049.,8073.);
    float settle=s(8069.,8108.);
    float roll=sin(t*.12)*.024+sin(t*.37)*.008+sin(t*.67+.8)*.003;
    float flick=(sin(t*.53)+.4*sin(t*.97)+.25*sin(t*.37))*.004;
    float yaw=(-.018*cos(t*.143)+.008*cos(t*.39)+.03*sin(t*.081)+flick);
    float pitch=radians(-32.+120.*move+2.*settle+5.*sin(PI*move));
    pitch+=(1.-settle)*(.031*sin(t*.18)+.013*cos(t*.365)+.0038*sin(t*.83));
    float ease=s(8073.,8178.);
    roll=roll*(1.-settle*.8)-.18*sin(PI*move)+move*(.16-.356*ease+.27*s(8178.,8248.));
    float height=.816+.073*sin(t*.055)*(1.-settle);
    vec2 v=R(roll)*p;
    v.x+=yaw*(1.-settle*.86);
    float sy=sin(pitch),cy=cos(pitch);
    vec3 ray=normalize(vec3(v.x,sy*height+cy*v.y,cy*height-sy*v.y));
    float zen=ray.y;
    float tilt=pitch+radians(32.);
    vec2 skyAt=vec2(v.x,cos(tilt)*v.y+sin(tilt)*height)/max(.35,height*cos(tilt)-sin(tilt)*v.y);
    vec2 st=tex(skyAt*.656);
    vec3 sky=texture(sun,clamp(st,vec2(.002),vec2(.998)),.16).rgb;
    sky=mix(vec3(.863,.953,1.),sky,smoothstep(-.02,.10,1.-st.y));
    vec2 k=skyAt*.656-vec2(.040,-.076);
    float r=length(k);
    sky=pow(sky,vec3(1.32,1.165,.992));
    vec3 glow=vec3(1.,.965,.85);
    float after=1.-s(8016.,8040.);
    float lens=exp(-r*4.2)*(.29+after*2.8);
    sky+=glow*(.28*after+lens);
    sky+=vec3(.11,.06,.015)*exp(-abs(k.y)*410.)*exp(-abs(k.x)*5.);
    sky+=vec3(.07,.03,.08)*exp(-abs(r-.318)*78.)*(.17+.37*after);
    sky=mix(sky,vec3(.972,.989,1.),smoothstep(-.25,.015,zen));
    if(zen<-.27)return sky;
    // Project a painted continent, the basin and four cloud strata onto separate depths.
    float z=max(.025,zen);
    vec2 plane=vec2(ray.x,-ray.z)/z;
    float nest=outp(8062.,8093.,2.32);
    float approach=s(8152.,8192.);
    float dive=s(8192.,8258.);
    float stepper=pressure();
    float cam=.336+.608*nest+.126*settle+.225*approach+.52*dive;
    cam+=.012*stepper+.046*s(8094.,8128.);
    vec2 q=plane*.816/cam;
    q+=vec2(.095*(1.-settle)+.021*sin(.026*t),-.027*cos(.021*t));
    vec2 land=tex(q*.259+.07*vec2(sin(t*.017),0.));
    vec3 far=texture(ocean,1.-abs(1.-mod(land,2.))).rgb;
    vec2 local=tex(q)+vec2(-.012,-.048);
    vec3 plate=texture(bay,local).rgb;
    vec3 map=texture(etch,local).rgb;
    vec2 margin=abs(local-.5)*2.;
    float coast=length(margin*margin)+.074*(map.b-.5)+.026*sin(q.x*16.+q.y*6.);
    float inCity=box(local,.049)*(1.-smoothstep(.65,1.09,coast))*s(8057.,8069.);
    float radius=length(q*vec2(.84,1.53));
    float deepwater=1.-smoothstep(.13,.54,plate.r+.18*plate.g);
    float water=inCity*deepwater;
    float glass=s(8142.,8185.);
    float pulsegrid=sin((q.y+q.x*.55)*145.+t*.064+sin(q.x*57.));
    float spec=texture(etch,tex(q*.91+vec2(.22,.14)+vec2(.0009,-.0011)*t)).b;
    float waves=sin(q.y*234.+q.x*44.+sin(q.x*41.-t*.067)*3.+t*.081);
    vec3 surface=mix(plate,vec3(.017,.041,.161)+plate*.27,.78*glass);
    surface+=vec3(.04,.12,.16)*spec*(.23+.44*glass);
    surface+=azure*.16*smoothstep(.74,.98,pulsegrid*waves)*(.18+.82*spec);
    plate=mix(plate,surface,deepwater);
    float dim=s(8072.,8100.);
    plate*=mix(vec3(1.,1.,1.),vec3(.69,.77,.94),dim);
    plate=mix(plate,vec3(.014,.055,.20)+vec3(.31,.64,1.)*map.r+.15*map.b,
              min(.97,s(8169.,8215.)+.54*flash(frame,8143.,2.))*(1.-deepwater));
    // The breakwater catches the pulse first. Light travels up the roads;
    // successive fronts take opposite routes around the inlet.
    if(frame>8177. && frame<8268.){
        vec2 shore=(local-vec2(.49,.46))*vec2(2.86,3.63);
        float span=length(shore);
        float dist=span+.046*(1.-map.b)+.036*sin(9.*abs(shore.x)+shore.y*3.);
        float front=0.;
        float strands=0.;
        for(int i=0;i<5;i++){
            float u=frame-(8178.+17.560976*float(i));
            float along=mix(shore.y,-shore.y,float(i%2))*.058;
            float v=dist-(.926+u*.026)+along;
            float mask=smoothstep(-1.5,1.2,u)*(1.-smoothstep(13.,23.,u));
            front+=exp(-abs(v)*9.1)*mask;
            strands+=exp(-abs(v+.08)*40.)*mask;
        }
        float bank=smoothstep(.88,1.01,span)*(1.-deepwater);
        float colonnade=.28*plate.b+.54*map.r+.47*map.b;
        vec3 shade=mix(vec3(.055,.6,1.),vec3(1.,.66,.54),s(8201.,8237.));
        plate+=bank*(1.-s(8248.,8266.))*(shade*front*colonnade*1.45+ice*strands*.84*map.r);
    }
    vec3 earth=mix(far,plate,inCity);
    float air=1.-smoothstep(.14,.71,zen);
    earth=mix(earth,vec3(.896,.96,.99),air);
    float fog=1.-s(8067.,8091.);
    earth=mix(earth,vec3(.66,.872,1.),fog*.28);
    float u=t*.0025;
    vec2 field=plane*.815;
    field+=vec2(.012,-.003)*float(t-61.);
    vec4 m1=cloud(field,vec2(-.69,-.59),.96,-.1,2);
    m1=over(cloud(field,vec2(.667,-.39),.69,-.19,0),m1);
    m1=over(cloud(field,vec2(.144,-1.55),1.48,.12,1),m1);
    m1=over(cloud(field,vec2(-.989,.316),1.12,.22,3),m1);
    vec2 fore=plane*.51+vec2((t-69.)*.021,-(t-69.)*.004);
    vec4 m2=cloud(fore,vec2(-.48,-.64),1.72,.16,2);
    m2=over(cloud(fore,vec2(.71,.173),1.12,-.5,1),m2);
    m2=over(cloud(fore,vec2(-.47,-2.26),2.85,.18,3),m2);
    m2=over(cloud(fore,vec2(.50,-1.068),2.4,-.24,0),m2);
    m2=over(cloud(fore,vec2(-.21,-.485),1.47,.32,2),m2);
    m2=over(cloud(fore,vec2(-.55,-.24),1.02,.07,3),m2);
    m2=over(cloud(fore,vec2(.69,-.44),.675,.13,0),m2);
    vec4 cloudLayer=over(m2,m1*.88);
    float clear=(1.-s(8111.,8182.))*(1.-.91*water*s(8065.,8075.))*smoothstep(.10,.26,zen);
    earth=earth*(1.-clear*cloudLayer.a)+cloudLayer.rgb*clear;
    vec3 col=mix(sky,earth,smoothstep(-.032,.116,zen));
    col+=vec3(.17,.146,.072)*exp(-abs(zen)*7.5);
    return col;
}

// A moving ink contour seen only in reflection. The mouth exhales into the water.
vec3 reflection(vec3 body,vec2 p){
    float t=frame-8186.;
    float breath=s(8201.,8218.)*(1.-s(8233.,8252.));
    float sweep=s(8194.,8240.);
    float press=pressure();
    float dive=pow(lin(8243.,8275.),2.1);
    float blink=s(8263.,8272.);
    float clean=s(8267.,8275.);
    float zoom=.906+.119*sweep+3.3*dive+.024*press;
    float findEye=s(8249.,8267.);
    float rot=.126-.17*sweep-.166*findEye;
    vec2 anchor=xy(eye);
    vec2 center=mix(vec2(.002,.00),anchor,findEye);
    vec2 aim=mix(vec2(.49,.565-.014*breath),vec2(.662,.573),findEye);
    vec2 point=R(-rot)*(p-center)/zoom;
    vec2 f=point/vec2(1.5,1.)+aim;
    vec2 drop=vec2(.489,.816);
    vec2 dv=(f-drop)*vec2(1.5,1.);
    float wave=0.;
    float glints=0.;
    for(int i=0;i<3;i++){
        float h=frame-(8212.+float(i)*8.78);
        float r=.001+pow(max(h,0.)*.016,.88);
        float v=smoothstep(0.,5.,h)*(1.-smoothstep(16.,44.,h));
        vec2 at=dv-vec2(.0009*h,.077+h*.004);
        float band=length(at*vec2(1.,3.15))-r+.001*sin(dv.x*128.+h*.34)+.0025*sin(dv.x*45.+dv.y*27.-h*.23);
        wave+=ripple(dv,r,.4)*v;
        float spray=smoothstep(-.42,.7,sin(dv.x*23.+dv.y*44.-h*.086)+.61*sin(dv.x*94.-h*.31));
        glints+=(stroke(band,.0018)+stroke(band-.014,.0012)*.61)*v*spray;
    }
    float air=exp(-abs(f.x-.49)*18.-abs(f.y-.927)*8.);
    float ebb=sin(f.y*176.+sin(f.x*21.-t*.048)+t*.12);
    float shimmer=sin(f.y*83.+f.x*9.+t*.141);
    f.x+=.0026*wave+.00063*shimmer+.00034*ebb;
    f.y+=.0015*wave+.00063*sin(f.x*24.+t*.09);
    float hair=smoothstep(.075,.45,abs(f.x-.5))*(1.-findEye);
    f.x-=hair*(sin(8.*f.y-.08*t+.4)*.014+.009*cos(f.x*23.+t*.06)+.032*breath*sign(f.x-.5));
    f.y+=.02*hair*sin(t*.037+f.x*26.);
    vec2 lids=f+vec2(0.,.007*cos(t*.12)*(1.-findEye)-.013*(1.-s(8185.,8212.)));
    vec3 stroke0=texture(portrait,f).rgb*box(f,.053);
    float lash=texture(portrait,lids).g*box(lids,.013);
    float head=stroke0.r;
    vec2 m=(f-drop)*vec2(1.5,1.);
    m=R(-.091)*m;
    float part=.0004+.0074*breath;
    float k=clamp(1.-sq(m.x/(.036-.004*breath)),0.,1.);
    float mouth=(stroke(m.y+.0038*k-.002+part*k,.0016+.0007*k)+stroke(m.y+.0038*k-.002-part*k,.0018))*smoothstep(0.,.21,k);
    mouth+=.58*stroke(m.y-.011-.012*breath,.00073)*smoothstep(.58,1.,k);
    float light=s(8178.,8202.);
    float arrive=1.-smoothstep(light*1.27-.3,light*1.27+.046,
                    length((f-.5)*vec2(1.1,1.04))+.083*shimmer+.05*wave);
    float surface=texture(bay,tex(p*.611)).g;
    vec3 color=mix(vec3(.012,.061,.204),body,vec3(.54,.62,.79)-.28*sweep);
    color+=vec3(.032,.101,.217)*surface*(.76+.24*shimmer);
    color=mix(body,color,s(8164.,8199.));
    color+=vec3(.32,.80,.94)*glints*.77*(1.-blink);
    color+=vec3(.61,.68,.77)*breath*air*(.39+.1*sin(dv.y*97.-t*.37));
    color+=vec3(.1,.47,.65)*max(0.,wave)*.17;
    float gain=arrive*(1.-blink);
    vec3 ink=mix(ice,vec3(1.,.889,.81),smoothstep(.21,.57,f.y));
    float edge=texture(portrait,f+vec2(.0015,.0012)).r*box(f,.04);
    color+=rose*edge*.58*gain;
    color+=vec3(.11,.57,1.)*stroke0.b*.68*gain;
    color=mix(color,ice,clamp(head*1.32*gain,0.,1.));
    color=mix(color,ink,clamp(mouth*gain,0.,1.));
    color=mix(color,ink,lash*arrive*(1.-s(8266.,8272.)));
    vec2 cut=R(.210)*(p-anchor);
    float d=cut.y+(1.-clean)*sq(cut.x)*1.66/zoom;
    float open=s(8266.,8274.);
    float lens=clamp(1.-sq(cut.x/(.225+1.09*open)),0.,1.);
    float width=(.0019+.0065*zoom*(1.-clean)+.0037*press)*lens;
    float trace=stroke(d,width);
    float grain0=grain(uv);
    vec3 hollow=mix(vec3(.006,.025,.113),vec3(.02,.113,.37),.47+.29*sin(cut.x*7.+t*.031)+.3*grain0);
    hollow+=vec3(.05,.12,.18)*texture(etch,tex(p*.57)).r*abs(cut.y)*.84;
    color=mix(color,hollow,clean*.976);
    float hold=1.-.32*s(8274.,8279.);
    float ray=exp(-abs(d)*91.)*blink*lens;
    color+=mix(azure,rose,step(0.,d))*ray*.7;
    color+=vec3(.20,.59,.78)*exp(-length(cut)*9.)*blink;
    color=mix(color,ice,trace*blink*.98*smoothstep(0.,.21,lens));
    color=mix(color,ice,star(cut,vec2(.034,.069)*hold)*s(8265.,8274.));
    return color;
}

void main(){
    vec2 p=xy(uv);
    vec4 lyrics=(kind==1)?vec4(0.):song(p);
    if(kind==2){frag=vec4(lyrics.rgb/max(.0001,lyrics.a),lyrics.a);return;}
    vec3 c=landscape(p);
    if(frame>8164.)c=reflection(c,p);
    if(frame<8018.){
        vec2 d=(uv-vec2(.5225,.433))*vec2(A,1.);
        float f=max(0.,frame-8009.85);
        float radius=.029+.061*pow(f,2.24);
        vec3 prev=texture(palm,uv).rgb;
        float dist=length(d);
        float light=exp(-dist/(.028+.11*f));
        prev+=vec3(.13,.53,1.)*(1.-exp(-f))*1.23*light;
        prev+=vec3(.24,.50,.98)*exp(-abs(d.y)*57.)*light;
        float core=star(d,vec2(.043,.079)*(1.+f*f*.67));
        float rim=1.-smoothstep((.54+.22*s(8012.,8014.))*radius,radius+.007,dist);
        prev=mix(prev,vec3(1.),max(core,rim));
        c=mix(prev,c,s(8015.1,8019.));
    }
    c=clamp(c,0.,1.);
    c+=.021*(hash(gl_FragCoord.xy+floor(frame*.5))-.5)*(1.-s(8012.,8014.)+s(8015.,8018.));
    frag=vec4(lyrics.rgb+(1.-lyrics.a)*c,1.);
}
