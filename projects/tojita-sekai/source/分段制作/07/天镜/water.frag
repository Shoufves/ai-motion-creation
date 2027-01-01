uniform sampler2D basin,engraved;
float hump(float a,float b,float c){return s(a,b)*(1.-s(b,c));}
vec3 latitude(vec2 p){
    float t=min(frame,8143.);
    float tilt=s(8048.,8073.);
    float tilt2=s(8051.,8068.);
    float loose=(1.-tilt);
    float lean=-.114*hump(8008.,8018.,8034.)+.081*hump(8019.,8033.,8044.)-.036*hump(8035.,8040.,8053.);
    float shock=.036*hump(8011.,8014.,8017.)-.014*hump(8016.,8019.,8021.)+.022*hump(8022.,8024.,8027.)-.009*hump(8034.,8036.,8039.);
    vec2 p0=R(lean+shock-.105*sin(tilt*PI))*p;
    p0.x+=-.101*hump(8009.,8018.,8037.)+.053*hump(8019.,8033.,8052.)+.46*shock;
    p0.y+=.129*hump(8009.,8016.,8030.)-.08*hump(8016.,8028.,8041.)+.053*hump(8030.,8038.,8055.)+.73*shock;
    float pitch=mix(-.578,PI*.5,.69*tilt+.31*tilt2);
    float sy=sin(pitch),cy=cos(pitch);
    vec3 ray=normalize(vec3(p0.x,sy*.89+cy*p0.y,cy*.89-sy*p0.y));
    float zen=ray.y;
    float theta=pitch+.578;
    float D=.89*cos(theta)-sin(theta)*p0.y;
    vec2 skyAt=vec2(p0.x,cos(theta)*p0.y+sin(theta)*.89)/max(.23,D);
    vec2 st=tex(skyAt*.566);
    vec3 sky=texture(sun,st,.18).rgb;
    float border=box(st,.14);
    sky=mix(vec3(.71,.886,1.),sky,border);
    vec2 k=skyAt*.566-vec2(.028,-.081);
    float r=length(k);
    sky=pow(sky,vec3(1.42,1.24,1.02));
    float after=1.-s(8009.,8022.);
    sky+=vec3(1.,.954,.844)*(.22*after+(.13+after*2.1)*exp(-r*5.));
    sky+=vec3(.14,.099,.02)*exp(-abs(k.y)*434.)*exp(-abs(k.x)*4.6);
    vec4 veil=cloud(skyAt,vec2(.94-.012*(t-8020.),.498),1.44,.02,0);
    sky=sky*(1.-veil.a*.77)+.77*veil.rgb;
    sky=mix(sky,vec3(.963,.984,1.),smoothstep(-.325,.023,zen));
    if(zen<-.26)return sky;
    float weight=outp(8062.,8112.,1.84);
    float radius=.27+.071*weight+.037*s(8082.,8124.);
    vec2 plane=vec2(ray.x,-ray.z)*.89/max(.058,zen);
    float dive=s(8263.,8275.);
    float zoom=1.+pow(dive,2.)*5.4;
    if(frame>8263.)plane=(plane-vec2(.07,-.03)*dive)/(1.+8.*sq(dive))+vec2(.1272,.0478)*dive;
    float angle=-.395*(1.-s(8067.,8141.));
    vec2 q=R(angle)*plane/radius;
    vec2 at=.5+q*(438./2650.);
    float outside=max(abs(at.x-.5),abs(at.y-.5));
    vec2 u=clamp(at,.0008,.9992);
    vec3 land=texture(basin,u,.04).rgb;
    // Broken glaze and distant occlusion are in map space, not screen space.
    vec3 slip=texture(ocean,fract(at+vec2(.01,-.04))).rgb;
    float spec=texture(ocean,fract(.41+.47*q.yx)).g;
    float v=length(q);
    float valley=smoothstep(.9,1.23,q.x)*(1.-smoothstep(.04,.39,abs(q.y+.64*q.x-.72)));
    float shadow=smoothstep(.06,.69,.54-.63*land.r+.27*q.x+.22*q.y);
    vec3 dry=mix(land*vec3(1.085,1.026,.964)+vec3(.021,.036,.04),vec3(.55,.749,.973),.13*shadow+.26*valley);
    dry+=vec3(.077,.079,.08)*(slip.g-.44)*(.75+shadow);
    float key=dot(dry,vec3(.31,.52,.17));
    dry+=vec3(.054,.039,.026)*smoothstep(.51,.93,key);
    dry=mix(dry,vec3(.34,.58,.804),.115*(1.-smoothstep(0.,.4,key)));
    float sunlit=smoothstep(.18,.61,.2+.48*slip.g+.12*q.x-.076*q.y);
    dry=mix(dry*vec3(.676,.78,.928),dry+.017,sunlit*.89);
    // The lock's surface is a separate field; decks and casting piers sit above it.
    float lake=(1.-smoothstep(.99,1.019,v))*(1.-smoothstep(.2,.47,land.r));
    float tide=t-8082.+(frame-t)*.55*(1.-smoothstep(.68,.91,v));
    vec2 pool=q;
    pool.y+=.012*sin(pool.x*16.+tide*.031)*sin(pool.y*9.-tide*.008);
    vec2 b=.5+pool*vec2(.38,.31);
    vec3 stain=texture(ocean,b+vec2(.014,-.004)*sin(.014*tide)).rgb;
    vec3 brush=texture(ocean,.5+R(.83)*pool*.29).rgb;
    float reef=smoothstep(.65,1.04,v+.15*(brush.g-.55)+.05*(spec-.5));
    float light=smoothstep(.24,.89,stain.g*brush.g+.14);
    vec3 sea=mix(vec3(.009,.04,.201),vec3(.028,.155,.413),.45*stain.g+.48*v);
    sea+=vec3(.018,.097,.158)*light*(.44+.48*v);
    sea+=vec3(.045,.383,.411)*reef*(.4+.57*brush.g);
    float foam=smoothstep(.81,.972,stain.r*.7+.3*brush.g);
    sea+=vec3(.37,.49,.48)*foam*reef;
    sea+=vec3(.021,.16,.266)*smoothstep(.948,1.,v+.047*(spec-.54));
    sea+=vec3(.03,.08,.093)*smoothstep(.74,.9,stain.g+brush.r*.26)*reef;
    sea*=1.-.46*s(8096.,8115.)*(1.-s(8165.,8186.))*(1.-smoothstep(.40,.94,abs(q.y)));
    vec3 dest=mix(dry,sea,lake);
    vec3 cull=texture(ocean,.5+.42*sin(.81*plane)).rgb;
    vec2 borderCloud=plane*vec2(1.,.87)+vec2(.003*(t-8071.),-.04);
    vec4 overRoof=over(cloud(borderCloud,vec2(.66,-.54),1.28,.06,2),cloud(borderCloud,vec2(-.75,.56),1.37,-.11,1));
    vec3 remote=mix(vec3(.645,.784,.992),vec3(1.),cull.g)*(.71+.29*slip.g);
    remote=remote*(1.-overRoof.a)+overRoof.rgb;
    dest=mix(dest,remote,max(smoothstep(.451,.499,outside),smoothstep(.348,.399,abs(at.y-.5))));
    float moving=1.-s(8075.,8139.);
    float air=1.-smoothstep(.045,.735,zen);
    dest=mix(dest,vec3(.882,.949,.99),.88*air+.087*(1.-s(8066.,8092.)));
    float td=t-8075.;
    vec2 flow=R(angle*.73)*plane+vec2(.0053,-.0011)*td;
    vec4 c=cloud(flow,vec2(-.767,.26),1.26,-.32,2);
    c=over(cloud(flow,vec2(.91,-.3),1.05,.32,3),c);
    c=over(cloud(flow,vec2(1.112,.21),1.26,-.15,2),c);
    c=over(cloud(flow,vec2(-.183,-1.054),1.65,-.24,1),c);
    c=over(cloud(flow,vec2(-.10,.69),1.45,-.29,0),c);
    vec2 overcast=.69*plane+vec2(.016,-.007)*td;
    vec4 n=cloud(overcast,vec2(-.68,.309),1.665,.32,2);
    n=over(cloud(overcast,vec2(.744,-.49),1.56,.38,1),n);
    n=over(cloud(overcast,vec2(-.39,-.748),2.38,-.16,3),n);
    n=over(cloud(overcast,vec2(-.57,-1.744),3.04,-.39,0),n);
    vec4 mist=over(n*moving,c*(.055+.70*moving));
    vec4 harbor=cloud(plane+vec2(.0037,-.0005)*td,vec2(1.042,-.421),.891,.381,0);
    mist=over(harbor*(.78*moving),mist);
    float gain=(1.-smoothstep(.05,.45,1.09-v))*smoothstep(.051,.32,zen);
    dest=dest*(1.-mist.a*gain)+mist.rgb*gain;
    dest=mix(sky,dest,smoothstep(-.018,.128,zen));
    return dest+.109*exp(-abs(zen)*6.);
}
float ribbon(vec2 p,vec2 a,vec2 b,vec2 c,float w){
    vec2 ab=b-a;
    float t=clamp(dot(p-a,c-a)/dot(c-a,c-a),0.,1.);
    for(int i=0;i<2;i++){
        vec2 q=mix(mix(a,b,t),mix(b,c,t),t);
        vec2 d=mix(ab,c-b,t)*2.;
        t=clamp(t+dot(p-q,d)/max(1.,dot(d,d)),0.,1.);
    }
    vec2 q=mix(mix(a,b,t),mix(b,c,t),t);
    float aa=1.1;
    return 1.-smoothstep(-aa,aa,length(q-p)-w*sqrt(t)*(1.-t)*2.6);
}
vec3 breathe(vec3 body,vec2 p){
    float t=frame-8186.;
    float draw=s(8172.,8199.);
    float inhale=hump(8194.,8208.,8227.);
    float release=s(8217.,8247.);
    float sigh=s(8222.,8232.)*(1.-s(8236.,8258.));
    float ease=s(8197.,8223.);
    float shut=.12*ease+.88*s(8214.,8229.);
    float peel=s(8263.,8275.);
    float cut=s(8268.,8276.);
    float scale=1.+8.*sq(peel);
    vec2 q=((p-vec2(.070,-.03)*peel)/scale+vec2(.1272,.0478)*peel)/.768;
    float rad=length(q);
    if(rad>.495 && peel<.01)return body;
    float inside=1.-smoothstep(.438,.488,rad);
    vec2 wind=q;
    float fine=sin(q.x*19.+t*.087+sin(q.y*22.))*sin(q.y*132.-t*.101);
    float streak=sin(q.y*73.+q.x*4.-t*.127);
    float rough=texture(ocean,vec2(.46,.55)+q*.84+vec2(-.001,.002)*t).g;
    float spec=smoothstep(.32,.76,rough+.17*streak);
    // Horizontal title folds around a second, moving waterline. The relief of
    // the actual serif letters shears into the first locks of the portrait.
    if(frame<8205.){
        float spill=s(8136.,8146.)*(1.-s(8170.,8202.));
        float curl=0.;vec3 glass=vec3(0.);
        for(int j=0;j<4;j++){
            float delay=frame-8138.-float(j)*8.78;
            float d=clamp(delay/31.,0.,1.);
            float open=smoothstep(-1.,3.,delay)*(1.-smoothstep(12.,33.,delay));
            float h=(.084+.302*(1.-pow(1.-d,1.74))-.044*sq(q.x*2.))*(1.-2.*float(j%2));
            float shade=(q.y-h+.029*(rough-.56)+.003*fine)*sign(h);
            vec2 rev=q*vec2(.768,.768);
            rev.x+=.022*d*(.3+fine)+.008*d*streak+.057*d*(rough-.52);
            rev.y=-shade*(1.40-1.1*d)-.033;
            vec2 ad=tex(rev/.622)+vec2(.016,0.);
            float letter=texture(engraved,ad).r*box(ad,.01);
            float shine=exp(-abs(shade)*76.)*(.34+.66*spec);
            float beam=(.52+.83*d)*letter*(.38+.69*spec)+shine;
            beam*=smoothstep(.068,.139,abs(q.y))*(1.-smoothstep(.31,.48,abs(q.x)));
            glass+=mix(vec3(.07,.59,.96),vec3(.65,.96,.96),spec)*open*beam;
            curl+=exp(-abs(shade)*12.)*open*(.58+.41*spec);
        }
        body+=inside*spill*(.72*glass+vec3(.0,.16,.32)*curl);
        wind.y+=.025*spill*(spec-.48)*curl;
    }
    float ring=0.,spark=0.;
    for(int i=0;i<4;i++){
        float lag=frame-8226.-float(i)*4.4;
        float side=i==1 || i==3?-1.:1.;
        float phase=max(0.,lag);
        float reach=.039+.023*phase;
        float along=abs(q.x+.0012*phase*side);
        float ridge=.257+.0117*phase-.111*sq(q.x/max(.01,reach))-.108*side*q.x;
        if(i==2)ridge-=.041+.002*phase;
        float shell=q.y-ridge+.009*fine+.043*(rough-.53);
        float env=smoothstep(0.,5.,lag)*(1.-smoothstep(15.,26.,lag))*(1.-smoothstep(.49*reach,reach,along));
        env*=smoothstep(.054,.156,length((q-vec2(0.,.197))*vec2(1.,1.5)));
        float edge=exp(-abs(shell)*129.);
        ring+=env*sin(148.*shell)*exp(-abs(shell)*41.);
        spark+=env*(stroke(shell,.0017)*spec+.63*edge+.59*stroke(shell+.009,.0009)+.29*stroke(shell-.018,.0014))*(.38+.62*spec);
    }
    float settle=1.-s(8255.,8265.);
    float focus=hump(8179.,8198.,8217.);
    float cheeks=smoothstep(.086,.18,length((q-vec2(0.,.185))*vec2(1.,1.4)));
    wind+=cheeks*settle*(vec2(.026,.014)*ring+vec2(.00048*streak,.00031*fine));
    wind+=vec2(.003,.006)*focus*(rough-.5);
    float nod=17.*release-26.*inhale+10.*hump(8227.,8243.,8262.);
    vec2 px=wind*1275.+vec2(627.,616.-nod);
    px.y+=(release*12.-13.*sigh-11.*inhale)*smoothstep(732.,1060.,px.y);
    px.y+=exp(-sq((px.y-480.)/38.))*ease*6.*(1.-smoothstep(66.,260.,abs(px.x-627.)));
    vec2 edge=px-vec2(627.,635.);
    float free=smoothstep(250.,538.,abs(edge.x));
    float band=sin(edge.y*.011-t*.052+edge.x*.005);
    vec2 hair=px+vec2(free*(band*22.+sign(edge.x)*(sigh*21.+16.*inhale)),free*(9.*sin(.019*px.x-t*.057)+nod-17.*s(8222.,8249.)+24.*hump(8199.,8215.,8230.)));
    float appear=draw*(1.-smoothstep(draw*1.1-.43,draw*1.1+.055,rad+.103*fine));
    vec3 art=texture(portrait,hair/1254.).rgb*box(hair/1254.,.035);
    vec2 neckUV=(px+vec2(0.,nod+11.*inhale-7.*release))/1254.;
    float face=max(art.r,.87*texture(portrait,neckUV).b*box(neckUV,.05));
    vec2 m=px-vec2(627.,897.+4.*sigh-7.*inhale);
    float l=clamp(1.-sq(m.x/(51.-7.*sigh-6.*inhale)),0.,1.);
    float gap=4.*inhale+19.*sigh;
    float philtrum=1.8*exp(-sq(m.x/10.))-.7;
    float lip=m.y+4.1*l-.55*philtrum;
    float mouth=(stroke(lip+l*(gap*.35+1.5),1.67)+stroke(lip-gap*sqrt(l)*.82,1.25)*.85)*smoothstep(.0,.50,l);
    mouth+=.68*stroke(lip-12.-gap*.92-.69*l,1.23)*smoothstep(.58,.96,l);
    mouth+=.44*sigh*exp(-abs(lip+gap*.06)*.17)*l;
    // Temporal canthus -> nose, in matching left and right local frames.
    vec2 eyeP=vec2(627.-abs(px.x-627.),px.y);
    float x=(eyeP.x-298.)/228.;
    float lobe=4.*x*(1.-x);
    float top=mix(637.,651.,x)-38.*lobe+6.*ease;
    float bottom=637.+51.*lobe+7.*x;
    float line=mix(top,637.+38.*lobe+6.*x,shut);
    float aa=clamp(fwidth(px.y)*.55,.53,1.52);
    float fringe=smoothstep(-.1,.17,x)*(1.-smoothstep(.86,1.1,x));
    float y=eyeP.y-line;
    float mark=(1.-smoothstep(-aa,aa,abs(y)-fringe*(5.9-3.4*x)))*fringe;
    float eyelid=mark;
    float corner=637.+ease*6.*(1.-shut);
    float glint=0.;
    if(eyeP.x>204. && eyeP.y>495. && eyeP.y<773.){
        eyelid=max(eyelid,ribbon(eyeP,vec2(241.,corner-5.),vec2(264.,corner+7.-shut*12.),vec2(315.,corner+mix(-10.,10.,shut)),3.3));
        eyelid=max(eyelid,ribbon(eyeP,vec2(264.,corner-16.-shut*7.),vec2(282.,corner-1.),vec2(311.,corner+mix(-8.,10.,shut)),1.96));
        for(int j=0;j<7;j++){
            float u=.036+.089*float(j)+.004*float(j*j);
            float k=4.*u*(1.-u);
            vec2 base=vec2(298.+228.*u,mix(637.+14.*u-38.*k+6.*ease,637.+38.*k+6.*u,shut));
            vec2 len=vec2(-29.+u*23.,mix(-6.,16.,shut))*(1.12-u*.63+.21*sin(float(j)*4.3));
            eyelid=max(eyelid,ribbon(eyeP,base,base+len*.48+vec2(-1.,3.),base+len,2.38-u*1.31));
        }
        eyelid=max(eyelid,stroke(y+18.+lobe*9.,.94)*.68*fringe*(1.-shut));
        eyelid=max(eyelid,stroke(eyeP.y-bottom,.85)*fringe*(1.-shut));
        vec2 a=eyeP-vec2(428.+3.*inhale-4.*ease,640.-8.*inhale+18.*ease);
        float visible=smoothstep(.2,6.,y)*(1.-smoothstep(-1.,1.,eyeP.y-bottom))*(1.-smoothstep(.82,1.,shut))*fringe;
        float iris=length(a);
        eyelid=max(eyelid,stroke(iris-56.,1.68)*visible);
        glint=visible*((1.-ease*.66)*star(a-vec2(19.-5.*ease,-4.),vec2(14.,18.)+vec2(inhale)*7.)+star(a+vec2(16.,-19.),vec2(6.,7.)));
        body+=inside*appear*visible*(.1+.22*max(0.,a.y/51.))*azure*(1.-smoothstep(51.,55.,iris));
    }
    vec3 col=body*mix(vec3(1.),vec3(.66,.63,.77),inside*appear);
    col+=inside*appear*(.19*ring+1.03*spark+art.g*.65)*vec3(.32,.80,1.);
    col+=vec3(.19,.34,.51)*sigh*inside*exp(-abs(q.y-.272)*17.-abs(q.x+.011)*8.)*(.51+.45*spec);
    col=mix(col,ice,clamp(face*1.23*inside*appear,0.,1.));
    col=mix(col,vec3(1.,.862,.806),min(1.,mouth*inside*appear));
    col=mix(col,mix(ice,vec3(1.,.89,.876),shut),clamp((eyelid+glint)*inside*appear,0.,1.));
    vec2 d=R(.202)*(p-vec2(.071,-.032));
    float lift=s(8263.,8276.);
    float u=(1254.-px.x-298.)/228.;
    float rim=(px.y-637.-152.*u*(1.-u)-6.*u)*scale*.768/1275.;
    float seam=mix(rim,d.y,cut);
    float threshold=.049+1.39*pow(lift,3.);
    float arc=1.-smoothstep(.5*threshold,threshold,abs(p.x-mix(.1272,.070,peel)));
    vec3 cobalt=vec3(.014,.04,.150)+.071*texture(ocean,tex(p*.81)).rgb;
    col=mix(col,cobalt,s(8266.,8271.));
    col+=mix(azure,rose,step(0.,seam))*exp(-abs(seam)*86.)*.62*lift*arc;
    col+=vec3(.20,.64,.91)*exp(-length(d)*10.)*lift;
    vec2 glintAt=vec2(p.x-mix(.1272,.070,peel),seam);
    col=mix(col,ice,max(stroke(seam,mix(.006,.00136,cut))*lift*arc,star(glintAt,vec2(.034,.064))*s(8263.,8271.)));
    return col;
}
void main(){
    vec2 p=xy(uv);
    vec4 lyrics=kind==1?vec4(0.):song(p);
    if(kind==2){frag=vec4(lyrics.rgb/max(lyrics.a,.00001),lyrics.a);return;}
    vec3 c;
    if(frame<8010.){
        vec2 d=(uv-vec2(.5225,.433))*vec2(A,1.);
        float dt=frame-8005.;
        float r=.023+.043*pow(dt,2.81);
        c=texture(palm,uv).rgb;
        vec2 n=d/r;
        float v=length(n);
        float score=star(d,vec2(.053,.088)*(1.+dt*dt*3.8));
        c+=vec3(.19,.56,1.)*exp(-v*1.2)*dt;
        c+=vec3(.32,.61,1.)*exp(-abs(n.y)*13.-abs(n.x)*.54)*dt;
        c=mix(c,vec3(1.),max(score*s(8005.,8006.),(1.-smoothstep(.81,1.08,v))*s(8005.,8005.8)));
    }else{
        c=latitude(p);
        if(frame>8135.)c=breathe(c,p);
        c=mix(vec3(1.),c,s(8009.,8017.));
    }
    c=clamp(c,0.,1.)+.014*(hash(gl_FragCoord.xy)-.5);
    frag=vec4(lyrics.rgb+(1.-lyrics.a)*c,1.);
}
