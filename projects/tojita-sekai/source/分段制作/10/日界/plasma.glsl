// A single white point cuts through four scales: photosphere, impact, lensing, stellar jet.
// Screen position is expressed in half-widths, y down. The register at y=.45 is the brow.
uniform sampler2D solar,scar,stellar,bn;
uniform vec3 voice;
float go(float a,float b){return unit((f-a)/(b-a));}
float arrive(float a,float b){float t=go(a,b);return 1.-(1.-t)*(1.-t)*(1.-t);}
float slide(float a,float b){return ease(a,b,f);}
float whip(float a,float b){float t=go(a,b);return t*t*t;}
float mark(float a,float decay){return ease(a-.7,a+.15,f)*ease(a+decay,a,f);}
float edge(float d){return ease(-1.16/W,1.16/W,d);}
float slab(float d,float w){return edge(w-abs(d));}
float ridge(float v,float w){return ease(w+.002,w*.48,abs(v));}
float press(float x){return .27*x+.73*ease(.02,.49,x);}
float steps(float x){return floor(x)+press(fract(x));}
const float beat=1800./205.;
float sub(){return (f-11093.17)/beat;}
float bp(){return fract(sub()+.04);}
float strike(){return ease(.54,.0,bp());}
float riff(){return ease(.46,.0,fract(2.*sub()+.10));}
float paper(vec2 p){return textureLod(bn,p*2.78,0.).r;}
vec3 stone(vec2 p){return texture(scar,p).rgb;}
float block(vec2 u,vec2 cell){
    float valid=step(max(abs(u.x),abs(u.y)),.499);
    return texture(solar,.5*(cell+clamp(u+.5,.006,.994))).r*valid;
}
float arcjet(vec2 p,float s,float a){
    vec2 b=turn(a)*p/s;
    b.x+=.044*sin(b.y*8.+f*.047);
    b.y+=b.x*b.x*.28;
    return block(b*vec2(.68,1.),vec2(0));
}
float moonrock(vec2 p,float scale,float ang){
    vec2 b=turn(ang-.49)*p/scale;
    return block(b*vec2(.673,1.),vec2(0,1));
}
float large(vec2 p,float r,float tilt,float scroll){
    vec2 uv=turn(tilt)*p/r;
    float d=length(uv);
    if(d>1.014)return 0.;
    float z=sqrt(max(0.,1.-d*d));
    uv.x+=z*(.13*sin(uv.y*7.+scroll)+.068*sin(uv.y*15.-1.1*scroll));
    uv.y+=.019*z*sin(10.*uv.x+scroll);
    float w=block(.985*uv*vec2(.303,.454)+vec2(-.006,.013),vec2(1,0));
    return max(slab(d-1.,.002+.001/r),w*edge(1.-d));
}
float fineJet(vec2 q,float d,float a,float u){
    vec2 p=turn(a)*q;
    float x=p.x;
    p.y+=x*x*u;
    float z=block((p-vec2(.485*d,0.))/vec2(1.035*d,.67*d),vec2(1));
    float tail=slab(p.y,.002+.009*exp(-abs(x/d)*6.))*edge(x)*ease(1.,.6,x/d);
    float stem=slab(length(p*vec2(.58,1.)),.017*d);
    return max(stem,max(z,tail));
}
float velocity(vec2 p,float t,float h,float speed){
    vec2 a=p;
    a.y/=h;
    float id=floor((a.y+.5)*22.);
    float sh=seed(id+24.);
    float k=fract(a.x*.24+sh*7.+speed*t*(.36+.57*sh));
    float q=ease(.14,.0,abs(k-.50))*ease(1.,.2,abs(a.y));
    return q*(.13+.87*step(.72,seed(id)))*step(.40,fract(a.y*22.));
}
// As the edge crosses a white relief, the same mark becomes a black notch.
float incise(float a,float b){return mix(a,1.-a,unit(b));}
float counter(float a,vec2 p,float start,float angle,float y,float thick,float direction){
    float t=f-start;
    if(t<-.6||t>5.3)return a;
    vec2 q=turn(angle)*(p-vec2(0,y));
    float x=q.x*direction;
    float trail=0.;
    for(int i=0;i<3;i++){
        float u=(t-float(i)*.52)/3.3;
        float x0=-1.08+u*2.82;
        float s=.45+max(.0,u)*.69;
        float blade=slab(q.y+.069*x*x,thick*s*max(0.,1.-abs(x-x0)*1.45));
        blade*=edge(.71-abs(x-x0));
        float line=slab(q.y+.069*x*x+.013+thick*s,.0022)*step(abs(x-x0),.89);
        trail=max(trail,max(line,blade)*pow(.31,float(i)));
    }
    return incise(a,trail);
}
float first(vec2 p){
    float t=(f-11093.)/beat;
    float k=steps(t);
    float v=0.;
    if(f<11120.){
        // A tiny horizon is pulled sideways into the side of a gas giant.
        float pull=arrive(11092.6,11096.);
        float erupt=arrive(11105.7,11111.);
        float hit=arrive(11110.2,11113.);
        float open=arrive(11114.7,11118.);
        float y=.03-.12*pull+.037*erupt;
        vec2 q=p-vec2(.12,y);
        float x=.59-.88*pull-.37*erupt-.37*open;
        float h=.017+.022*hit+.16*open;
        vec2 z=q-vec2(.26,-.01);
        z=turn(-.18*open)*z;
        z.y-=sign(z.y)*(.017*erupt+.104*open);
        float r=.24+.07*pull+.16*erupt+.34*open;
        float disc=large(z,r,-.08,.16*t);
        float inlay=ease(.06,.16,abs(z.y));
        v=max(.77*disc*edge(abs(q.y)-h),velocity(q,k,.28,.41));
        v=max(v,fineJet(q-vec2(x,0.),1.53+.64*erupt,.017,.0));
        v=incise(v,max(slab(q.y,.010+hit*.009),slab(abs(q.y)-h,.0028)));
        v=max(v,arcjet(q-vec2(-.29-.22*open,.11),.68,.16+.15*t)*open);
        v=counter(v,p,11097.,.08,y-.09,.055,1.);
        v=counter(v,p,11110.,-.23,y+.15,.08,-1.);
    }else if(f<11146.){
        // Inside the cut: close view of both storm faces and the vertical drop.
        float a=arrive(11119.7,11126.);
        float u=slide(11120.,11145.);
        float j=arrive(11128.,11134.);
        float h=whip(11137.,11147.);
        vec2 q=turn(-.09+.18*a+.43*j-.29*h)*p;
        float bend=.053+(.29+.24*h)*sin(3.35*q.x-.7*k);
        float slot=.065+.135*a-.12*j+.05*riff();
        float fold=q.y-bend;
        vec2 g=vec2(q.x+.35-.94*u,abs(fold)-slot-.58);
        float wall=large(g,.62+.39*h,-.44+.74*u,k*.4);
        vec2 z=vec2(q.x-1.57+u*3.61,fold);
        float pulse=arcjet(q-vec2(.92-1.91*u,-.04),1.45,.05-.42*u);
        v=max(.93*wall*edge(abs(fold)-slot),pulse*edge(abs(fold)-slot*.66));
        v=max(v,slab(abs(fold)-slot,.006)+slab(abs(fold)-slot-.018,.001));
        v=max(v,fineJet(z*vec2(-1.,1.),1.32,0.,.01));
        v=counter(v,p,11128.,-.57,0.,.087,1.);
        v=counter(v,p,11137.,.81,-.03,.047,-1.);
        v=counter(v,p,11141.,.81,.05,.072,-1.);
    }else if(f<11181.){
        // A prominence climbs clear of the photosphere, only its imprint remains on the far limb.
        float u=go(11146.,11181.);
        float a=arrive(11145.7,11150.);
        float b=arrive(11154.7,11161.);
        float c=arrive(11163.1,11167.);
        float d=arrive(11171.9,11178.);
        vec2 pt=p-vec2(-.54+.49*a+.31*b-.62*d,.39+.21*b-.75*d);
        vec2 q=turn(.39-.57*b-1.21*d)*pt;
        float rad=.67-.28*c+.35*d;
        float l=length(q);
        float edgef=l-rad;
        float w=arcjet(q-vec2(.29,-rad+.10),.75+.43*a+.17*b,-.13-.67*u);
        float flare=arcjet(q*vec2(-1,1)-vec2(.4,-rad+.15),1.3-.46*c,.41);
        v=max(max(w,b*flare),large(q,rad,.07,k*.46)*(.49+.37*b));
        float scythe=slab(edgef-.023,.007+.035*strike());
        v=incise(v,scythe);
        v=max(v,ridge(edgef+.005,.008));
        v=max(v,fineJet(p-vec2(-1.+1.9*u,-.32+.72*u),1.86,2.97,.07));
        v=counter(v,p,11150.,.38,-.17,.039,1.);
        v=counter(v,p,11163.,-.29,.04,.075,-1.);
        v=counter(v,p,11172.,.06,.25,.043,1.);
    }else{
        // The pinched wave becomes a comet: gather, let go sideways, chase the tail.
        float c=arrive(11180.7,11185.);
        float i=arrive(11189.6,11196.);
        float sh=arrive(11198.3,11203.);
        float r=arrive(11207.,11211.);
        float s=arrive(11215.6,11222.);
        float pull=whip(11224.,11234.);
        vec2 q=turn(.15-.56*i+.43*r-.09*pull)*(p-vec2(.55-.56*c-.38*i+.72*r-.21*s,.05));
        float separation=.71-.46*c-.155*i+.51*sh-.36*s;
        float y=abs(q.y)-separation-.16*q.x*q.x;
        v=max(arcjet(vec2(q.x-.33,y-.06),1.32+.33*s,.09),large(vec2(q.x-.26,y-.67),.71,.09,t*.95));
        v*=edge(y+.062);
        v=max(v,slab(y+.055,.006+.015*strike()));
        v=max(v,fineJet(q,1.1+1.34*sh+1.91*pull,-.02,.09));
        v=incise(v,slab(q.y,.0035+.018*sh)*edge(q.x));
        v=counter(v,p,11189.,-.46,-.1,.063,1.);
        v=counter(v,p,11199.,.21,.12,.079,-1.);
        v=counter(v,p,11216.,.86,0.,.086,1.);
        v=counter(v,p,11225.,-.4,.07,.10,-1.);
    }
    return v;
}
float rubble(vec2 p,float size,float a,float seed0){
    vec2 q=turn(a)*p/size;
    float b=length(q)-.81-.17*q.x-.092*cos(5.*atan(q.y,q.x)+seed0);
    vec3 world=stone(q*.37+seed0);
    float d=b+.21*(world.g-.5);
    float tone=.09+.65*world.b+.32*world.r-.28*q.y;
    float v=edge(-d)*ease(.3,.87,tone);
    return v+slab(d,.018)*.64;
}
float galaxy(vec2 v,float t,float pull);
float impact(vec2 p){
    float b=(f-11233.8)/beat;
    float t=steps(b);
    float v=0.;
    if(f<11269.){
        // First sight of a shattered moon. Draw the split, then let the two halves slip.
        float c=arrive(11233.6,11239.);
        float s=arrive(11246.6,11251.);
        float u=arrive(11255.5,11260.);
        float j=arrive(11260.,11264.);
        vec2 q=turn(-.38+.22*c+.62*s-.74*u)*(p-vec2(.38-.66*c+.28*s+.31*j,-.03));
        float split=.019+.28*s+.13*u+.5*whip(11264.,11269.);
        float r=.12+.19*c+.074*s+.39*j;
        vec2 pair=vec2(q.x-.24*sign(q.y)*u,(abs(q.y)-split)*1.54);
        v=large(pair,r,.24,t*.52)*edge(abs(q.y)-split);
        float trail=velocity(q,t,.1,.8);
        v=max(v,max(trail,fineJet(q-vec2(-1.25+1.36*s,0.),1.5,.0,.04)));
        float beam=slab(abs(q.y)-split,.019)*edge(r-abs(pair.x));
        v=max(v,beam);
        v=incise(v,slab(q.y-.09*q.x,.004+.03*c));
        v=counter(v,p,11238.,.57,.13,.04,-1.);
        v=counter(v,p,11249.,-.23,-.11,.071,1.);
        v=counter(v,p,11255.,.68,.01,.093,1.);
    }else if(f<11304.){
        // Ride along a torn lunar edge. A nearer ledge becomes the entire frame on the backbeat.
        float a=arrive(11268.7,11274.);
        float c=arrive(11277.4,11281.);
        float d=arrive(11286.2,11291.);
        float e=whip(11295.,11305.);
        float u=go(11269.,11304.);
        vec2 q=turn(.07-.26*c+.16*d)*(p-vec2(0.,-.021));
        // Anchor the camera on a caldera. The opening itself becomes the first gap in the rubble.
        float when=slide(11271.,11304.);
        float bore=arrive(11295.,11301.);
        vec2 landing=mix(vec2(.29,.14),vec2(-.41,.0),when);
        float r=.87+.37*a+.48*c+.49*d+.48*bore;
        vec2 x=turn(.31-.71*c+.34*d)*(p-landing);
        vec2 blockUV=x/r+vec2(.672,.557);
        vec3 v1=stone(blockUV*2.8);
        float s=block((blockUV-.5),vec2(0,1));
        float pit=length(x*vec2(.76,1.))+.012*(v1.r-.5);
        float mouth=(.034+.065*d+.196*bore)*r;
        float margin=pit-mouth;
        float adj=slab(margin-.007,.012)+.5*slab(margin-.026,.002);
        float terrain=s*(.47+.6*v1.b);
        v=max(terrain,.44*velocity(q,t,.31,.74));
        float lip=slab(margin,.053*r)*(.33+.56*v1.b);
        v=max(v,lip*d);
        v=mix(v,galaxy(x,t,.65)*.6,edge(-margin)*d);
        v=max(v,adj*d);
        float foil=moonrock(x-vec2(-.59+.71*e,.53+.55*e),.71+.68*c,-.2);
        v=max(v,foil);
        v=max(v,fineJet(q-vec2(.51-.93*u,.19-.24*u),1.14,-.15,-.14)*(1.-bore));
        v=max(v,large(x,.025+.095*bore,.4,t)*bore);
        v=counter(v,p,11278.,.29,.07,.087,-1.);
        v=counter(v,p,11286.,-.58,-.14,.064,1.);
        v=counter(v,p,11295.,-.91,.1,.044,-1.);
    }else{
        // Tunnelling below the impact point. Each slab gets close once and is lost forever.
        float v0=steps((f-11304.1)/beat);
        float u=go(11304.,11374.);
        vec2 c=vec2(mix(-.41,.37,u),.08*sin(u*5.1));
        vec2 q=turn(-.13-.81*slide(11310.,11352.)+.79*slide(11353.,11374.))*(p-c);
        float force=v0+.145*steps((f-11304.)/4.37);
        vec2 away=q/(.21+length(q));
        vec2 flow=vec2(log(.05+length(q))-.36*force,atan(q.y,q.x));
        float streak=texture(scar,vec2(.09*flow.x,.49*flow.y)).b;
        v=(.56*streak+.45*velocity(vec2(flow.x,flow.y*.53),force,2.,.28))*ease(.09,.73,length(q));
        v=max(v,.53*large(q,.12+.58*whip(11354.,11374.),.4,u*2.));
        for(int i=0;i<15;i++){
            float id=float(i);
            float dist=.72+id*.81-force;
            if(dist<.02||dist>6.)continue;
            float scale=1.67/(dist+.23);
            float phi=id*2.39+.33*sin(id*3.);
            vec2 pos=vec2(cos(phi),sin(phi))*(.43+.36*seed(id*7.))*scale;
            vec2 loc=q-pos;
            float value=rubble(loc,(.13+.31*seed(id+4.))*scale,phi+.19*force,id*.36);
            float sh=moonrock(loc,.82*scale,phi+1.41+.09*force);
            float cut=max(.75*value,sh);
            float mask=length(loc)/scale;
            v=mix(v,cut,ease(.44,.27,mask)*ease(6.,2.,dist));
        }
        v=incise(v,slab(q.x+.14*q.y,.004+.034*strike())*ease(.45,.07,abs(q.y)));
        v=max(v,slab(abs(q.y)-.13-.24*q.x*q.x,.0027));
        v=counter(v,p,11322.,-.27,.2,.064,1.);
        v=counter(v,p,11339.,.68,-.06,.092,-1.);
        v=counter(v,p,11357.,-.22,.04,.08,1.);
    }
    return v;
}
float galaxy(vec2 v,float t,float pull){
    vec2 n=v+vec2(.5);
    float far=textureLod(stellar,n*.72+vec2(.005*t,.0),max(0.,log2(1130./W))).r;
    float middle=textureLod(stellar,turn(.05)*v*(.58-.18*pull)+vec2(.5+.012*t,.52),.65).g;
    float near=texture(stellar,turn(-.084)*v*(.57-.39*pull)+vec2(.6+.019*t,.46)).b;
    float dust=texture(scar,v*.47+vec2(.021*t,.19)).g;
    float belt=exp(-abs(.21*v.x+v.y+.09*sin(v.x*5.)+.01*t)*9.);
    return 1.56*max(far,max(middle,near))+.6*belt*ease(.28,.73,dust);
}
float wakes(vec2 v,float t,float bias){
    float id=floor(v.y*28.);
    float y=fract(v.y*28.)-.5;
    float q=seed(abs(id+23.));
    float x=v.x-.1-2.8*(fract(q*48.3+.26*t*(1.+q))-.5);
    float size=.005+q*q*q*.065;
    float len=size*(2.+bias*17.);
    return (.65+.32*q)*ease(.74,.14,length(vec2(x/len,y/(.01+size*6.))))*step(.22,q);
}
float dwarf(vec2 v,float r,float drive);
float tidal(vec2 p){
    float t=steps((f-11374.08)/beat);
    float b=fract((f-11374.08)/beat);
    float v=0.;
    if(f<11409.){
        // The crater floor splits into the dense star river behind it.
        float lift=arrive(11373.9,11379.);
        float j=arrive(11382.7,11388.);
        float l=arrive(11391.6,11396.);
        float o=arrive(11400.2,11408.);
        vec2 q=turn(.48-.62*j-.28*l+.45*o)*p;
        vec2 g=q*vec2(1.,abs(sign(q.y)));
        g.y=abs(g.y)-.019*g.x-.033-.10*lift-.08*j-.13*l-.32*o;
        g.x+=sign(q.y)*(.35-.27*t);
        float z=g.y-.046*sin(3.*g.x);
        float night=galaxy(q,.61*t,o*.52);
        vec3 w=stone(g*vec2(.42,1.31));
        float rim=moonrock(g-vec2(.26,.13),1.3,.17);
        v=mix(night,max(rim,w.b*.83),edge(z+.11*(w.g-.5)));
        v=max(v,slab(z,.006+.02*strike()));
        v=counter(v,p,11374.,-.49,.0,.083,-1.);
        v=counter(v,p,11383.,.59,-.07,.11,1.);
        v=counter(v,p,11396.,-.38,.15,.054,1.);
        v=counter(v,p,11400.,-.12,.12,.024,-1.);
    }else if(f<11444.){
        float g=arrive(11409.,11413.);
        float j=arrive(11415.5,11420.);
        float b1=arrive(11426.2,11433.);
        float l=arrive(11435.7,11441.);
        vec2 q=turn(.19-.74*j+.62*b1+.26*l)*(p+vec2(-.46+.082*t,.28-.052*t));
        float r=.01+.36*g-.27*j+.43*b1;
        v=galaxy(q,t,r);
        vec2 h=q*vec2(-1.,1.);
        h.y+=.47*q.x*q.x;
        float near=wakes(h,1.79*t,strike());
        // Ballistic grains on two different focal sheets converge on the coming occultation.
        v=max(v,near);
        for(int m=0;m<2;m++){
            float signum=m==0?1.:-1.;
            vec2 xx=(p+vec2(.07,-.02))*vec2(signum,1.);
            float tempo=go(11407.,11445.);
            float a=xx.x+.75-1.55*tempo;
            float y=xx.y-signum*(.10+.47*a*a-.39*tempo);
            vec2 w=vec2(a,y);
            float thread=exp(-17.*abs(y));
            vec2 pos=w*vec2(.31,.87)+vec2(.16*steps(t*1.31),.4);
            float grains=textureLod(stellar,pos,.1).r;
            float drifting=textureLod(stellar,vec2(.071*pos.x,.38*pos.y)-vec2(.11*t,.27),.0).b;
            float wind=wakes(w,1.15*t+signum,1.32*strike());
            v=max(v,max(max(2.5*grains,1.72*drifting),wind)*min(1.,3.1*thread));
            v=max(v,slab(y,.001+.006*strike())*ease(.04,.27,tempo)*ease(.8,.24,abs(a)));
        }
        float cusp=q.y+.136*sin(6.*q.x)+.28*q.x*q.x;
        float tail=arcjet(q+vec2(-1.21+1.86*l,.27),1.03,.1);
        v=max(v,tail*(.49+.41*strike())*l);
        v+=ridge(cusp-.1,.04)*.32*mark(11418.,4.);
        v=counter(v,p,11410.,-.32,.19,.04,1.);
        v=counter(v,p,11428.,.56,.06,.046,-1.);
    }else if(f<11479.){
        // Two occulting discs pull the star river into opposing arcs.
        float c=arrive(11444.,11450.);
        float pull=arrive(11453.,11459.);
        float d=arrive(11461.8,11467.);
        float zap=arrive(11470.7,11477.);
        float r=.35+.21*d+.42*zap;
        vec2 q=turn(.21-.5*pull-.66*d+.23*zap)*p;
        vec2 z=vec2(q.x-.24*sign(q.y),abs(q.y)-r-.58+.43*c+.16*pull);
        float di=length(z)-r;
        vec2 refracted=q-.24*z*vec2(1,sign(q.y))/(.12+dot(z,z));
        float front=galaxy(refracted,t,.37+.55*zap);
        float ink=arcjet(z-vec2(.16,-r+.08),1.31,.27*t);
        v=max(front,ink)*edge(di);
        float pen=slab(di-.007,.006+.041*pow(unit(-z.y/r),6.));
        v=max(v,max(pen,slab(di-.039,.0029)*.9));
        v+=fineJet(q-vec2(-.86+1.54*d,0.),1.45,-.2,.02)*.95;
        v=max(v,wakes(refracted,t*.94,.38)*.75*edge(di+.04));
        v=counter(v,p,11453.,-.2,-.1,.06,1.);
        v=counter(v,p,11471.,.79,.0,.068,-1.);
    }else{
        // A moment where the shadow is the only legible carrier.
        float h=arrive(11479.,11483.);
        float z=arrive(11485.,11489.);
        float a=arrive(11497.,11502.);
        float m=arrive(11506.,11511.);
        vec2 q=turn(-.39+.77*h+.37*z-.39*a)*(p-vec2(.29-.69*z+.39*m,.18-.2*h));
        float len=length(q), rad=.64-.29*h-.18*z+.12*a;
        vec2 l=turn(-.32*len+.35*t)*(q*(1.-.049/(.02+len*len)));
        v=galaxy(l,t,.34)*.94;
        float echo=arcjet(l-vec2(.42,.094),1.12+.18*a,.14);
        float white=slab(len-rad,.039+.055*strike());
        v=max(v,echo);
        v=mix(v,dwarf(q,rad*(1.-.68*m),.65*t)*a,edge(rad-len));
        v=incise(v,white*.91);
        float wave=abs(q.y+.148*sin(4.*q.x)-.12*q.x)-.04-.05*(1.-m);
        v=max(v,slab(wave,.018+.039*riff())*a);
        v=counter(v,p,11483.,-.3,.18,.07,-1.);
        v=counter(v,p,11492.,.08,-.12,.08,1.);
        v=counter(v,p,11506.,-.53,.04,.12,-1.);
    }
    return v;
}
float dwarf(vec2 v,float r,float drive){
    vec2 q=v/max(.01,r);
    float b=length(q);
    float a=atan(q.y,q.x);
    vec3 g=stone(q*.53+drive*.13);
    float cut=b+.048*sin(5.*a+drive)+.11*(g.r-.53);
    float shell=slab(cut-.98,.054+.038*g.g)+.48*slab(cut-1.09,.018);
    float cells=g.b*.31+.69*ease(.23,.57,g.g)-.28*q.x;
    float jet=sin(a*3.+b*4.-drive);
    float spiral=slab(jet,.08+.12*g.r)*edge(b-.68)*ease(1.68,1.,b);
    float ash=ease(1.5,1.,b)*step(.63,g.g)*g.b;
    float core=slab(q.x+.11*q.y,.023)*ease(1.6,.4,b);
    return max(max(shell,spiral),max(core,edge(.9-b)*cells+ash));
}
float magnetic(vec2 p,float t,float id){
    vec2 q=p;
    q.y-=.088*sin(q.x*5.+t*.74);
    float h=q.y/(.14+abs(q.x)*.58);
    float branch=abs(h)-.35-.5*pow(abs(sin(q.x*3.4+.33*id)),3.);
    float fold=sin(q.x*2.1+id*1.6);
    float aa=.003+max(.0,.061*fold);
    float trace=slab(branch,.034+aa)+.54*slab(branch+.138,.0093);
    float fil=velocity(vec2(q.x,branch),t,.57,.64);
    return max(trace,fil*.84)*ease(1.09,.25,abs(h)*.66);
}
float pulsar(vec2 p){
    float b=(f-11514.76)/beat;
    float t=steps(b);
    float v=0.;
    if(f<11550.){
        // Spin-up of a pulsar: the magnetic wake and the axis change in opposite directions.
        float j=arrive(11514.6,11519.);
        float c=arrive(11523.,11527.);
        float h=arrive(11534.6,11539.);
        float l=arrive(11541.,11547.);
        vec2 q=turn(-.43+.14*j+.4*c-.68*h+.22*l)*(p-vec2(.38-.72*j+.36*c+.19*h,.02));
        vec2 z=turn(-.38+.82*h-.49*t)*q;
        float r=.27-.13*j+.16*h-.19*l;
        float lance=fineJet(vec2(abs(z.x),z.y),1.7,0.,.21*sign(z.x));
        float barrel=length(z*vec2(.26,1.));
        float x=abs(z.x);
        float needle=slab(z.y,.007+.029*strike()+.06*x*x)*ease(1.32,.29,x);
        float liner=slab(abs(z.y)-.085-.19*x*x,.01+.007*riff())*ease(1.14,.47,x);
        float rx=length(q);
        float wake=arcjet(vec2(abs(q.y),q.x*sign(q.y))-.18,.87+.64*h,.09+.51*t);
        v=max(max(wake*.72,lance),galaxy(q*1.43,t,.33)*.7);
        v=max(v,liner);
        v=incise(v,needle);
        float excise=slab(barrel-.246+.079*sin(2.3*z.x+1.6*t),.081*strike());
        v=incise(v,excise);
        v=max(v,dwarf(q,r,.58*t));
        v=counter(v,p,11518.,-.4,.2,.059,1.);
        v=counter(v,p,11529.,.46,-.16,.094,-1.);
        v=counter(v,p,11538.,-.07,-.03,.12,1.);
        v=counter(v,p,11547.,-.64,.22,.068,-1.);
    }else if(f<11585.){
        // The entire jet becomes a slanting negative valley under the viewer.
        float s=arrive(11549.5,11555.);
        float d=arrive(11558.4,11565.);
        float h=arrive(11567.,11572.);
        float rise=arrive(11576.,11582.);
        vec2 q=turn(.83-.31*s-.57*d-.41*h+.13*rise)*(p-vec2(-.44+.73*d-.61*rise,.0));
        float width=.027+.42*s-.27*d+.17*h+.21*rise;
        float lip=abs(q.y)-width*pow(abs(q.x+.54),.86)-.016;
        vec2 pt=vec2(q.x+.42*t,lip);
        vec3 w=stone(pt*vec2(.52,1.63));
        float side=slab(lip,.011+.023*riff());
        float strata=w.b*ease(.6,.1,lip)+velocity(pt,t,.64,.51);
        v=max(side,mix(.61*galaxy(q*.54,t,.4),strata,edge(lip)));
        v=max(v,fineJet(q+vec2(.57,0.),1.69,.05,-.01));
        v=max(v,arcjet(vec2(q.x-.21,lip-.06),1.43,-.42));
        v=counter(v,p,11555.,.33,.15,.074,1.);
        v=counter(v,p,11567.,.19,-.04,.098,-1.);
        v=counter(v,p,11576.,.074,-.19,.083,1.);
    }else if(f<11620.){
        // Grazing the white dwarf: unbroken surface, two opposing particle fronts.
        float a=arrive(11584.7,11591.),j=arrive(11593.6,11598.);
        float g=arrive(11602.2,11607.),r=arrive(11611.,11617.);
        vec2 q=turn(-.21+.61*a-.21*j-.59*g+.18*r)*p;
        vec2 c=q-vec2(-.68+.91*j-.51*r,.69+.12*g-.36*a);
        float rad=.83-.33*j+.21*g;
        float d=length(c)-rad;
        vec2 tangent=vec2(atan(c.x,-c.y)*rad-.19*t,d);
        float cloud=arcjet(vec2(fract(.35*t)-.4+q.x,d+.05),1.23,.13);
        float s=dwarf(c,rad,1.1*t);
        float ridges=slab(d-.074-.049*sin(12.*c.x+t),.017+.028*strike());
        v=mix(max(.48*galaxy(q,t,.61),cloud),s*.88,edge(-d));
        v=max(v,slab(d,.02+.026*strike())+.7*slab(d-.037,.003));
        v=max(v,velocity(tangent,t,.18,.31));
        v=incise(v,ridges);
        v=max(v,fineJet(q+vec2(.9-.22*t,.21),2.14,.29,-.08));
        v=counter(v,p,11593.,-.12,.07,.07,1.);
        v=counter(v,p,11603.,.62,-.12,.07,-1.);
        v=counter(v,p,11613.,-.11,.17,.064,1.);
    }else{
        // Dual polar flows close one after another, not a fade to black.
        float l=arrive(11619.3,11624.);
        float a=arrive(11626.4,11632.), d=arrive(11633.,11636.);
        float h=arrive(11637.,11642.);
        float z=arrive(11645.,11650.);
        float fold=.97-.21*l-.36*a-.19*d-.107*h-.106*z;
        vec2 q=turn(.29*(1.-h))*p;
        float u=q.y/(.024+fold);
        float bank=abs(u)-.16-.38*abs(q.x);
        vec2 c=vec2(q.x-1.76+go(11620.,11655.)*2.68,bank);
        float fr=arcjet(c-vec2(.36,-.18),1.56,-.19);
        float two=magnetic(vec2(q.x*sign(q.y),u),t,t*.31);
        float motion=max(fr,.91*two);
        float thick=slab(bank,.042+.026*riff())*ease(1.04,.67,abs(q.x));
        v=max(motion,thick)*ease(.14,.01,abs(u)*.1);
        v=max(v,fineJet(vec2(abs(q.x),u),1.61,-.02,.03)*.91);
        v=max(v,slab(q.y,.0027+.015*fold)*l);
        v=counter(v,p,11626.,.36,.12,.072,-1.);
        v=counter(v,p,11637.,-.31,-.04,.074,1.);
        v=counter(v,p,11645.,-.04,-.01,.04,-1.);
    }
    return v;
}
void main(){
    vec2 p=gl_FragCoord.xy*2./W-vec2(1.,.5625);
    if(f<11084.){col=vec4(relay(p,f-11070.),1);return;}
    float phase=slide(11084.,11093.);
    vec2 q=p+vec2(0,.151*phase);
    float a=0.;
    if(p.y<.314){
        if(f<11093.){
            q.y*=1.+5.*(1.-phase);
            a=max(fineJet(q-vec2(.65-.77*phase,.0),1.38,.0,.04),velocity(q,f*.39,.37,.8));
        }else if(f<11234.)a=first(q);
        else if(f<11374.)a=impact(q);
        else if(f<11515.)a=tidal(q);
        else a=pulsar(q);
        // A phrase begins below this plane. Its pressure separates adjacent strata.
        float lag=voice.x-abs(p.x-voice.y)*5.;
        float contact=ease(-1.,.8,lag)*ease(7.,1.,lag)*ease(.68,.0,abs(p.x-voice.y));
        float brim=.29+.017*sin(5.*p.x+sub()*.84);
        float bank=.29-.012*cos(7.*p.x+.7*sub())-.087*abs(sin(3.8*p.x-.25*sub()));
        bank-=.13*max(0.,sin(p.x*2.74+.43*sub()))*ease(.23,.93,abs(p.x));
        float grainEdge=stone(p*vec2(1.2,3.4)+.026*sub()).r;
        bank+=.069*(grainEdge-.5);
        float extension=.054*contact;
        float bottom=min(.305,bank+extension);
        float cut=bottom-p.y;
        float border=ease(.0,.05,cut);
        float stencil=edge(cut+.01)*a;
        float tail=ease(.095,.0,abs(cut))*slab(cut-.01,.003+.013*contact);
        a=stencil*mix(.40,1.,border);
        if(f>11110.&&f<11637.)a=max(a,tail*contact);
        a*=ease(.309,.285,p.y);
    }
    float grain=paper(p);
    float inked=ease(.28,.68,unit(a)+.46*(grain-.51));
    float white=.32*unit(a)+.68*inked;
    float dark=ease(.29,.05,p.y)*ease(.36,.68,stone(q*.43+vec2(.007*sub(),.0)).g)*.74;
    dark*=ease(.11,.0,a)*ease(11084.,11094.,f)*ease(11655.,11649.,f);
    vec3 result=vec3(white)+vec3(.0,.029,.135)*dark;
    if(f<11092.)result=max(relay(p,f-11070.),result*phase);
    col=vec4(result,1.);
}
