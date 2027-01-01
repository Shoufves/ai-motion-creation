#version 330
uniform sampler2D ink, second;
uniform vec3 dark, mid, pale, glint;
uniform vec4 prop,fx;
uniform float aspect,frame;
uniform vec2 dims;
uniform int kind, mode;
in vec2 uv;
in vec3 p,point;
out vec4 color;

float h2(vec2 p){return fract(52.982*fract(dot(p,vec2(.06711056,.00583715))));}
vec3 tri(float v) {
    v=clamp(v,0.,1.);
    return mix(mix(dark,mid,smoothstep(.06,.54,v)),mix(pale,glint,smoothstep(.85,.985,v)),smoothstep(.53,.86,v));
}
void main(){
    vec2 sc=gl_FragCoord.xy/dims;
    vec2 q=(sc-.5)*vec2(2.*aspect,2.);
    vec2 t=uv;
    vec4 I=texture(ink,t);
    float l=I.r;
    float alpha=I.a;
    vec2 T=(sc-vec2(.5))*.78+vec2(.5+fx.z,.5+fx.w);
    T.y=1.-T.y;
    vec4 J=texture(second,T);
    float a=0.;
    if(mode==79){color=vec4(I.rgb,1.);return;}
    if(mode==93){
        ivec2 cell=ivec2(uv*vec2(textureSize(ink,0)));
        I=texelFetch(ink,cell,0);
        if(abs(I.a*4.-prop.x)>.1)discard;
        float c=cos(prop.w),s=sin(prop.w);
        vec2 arm=mat2(c,-s,s,c)*(q-prop.yz);
        vec2 cel=.5+arm*vec2(.5,-.5*aspect)/fx.x;
        if(prop.x==1. && texture(second,cel).a>.38)discard;
        float y=dot(I.rgb,vec3(.23,.63,.14));
        vec3 lacquer=vec3(.996,.079,.179);
        vec3 cobalt=vec3(.027,.047,.195);
        vec3 paper=vec3(1.,.982,.842);
        vec3 face=y>(prop.x==2.?.79:.612)?paper:cobalt;
        if(I.r>I.g*1.21 && I.r>.47 && I.g<.71)face=lacquer;
        color=vec4(face,1.);return;
    }
    if(mode==94){
        // Confined to the plate under the hand: the knuckles never invert.
        vec2 pos=point.xy;
        float r=length(pos);
        if(r>.977)discard;
        float d=pos.x-.39*pos.y+.21*pos.y*pos.y;
        float reach=prop.x-d;
        if(reach<0.)discard;
        vec2 sampleAt=vec2(.50-.462*pos.x+.035*prop.y,.53-.328*pos.y+.163*prop.y);
        vec4 roofs=texture(ink,sampleAt);
        vec3 sky=mix(vec3(1.,.249,.057),vec3(1.,.94,.39),J.r);
        vec3 city=mix(vec3(.026,.018,.17),vec3(.93,.035,.12),smoothstep(.38,.91,roofs.r));
        vec3 toner=mix(sky,city,roofs.a);
        if(reach<.052 || r>.932)toner=vec3(1.,.975,.745);
        color=vec4(toner,1.);return;
    }
    if(mode==95){
        if(I.a<.45)discard;
        vec2 px=uv*vec2(1152.,648.);
        float seam=419.+12.*sin(3.141593*clamp((px.x-524.)/94.,0.,1.));
        float outward=px.x-524.-.074*(px.y-419.);
        float arm=px.x-620.+.091*(px.y-419.);
        if(outward>0. && arm<0. && px.y>seam && px.y<500.){
            float fold=smoothstep(.26,.42,(px.y-seam)/47.-.0075*outward);
            vec3 cotton=mix(vec3(.025,.057,.171),vec3(.047,.15,.256),fold);
            cotton+=vec3(.009,.03,.063)*I.r;
            if(px.y<seam+2.3)cotton=vec3(.017,.028,.136);
            color=vec4(mix(cotton,tri(.188),smoothstep(465.,499.,px.y)),1.);return;
        }
        if(uv.y>.3 && uv.x>.65)l=min(.28,I.r*.41);
    }
    if(mode==91){
        // The enamel opens along the moving red shoulder of the carrier.
        float gap=prop.y*(.98+.14*q.x);
        vec2 st=sc;
        st.y-=prop.x*.5*gap;
        vec2 real=(st-.5)*vec2(2.*aspect,2.);
        float seam=real.y-(.362-.036*sin(2.02*real.x)-.012*real.x);
        vec2 uv0=clamp(st,vec2(.004),vec2(.996));
        if(prop.x*seam<0. || st.y>1. || st.y<0.)discard;
        vec3 sheet=texture(second,uv0).rgb;
        if(abs(seam)<.023)sheet=vec3(.996,.178,.085);
        if(abs(seam)<.007)sheet=vec3(1.,.94,.69);
        color=vec4(sheet,1.);return;
    }
    if(mode==92){
        if(I.a<.46)discard;
        vec3 stamp=texture(second,sc).rgb;
        float front=smoothstep(-.011,.014,prop.x-uv.x-.045*I.g-.055*uv.y);
        vec3 enamel=tri(.52+1.19*(I.r-.5));
        vec3 transfer=mix(stamp,vec3(.018,.069,.285),.61*(1.-smoothstep(.13,.24,I.r)));
        if(I.r>.825)transfer=vec3(1.,.983,.825);
        color=vec4(mix(transfer,enamel,front),1.);return;
    }
    if(mode==89){
        float u=point.x, v=point.y;
        float cusp=(v-.085*u*u+.109*u)/(.85-.23*u-.21*u*u);
        float dent=.32*exp(-29.*(v+.062)*(v+.062))*smoothstep(.31,.69,u);
        float edge=max(abs(cusp),max(u+dent+.21*abs(v),-u-.12*v+.42*v*v));
        if(edge>.994)discard;
        float relief=.58*I.r+.26*I.g;
        l=.39+.51*relief;
        if(edge>.74)l=.13+.68*relief;
        if(edge>.918||abs(edge-.717)<.009)l=.96;
        if(edge>.963||abs(edge-.913)<.021)l=.08;
        if(prop.x>0.) {
            l=mix(.06,.33,I.r);
            if(edge>.79)l=.37+.42*I.r;
            if(abs(edge-.81)<.024||edge>.945)l=.95;
        }
    }
    if(mode==90){
        float e=uv.y;
        l=.13+.83*I.r;
        if(e<.06 || e>.963)l=.125;
        if(abs(e-.09)<.011 || abs(e-.965)<.006)l=.88;
    }
    if(mode==86){
        // Faceted leading edge of the carriage, paired ceramic lips and an inset key.
        vec2 A=point.xy;
        float side=abs(A.y);
        float ledge=max(side,side*.424+abs(A.x)*.81);
        if(ledge>1.)discard;
        l=.38+.44*I.r;
        if(ledge>.92)l=.88;
        if(ledge>.972)l=.1;
        if(abs(A.x-.31*A.y)>.80)l=.14+I.r*.42;
    }
    if(mode==87){
        vec2 st=uv;
        float wind=(1.-smoothstep(.14,.53,st.x))*(1.-smoothstep(.31,.73,st.y));
        st.y+=wind*(.072*sin(.14*frame+st.x*3.)+prop.x*.078);
        st.x+=wind*.054*sin(.092*frame+st.y*4.);
        vec4 B=texture(ink,st);
        if(B.a<.45)discard;
        vec3 face=tri(B.r);
        if(prop.y>0.){
            if(st.y>.744&&st.y<.889)face=mix(face,vec3(.55,.558,.77),.58);
            if(st.y>.89)face=mix(face,vec3(.91,.92,1.),.7);
            if(st.y>.455&&st.y<.76&&B.r>.23&&B.r<.78)face=mix(face,vec3(.91,.42,.562),.73);
            float shade=smoothstep(-.014,.017,prop.z-uv.x+.3*uv.y);
            face=mix(face,vec3(.09,.04,.304)+face*.34,shade);
        }
        color=vec4(face,1.);return;
    }
    if(mode==88){
        float h=uv.y;
        if(h<.04||h>.975)discard;
        if(h>.89||h<.13)l=.12;
        if(h>.939||h<.081)l=.94;
    }
    if(mode==83){
        if(prop.x>0. && alpha<.5)discard;
        vec3 face=I.rgb;
        if(!gl_FrontFacing)face=mix(vec3(.063,.059,.27),vec3(.966,.083,.17),smoothstep(.28,.76,I.g));
        color=vec4(face,1.);return;
    }
    if(mode==84){
        if(I.a<.48)discard;
        vec3 stamp=texture(second,sc).rgb;
        vec3 base=tri(.16+.67*I.r);
        vec3 paint=mix(vec3(.03,.033,.162),stamp,.83);
        float lit=smoothstep(.81,.91,I.r);
        float throat=smoothstep(.29,.59,I.r);
        vec3 bright=mix(vec3(.94,.133,.19),vec3(.99,.959,.808),throat);
        vec3 result=mix(paint,bright,lit);
        if(I.r<.323)result=mix(vec3(.018,.037,.197),base,.43);
        if(point.x>.032 && uv.y<.455)result=mix(base,bright,smoothstep(.65,.9,I.r));
        float y=uv.y;
        float hairline=.426-.034*smoothstep(.026,.212,y)-.055*smoothstep(.21,.41,y)
                       -.131*smoothstep(.36,.565,y)-.139*smoothstep(.59,.8,y);
        if(uv.x<hairline){
            float strand=1.-smoothstep(hairline-.022,hairline,uv.x);
            result=mix(base,stamp,.95*strand);
            if(I.r<.33)result=mix(result,vec3(.038,.057,.286),.63);
        }
        if(I.b>.12&&I.b<.59){
            float fold=step(.36,I.b);
            vec3 cloth=mix(vec3(.026,.047,.137),vec3(.011,.186,.267),fold);
            cloth+=vec3(.012,.082,.117)*(.5+.5*sin(7.6*uv.y+uv.x*11.));
            result=cloth*mix(.94,1.,I.r);
        }
        if(I.b>=.59){
            vec3 strand=mix(vec3(.61,.85,.93),vec3(1.,.985,.887),smoothstep(.61,.82,I.b));
            result=mix(result,strand,smoothstep(.366,.443,uv.y));
        }
        color=vec4(result,1.);return;
    }
    if(mode==85){
        float h=uv.y+abs(uv.x-.501)*1.24;
        if(uv.y>.66 && h>.829)discard;
        if(h>.781 && uv.y>.66)l=.87;
        if(uv.y>.714)l=.96;
        if(alpha<.43)discard;
        if(uv.y>.706){
            color=vec4(mix(vec3(.99,.083,.185),vec3(1.,.64,.04),smoothstep(.716,.831,h)),1.);
            return;
        }
    }
    if(mode==80){
        if(alpha<.43)discard;
        float y=uv.y;
        bool back=(gl_FrontFacing==(prop.x<.0));
        vec4 imprint=texture(second,vec2(uv.x,back?1.-uv.y:uv.y));
        if(y>.997||y<.006)discard;
        vec3 face=tri(I.r);
        vec3 relief=mix(vec3(.025,.031,.20),vec3(1.,.843,.352),smoothstep(.28,.84,imprint.r));
        if(back)face=mix(vec3(.86,.093,.132),relief,imprint.a);
        else face=mix(face,relief,imprint.a*.37);
        if(y>.974||y<.024)face=glint;
        if(abs(y-.96)<.004||abs(y-.04)<.006)face=dark;
        face*=.55+.55*abs(normalize(cross(dFdx(p),dFdy(p))).z);
        color=vec4(face,1.);return;
    }
    if(mode==1){l=prop.x;}
    if(mode==2){
        // Sun printed through a relief cut in the matrix.
        float r=length(point.xy);
        alpha=1.-smoothstep(.986,1.,r);
        l=.1+.84*smoothstep(.04,.9,I.r);
        if(r>.97)l=prop.x;
        if(r>.9 && prop.y>.0)l=mix(l,prop.x,prop.y);
    }
    if(mode==3){
        // Hand / silhouette used as the boundary of the interior image.
        l=mix(I.r,J.r,prop.x);
        l+=.08*(I.g-.5);
        l=I.r<.046?min(l,.15):l;
    }
    if(mode==4){
        float r=length(point.xy);
        float s=length((point.xy-prop.xy)*vec2(1.,prop.z));
        alpha= (1.-smoothstep(.989,1.,r))*smoothstep(.99,1.,s);
        l=I.r;
    }
    if(mode==5){l=mix(I.r,I.b,prop.x);}
    if(mode==6){
        float r=length(point.xy);
        alpha=1.-smoothstep(.992,1.,r);
        vec2 b=point.xy;
        vec2 t=vec2(b.x*.375+.5,.5-b.y*.5);
        vec4 K=texture(ink,t);
        l=K.r;
        l=mix(l,prop.x,smoothstep(.91,.97,r));
    }
    if(mode==7){l=prop.x;alpha*=1.-smoothstep(.96,1.,length(point.xy));}
    if(mode==8){
        float w=clamp(prop.y+sin(uv.y*7.+prop.z)*.27+.15*(I.g-.5),0.,1.);
        l=mix(l,J.r,w);
    }
    if(mode==9){
        float s=uv.y-prop.x;
        float z=smoothstep(-.012,.025,s);
        alpha*=z;
    }
    if(mode==10) {
        l=I.r;
        if(I.a>.5 && J.r>.48)l=mix(I.r,J.r,prop.x);
        alpha*=smoothstep(prop.y-.025,prop.y+.025,I.g);
    }
    if(mode==11){alpha*=smoothstep(prop.x-.01,prop.x+.01,I.r);l=prop.y;}
    if(mode==12){
        float edge=dot(point.xy,prop.xy)-prop.z;
        alpha*=smoothstep(-.003,.003,edge);
    }
    if(mode==13){
        float k=length(point.xy);
        float e=length(point.xy-vec2(.32,.20));
        alpha=(1.-smoothstep(.993,1.,k))*smoothstep(.865,.873,e);
        if(e<.88 || k>.98)l=prop.x;
    }
    if(mode==14){
        float r=length(point.xy*vec2(1.,1.07));
        float phi=atan(point.y,point.x);
        alpha=1.-smoothstep(.94,.975,r+.022*sin(phi*11.)+.012*sin(phi*21.+1.4)+.05*I.r);
    }
    if(mode==15){
        vec2 st=vec2(sc.x, .28+(.56-q.y)*.42);
        float edge=q.y-prop.x;
        float z=float(int(sc.y*310.))/310.;
        float wave=sin(597.*z+frame*.11)*.018+sin(119.*z+frame*.21)*.012;
        st.x=st.x*.91+.044+wave;
        st.y+=.012*sin(q.x*9.+sc.y*175.+frame*.24);
        vec4 L=texture(ink,st);
        float ramp=edge-.042*(L.g-.55)-.007*cos(43.*q.x+.56*frame);
        if(ramp>0.)discard;
        l=L.r;
        if(ramp>-.017)l=.98;
    }
    if(mode==16){
        vec3 col=texture(second,sc).rgb;
        vec3 v=tri(I.g+.36*(I.r-I.g));
        vec3 reg=mix(col*.52,col*1.1+.06,step(.59,I.r));
        reg=mix(reg,v,clamp(.28+.5*(I.r-I.g)+min(0.,I.r-.4),0.,.85));
        float edge=dot(q-prop.xy,vec2(cos(prop.z),sin(prop.z)));
        float h=dot(q-prop.xy,vec2(-sin(prop.z),cos(prop.z)));
        float beam=prop.w*max(edge+.08,0.)-abs(h);
        vec3 bright=mix(v*.32+vec3(.012,.01,.086),reg,smoothstep(-.003,.003,beam));
        if(fx.x>0.){
            float centre=1.-smoothstep(.19,.64,length(q-fx.zw)/fx.y);
            vec3 stamp=mix(col*.9,col*1.04,step(.58,I.r));
            bright=mix(bright,stamp,centre*fx.x*smoothstep(.0,.08,beam));
        }
        if(abs(beam)<.009 && edge>0.)bright=glint;
        color=vec4(bright,1.);
        return;
    }
    if(mode==17){
        vec2 d=point.xy;
        float edge=1.-pow(abs(d.x),1.66)-abs(d.y);
        if(edge<0.)discard;
        l=edge<.04?prop.x:I.r;
    }
    if(mode==18){
        vec2 d=q-prop.xy;
        if(length(d)>prop.z+.013*I.r)discard;
        l=J.r;
    }
    if(mode==19){
        float r=length(point.xy);
        float x=r+.12*(I.g-.4);
        alpha=1.-smoothstep(.91,1.,x);
        l=I.r;
    }
    if(mode==20){
        float s=cos(prop.z),c=sin(prop.z);
        vec2 P=vec2(dot(q-prop.xy,vec2(s,c)),dot(q-prop.xy,vec2(-c,s)));
        float v=abs(P.y-.007*(I.g-.5));
        float k=P.x>=0.?P.x:-P.x*2.9;
        float core=prop.w*max(0.,1.-k*k);
        if(v>core || k>1.)discard;
        l=smoothstep(.025,.4,core/max(.0005,v)*.12)+I.r*.15;
    }
    if(mode==21){
        float t=prop.x;
        vec2 x=q-prop.yz;
        float k=length(x*vec2(.68,1.08));
        float b=prop.w+.11*I.r+.1*sin(4.*q.y)-k;
        float l=I.r*.33+.66;
        if(b>.0)l=I.r*.045+.95;
        color=vec4(tri(l),1.);
        return;
    }
    if(mode==22){
        vec2 coord=sc;
        coord.x+=.016*sin(sc.y*505.+frame*.4)+.01*cos(sc.y*282.-frame*.25);
        coord.y+=.004*sin(sc.y*128.+sc.x*19.+frame*.2);
        vec4 K=texture(ink,uv+coord-sc);
        alpha=K.a;
        l=J.r*.86+.12*K.g;
    }
    if(mode==23){
        vec4 im=texture(second,sc);
        if(I.a<.45)discard;
        color=vec4(im.rgb,1.);
        return;
    }
    if(mode==24){
        float d=dot(q-prop.xy,vec2(cos(prop.z),sin(prop.z)));
        if(d<0.)discard;
        l=I.r;
    }
    if(mode==25){
        float k=uv.x;
        if(k<prop.x || k>prop.y)discard;
        if(uv.y<=.003||uv.y>=.997)discard;
        l=I.r;
    }
    if(mode==26){
        vec2 st=uv;
        vec2 q=(uv-.5)*vec2(1.,1.);
        float r=length(q);
        float ang=atan(q.y,q.x);
        float k=prop.x;
        vec2 d=vec2(cos(ang),sin(ang));
        st=.5+(r+k*r*(1.-2.*r))*d;
        vec4 B=texture(ink,st);
        vec4 city=texture(second,vec2(.5+.84*q.x+prop.y,.5-.84*q.y));
        vec3 a=tri(B.r);
        if(r<.222){
           a=mix(vec3(.012,.025,.12),vec3(.042,.119,.318),city.r);
        }else{
#ifdef FROST
           vec3 v=mix(vec3(.032,.3,.88),vec3(.277,1.,.765),city.r);
#else
           vec3 v=mix(vec3(.1,.3,.88),vec3(1.,.82,.35),city.r);
#endif
           a=mix(a,v,.36*smoothstep(.35,.44,r));
        }
        if(r>.49)discard;
        color=vec4(a,1.);return;
    }
    if(mode==27){
        vec2 uv0=vec2(uv.x,uv.y);
        float h=uv0.y-.452;
        vec2 st=uv0;
        if(h>0.){
            float z=max(h,0.)*.95;
            float d=sin(518.*z+5.*st.x+frame*.16)+.41*sin(1236.*z-st.x*12.+frame*.37);
            float X=st.x-.35-z*prop.x;
            st.x=X+.35+.011*z*d;
            st.y+=.02*z*d;
        }else{
            st.x-=prop.x*.024;
        }
        I=texture(ink,st);
        vec3 col=I.rgb;
        if(h>0.){
            float k=min(1.,h*6.);
            col=mix(col,col*vec3(.80,.97,1.05),k);
        }
        color=vec4(col,1.);return;
    }
    if(mode==28){
        float k=1.-pow(abs(point.x),1.5)-pow(abs(point.y),.77);
        if(k<0.)discard;
        l=I.r;
    }
    if(mode==29){
        float k=2.*(uv.y-.5);
        float b=2.*(uv.x-.5);
        float w=sin((uv.x)*3.141592);
        float g=length(vec2(k,b));
        float d=abs(k*.65+.18*(1.-b*b)+.38*b);
        if (d>w*.57+.011*I.r)discard;
        l=I.r;
        if(d>w*.49)l=prop.x;
    }
    if(mode==30){
        float d=abs(uv.y-.5)*2.;
        float taper=sin(uv.x*3.14159);
        if(d>pow(max(0.,taper),.42))discard;
        l=I.r;
        if(uv.y<.14 || uv.y>.87)l=prop.x;
    }
    if(mode==31){
        float t=uv.x;
        float k=(uv.y-.5);
        float h=abs(k)*2.;
        float m=sqrt(max(.0,1.-pow(2.*t-1.,2.)));
        if(h>m)discard;
        l=I.r;
        if(h>m-.09)l=prop.x;
    }
    if(mode==32){
        // Process-colour fill within the actual lashes / silhouette.
        l=mix(I.r,J.g,prop.x);
        if(uv.y<prop.y)l=I.r;
    }
    if(mode==33){
        float x=uv.x;
        float y=uv.y;
        float cut=prop.x+prop.y*cos(3.14*x)+prop.z*I.g;
        if(y<cut)discard;
        l=I.r;
    }
    if(mode==34){
        vec2 z=uv-.5;
        float r=length(z);
        float gap=abs(z.y-.05+z.x*prop.z);
        if(r>.49 || (gap>.38*(.5+z.x) && z.x>-.32))discard;
        l=I.r;
    }
    if(mode==35){
        vec3 K=texture(second,sc).rgb;
        vec3 city=tri(I.r);
        vec3 low=tri(.075+.18*I.r);
        float k=dot(q-prop.xy,vec2(cos(prop.z),sin(prop.z)));
        float power=k-.055*(I.g-.5);
        vec3 B=mix(low,city,smoothstep(-.028,.04,power));
        B=mix(B,K,.38+.49*(1.-K.b));
        if(abs(power)<.009)B=glint;
        color=vec4(B,1.);
        return;
    }
    if(mode==96){
        vec2 z=point.xy;
        float e=1.-abs(z.x)*abs(z.x);
        float height=abs(z.y-.12*e);
        if(height>.844*e)discard;
        vec3 scene=tri(I.r);
        if(height>.7*e)scene=mix(vec3(1.,.64,.014),vec3(1.,.972,.53),smoothstep(.4,.99,height));
        if(z.y>.5*e)scene=vec3(1.,.954,.62);
        vec3 spark=mix(vec3(1.,.97,.56),vec3(.04,.10,.69),smoothstep(.07,.52,height/e));
#ifdef FROST
        if(height>.7*e)scene=mix(vec3(.986,.245,.584),vec3(1.,.965,1.),smoothstep(.4,.99,height));
        if(z.y>.5*e)scene=vec3(.933,1.,.916);
        spark=mix(vec3(.69,1.,.963),vec3(.042,.223,.887),smoothstep(.07,.52,height/e));
#endif
        scene=mix(scene,spark,smoothstep(.39,.91,prop.x));
        color=vec4(scene,1.);return;
    }
    if(mode==99){
        float glimmer=1.-smoothstep(.02,.36,abs(uv.x-.97+prop.x*1.11));
        if(.89-uv.y>min(1.,5.*min(uv.x,1.-uv.x)))discard;
        l=.03+.52*I.r+.44*glimmer;
    }
    if(mode==36||mode==98){
        // A torn lip: the edge follows the graphic material's contours, not a screen quad.
        float w=uv.x;
        float low=.91-.27*pow(abs(2.*w-1.),2.)+.08*(I.g-.5);
        if (uv.y>low || w<.012 || w>.992)discard;
        if (uv.y>low-.018) l=mode==36?prop.x:.85;
    }
    if(mode==37){
        float y=uv.y;
        float d=pow(.004+max(0.,sin(3.14159*uv.x)),.43);
        float end=abs((y-.5)*2.);
        if(end>d)discard;
        l=I.r;
        if(end>d-.069)l=prop.x;
    }
    if(mode==38){
        vec2 v=q-prop.xy;
        float r=v.x;
        float t=r/prop.z;
        float u=v.y-.022*sin(6.*t+frame*.169)*t-.035*t;
        float brush=texture(ink,vec2(.12+.63*t,.5+.23*u/prop.w)).r;
        float crest=abs(u/prop.w)+.26*(.5-brush);
        float w=pow(t,.36)*max(0.,1.-t);
        if(r<0. || t>1. || crest>w)discard;
        if(crest>.36*w && brush<.44)discard;
        l=smoothstep(.12,.9,brush)+.24;
    }
    if(mode==39){
        l=I.r;
        if (uv.y>.3 && uv.x>.65) l=min(.28,I.r*.41);
    }
    if(mode==40){
        float r=length(point.xy);
        if(r>.98)discard;
        l=I.r;
        if(uv.x>prop.x+.02*I.r)discard;
    }
    if(mode==41){
        vec2 ss=vec2(uv.x,uv.y);
        vec2 dv=ss-.5;
        float r=abs(dv.y);
        float a=prop.x;
        float rad=abs(dv.y+sin(dv.x*11.-a)*.066);
        float h=(.06+.29*(1.-abs(dv.x*2.))+.22*I.r);
        if(rad>h && I.g<.82)discard;
        if(rad>h-.045 && I.r<.47)discard;
        l=I.r;
    }
    if(mode==42){
        float u=uv.x;
        float v=uv.y;
        float lip=.35+.54*pow(max(0.,sin(3.14159*u)),.71);
        float a=.036*sin(62.*u)+.044*sin(17.*u)+.16*(I.g-.45);
        if(v>lip+a || I.r<.07 || uv.y>.93 || abs(u-.5)>.468) discard;
        l=I.r+.1;
    }
    if(mode==43){
        vec2 v=q-prop.xy;
        float c=cos(prop.z),s=sin(prop.z);
        float u=dot(v,vec2(c,s)),h=dot(v,vec2(-s,c));
        float crest=.14+.19*sqrt(max(0.,.56-u))-.14*u;
        float r=(I.g-.5)*.22;
        if(u>.43+r || u< -3.73 || abs(h-.047*cos(6.*u))>crest+r)discard;
        if(u>0.17) {
            float z=(u-.18)/.33;
            if(z*z+pow(abs(h)/.23,2.)>1.02+r)discard;
        }
        l=I.r;
    }
    if(mode==44){
        // The opposing lip reads the same bay in two processes.
        float r=length(point.xy);
        float s=length(point.xy-vec2(prop.x,prop.y));
        if(r>1. || s<prop.z)discard;
        l=I.r;
        if(r>.98 || s<prop.z+.012) l=prop.w;
    }
    if(mode==45){
        // Colour field only. Sampling coordinates remain fixed during exposure.
        float edge=dot(q-prop.xy,vec2(cos(prop.z),sin(prop.z)));
        if(edge+.076*(I.g-.4)<0.)discard;
        l=I.r;
        if(edge<.026)l=prop.w;
    }
    if(mode==46){
        if(I.a<.4)discard;
        l=J.r+.072*(I.r-.4);
    }
    if(mode==47){
        // Fret the backs of the wave plates; an open edge must never appear as a square.
        float x=uv.x;
        float y=uv.y;
        float v=sin(3.14159*x);
        float bottom=.06+.935*pow(max(.0,v),.38)+.079*(I.r-.84);
        if(y>bottom || I.r<.06)discard;
        l=I.r;
    }
    if(mode==48){
        vec2 z=q-prop.xy;
        float scan=dot(z,vec2(cos(prop.z),sin(prop.z)));
        float across=dot(z,vec2(-sin(prop.z),cos(prop.z)));
        float curve=across-.17*scan*scan+.033*(I.r-.53);
        if(curve>prop.w)discard;
        l=I.r;
        if(curve>prop.w-.021)l=.93;
    }
    if(mode==49){
        vec2 z=q-prop.xy;
        vec2 K=vec2(dot(z,vec2(cos(prop.z),sin(prop.z))),dot(z,vec2(-sin(prop.z),cos(prop.z))));
        float r=length(K);
        float e=abs(K.y)+.045*I.r;
        float j=clamp(1.-abs(K.x)*1.7,0.,1.);
        if(e>prop.w+.36*j)discard;
        l=I.r;
    }
    if(mode==50){
        // Roll white off a real ceramic face without drawing the source's rectangle.
        if(I.a<.64)discard;
        float edge=prop.x-.1*I.r-uv.y;
        l=mix(.32+.58*I.r,1.,smoothstep(-.04,.02,edge));
    }
    if(mode==51){
        if(I.a<.57)discard;
        float u=uv.x,v=uv.y;
        float a=.7+.21*cos(5.*u)+.04*sin(31.*u);
        if(v>a+.083*(I.r-.6))discard;
        l=I.r;
    }
    if(mode==52){
        // A miniature reprint seen in a curved tear. Keep the refracted lip clear.
        if(I.a<.46)discard;
        float rad=length(point.xy);
        vec2 mid=vec2(.49,.48)+prop.xy;
        vec2 refract=point.xy*(.54-.17*pow(min(1.,rad),2.));
        vec3 district=texture(second,mid+vec2(refract.x*.83,refract.y)).rgb;
        vec3 base=tri(I.r);
        vec3 plate=mix(district,base,smoothstep(.18,.82,I.g));
        if(I.r>.89)plate=glint;
        if(I.g<.024)plate*=.83;
        color=vec4(plate,1.);
        return;
    }
    if(mode==53){
        float j=prop.x;
        float ang=prop.y;
        vec2 u=vec2(1.,aspect)*vec2(q.y,q.x);
        float far=abs(q.y-j);
        vec2 st=uv;
        st.x=uv.x+.041*far*sin(far*44.+frame*.26+uv.x*19.)+.033*far*I.r;
        vec4 z=texture(ink,st);
        if(z.a<.45)discard;
        l=z.r;
        if((q.y-j)*prop.z<0.)discard;
    }
    if(mode==54){
        vec3 proof=texture(second,sc).rgb;
        float k=length(point.xy);
        float a=atan(point.y,point.x);
        float line=.09+.053*sin(a*3.+prop.y)+.062*abs(cos(a*4.));
        float r=k-.1*I.g;
        float v=smoothstep(prop.x+.02,prop.x+.047,r);
        color=vec4(mix(proof,tri(I.r),v),1.);
        return;
    }
    if(mode==55){
        if(I.a<.41)discard;
        vec3 proof=texture(second,sc).rgb;
        color=vec4(mix(proof,tri(I.r),smoothstep(.0,.6,I.r)),1.);
        return;
    }
    if(mode==56){
        vec2 coord=uv-.5;
        float k=abs(coord.y);
        float r=length(coord);
        if (r>.49)discard;
        float v=atan(coord.y,coord.x);
        float phase=fract((v+3.14159)/6.283);
        float blade=step(phase,prop.x);
        l=I.r;
        if(blade<.5)discard;
    }
    if(mode==57){
        // Radial keyhole through a hanging city; the shape remains registered to the picture.
        vec3 proof=texture(second,sc).rgb;
        vec2 z=q-prop.xy;
        float r=length(z);
        float theta=atan(z.y,z.x);
        float sep=r+prop.w*I.g+.065*sin(2.*theta-.3*frame);
        float edge=prop.z;
        vec3 print=tri(I.r);
        if(abs(sep-edge)<.014)print=glint;
        color=vec4(sep<edge?proof:print,1.);
        return;
    }
    if(mode==58){
        vec2 st=uv;
        float s=uv.y;
        float d=length(q-prop.xy);
        float x=uv.x;
        vec3 front=texture(second,sc).rgb;
        float w=.12*I.g+.07*cos(11.*q.y);
        float t=dot(q-prop.xy,vec2(cos(prop.z),sin(prop.z)))+w;
        if(t>0.)discard;
        l=I.r;
        if(t>-.035)l=prop.w;
    }
    if(mode==59) {
        float d=length(point.xy);
        float k=atan(point.y,point.x);
        float e=mod(k+6.283,6.283);
        if(d>1.||d<prop.y||e>prop.x)discard;
        l=I.r;
        if(d> .985 || d<prop.y+.021)l=prop.z;
    }
    if(mode==60){
        // Foil underside projects a second image only on the glass itself.
        float d=I.g;
        float e=pow(abs(2.*uv.x-1.),2.);
        if(e>.95 || uv.y<.041+.21*e)discard;
        vec3 plate=texture(second,sc).rgb;
        vec3 face=tri(d);
        vec3 o=mix(plate,face,.26+smoothstep(.22,.84,I.r)*.74);
        if(e>.88||uv.y<.069+.21*e)o=glint;
        color=vec4(o,1.);
        return;
    }
    if(mode==61){
        vec3 photo=texture(second,sc).rgb;
        float r=length(point.xy*vec2(.96,1.));
        if(r>1.)discard;
        if(r>.938){color=vec4(tri(I.r),1.);return;}
        if(r>.915){color=vec4(glint,1.);return;}
        color=vec4(photo,1.);return;
    }
    if(mode==62){
        vec3 stamp=texture(second,sc).rgb;
        float k=point.x;
        float h=point.y;
        float upper=.707-.36*k*k-.15*k;
        float lower=-.644+.82*k*k-.15*k;
        if (h>upper||h<lower||abs(k)>.991)discard;
        if (h>upper-.049||h<lower+.068)color=vec4(tri(I.r),1.);
        else if (h>upper-.064||h<lower+.078)color=vec4(glint,1.);
        else color=vec4(stamp,1.);
        return;
    }
    if(mode==63){
        vec2 center=vec2(.5,.5);
        vec2 st=.5+(uv-.5)*.58;
        vec3 stamp=texture(second,st).rgb;
        if(I.a<.41)discard;
        color=vec4(mix(stamp,tri(I.g),.12+.82*smoothstep(.11,.9,I.g)),1.);
        return;
    }
    if(mode==64 || mode==74){
        float z=point.x;
        float v=point.y;
        float upper=.93-.84*z*z;
        float lower=-.81+.90*z*z;
        if(v>upper||v<lower||abs(z)>.999)discard;
        vec2 a=.5+(uv-.5)*vec2(.71,.73);
        vec3 orig=texture(second,vec2(a.x,1.-a.y)).rgb;
        if(mode==74){
            float s=z+.32*v+.18*v*v-prop.x;
            orig=mix(orig,vec3(.4,.88,1.),.44*(1.-smoothstep(.02,.33,abs(s))));
            if(abs(s+.06)<.034+.016*I.r || abs(s-.21)<.008)orig=vec3(1.,.975,.777);
        }
        if(v>upper-.073||v<lower+.115)orig=tri(I.r);
        color=vec4(orig,1.);return;
    }
    if(mode==65){
        vec2 q=point.xy;
        if(length(q)>.98)discard;
        float e=length(q-vec2(prop.x,prop.y));
        if(e<.926)discard;
        l=I.r;
        if(e<.943||length(q)>.959)l=prop.z;
    }
    if(mode==66){
        vec2 Q=q-prop.xy;
        float x=dot(Q,vec2(cos(prop.z),sin(prop.z)));
        float y=dot(Q,vec2(-sin(prop.z),cos(prop.z)));
        float line=y+.16*x*x-.031*I.g;
        if(abs(line)>prop.w*(1.-.15*x*x))discard;
        l=I.r;
    }
    if(mode==71){
        float k=length(point.xy);
        if(k>1.)discard;
        float theta=atan(point.y,point.x);
        float u=mod(theta+6.28319,6.28319);
        if(u>prop.x)discard;
        float emph=sin(u*3.141592/prop.x);
        float a=.94-.2*emph;
        float b=a-.15*emph-.17*emph*I.r;
        if(k>a+.1*I.g || k<b)discard;
        l=.17+.68*I.r+.24*emph;
    }
    if(mode==72){
        float w=length(point.xy);
        if(w>.97)discard;
        l=(w<.49?.025:.15+.66*I.r);
    }
    if(mode==78){
        vec2 axis=vec2(.32,.2);
        vec2 b=point.xy;
        vec2 place=axis+mat2(cos(prop.x),sin(prop.x),-sin(prop.x),cos(prop.x))*b;
        if(length(place)>.989||length(b)>.871)discard;
    }
    if(mode==77){
        float h=2.*abs(uv.y-.5);
        float w=sin(3.14159*uv.x);
        if(h>w)discard;
        l=.34+.65*I.g;
        if(h>.88*w)l=.08;
    }
    if(mode==76){
        float ar=uv.x;
        float v=1.-uv.y;
        float lip=.59+.21*sin(ar*6.283+prop.y*1.7+prop.x)-.075*I.r;
        float d=(v-lip)/max(.001,pow(abs(sin(ar*3.14159)),.61));
        if(d<-.38||d>.177)discard;
        l=.24+.62*I.r;
        if(d<-.26)l=.1+.18*I.r;
        if(d<-.35||d>.154||abs(d+.222)<.006)l=.99;
    }
    if(mode==75){
        // Register the false disc in longitude/latitude, before the individual hinges turn.
        vec2 page=prop.xy+uv*prop.zw;
        vec2 plate=(page-.5)*vec2(14.*.266,6.*.285);
        vec2 local=plate*5.71/1.62;
        vec4 B=texture(ink,page);
        vec4 C=texture(second,.5+.488*local);
        vec3 N=normalize(cross(dFdx(p),dFdy(p)));
        float e=min(min(uv.x,1.-uv.x),min(uv.y,1.-uv.y));
        float u=length(local);
        float edge=length(local-vec2(.24,-.29));
#ifdef FROST
        vec3 light=mix(vec3(.28,.014,.624),vec3(1.,.417,.735),smoothstep(.18,.634,C.r));
        light=mix(light,vec3(1.,.955,.979),smoothstep(.651,.906,C.r));
        vec3 panel=tri(B.r*.94+.07*B.g);
        if(u<1.) {
            float lip=1.42-.58*fx.x;
            if(edge>lip && u<.98)light=mix(vec3(.025,.059,.215),vec3(.094,.085,.426),B.g);
            if(u>.977||abs(edge-lip)<.011)light=vec3(.577,1.,.916);
            panel=light;
        }
        if(!gl_FrontFacing){
            panel=mix(vec3(.032,.091,.377),vec3(.175,.888,.821),.2+.68*B.g);
            if(uv.y>.89 || uv.x<.073 || uv.x>.96)panel=mix(panel,vec3(.68,1.,.93),.89);
        }
#else
        vec3 light=mix(vec3(.79,.06,.052),vec3(1.,.821,.153),smoothstep(.25,.87,C.r));
        vec3 panel=tri(B.r*.94+.07*B.g);
        if(u<1.) {
            float lip=1.42-.58*fx.x;
            if(edge>lip && u<.98)light=mix(vec3(.032,.025,.144),vec3(.08,.075,.29),B.g);
            if(u>.977||abs(edge-lip)<.011)light=vec3(1.,.795,.218);
            panel=light;
        }
        if(!gl_FrontFacing){
            panel=mix(vec3(.075,.021,.186),vec3(.881,.072,.178),.2+.68*B.g);
            if(uv.y>.89 || uv.x<.073 || uv.x>.96)panel=mix(panel,vec3(.95,.31,.085),.83);
        }
#endif
        panel*=.64+.47*max(0.,dot(normalize(vec3(-.41,.14,.916)),N));
        if(e<.014)panel=vec3(.009,.038,.13);
        if(uv.x<.008||uv.y<.007)panel=vec3(.88,.933,1.);
#ifdef FROST
        if(e<.031&&fx.y>.45)panel=mix(panel,vec3(.817,.992,1.),.72*fx.y);
#else
        if(e<.031&&fx.y>.45)panel=mix(panel,vec3(1.,.811,.205),.68*fx.y);
#endif
        color=vec4(panel,1.);
        return;
    }
    if(mode==67 || mode==68){
        vec2 tile=prop.xy+uv*prop.zw;
        vec4 B=texture(ink,tile);
        vec4 K=texture(second,tile);
        vec3 n=normalize(cross(dFdx(p),dFdy(p)));
        float l=.77*B.r+.23*K.r;
        l+=.2*(dot(n,vec3(-.36,.48,.82))-.78);
        vec3 panel=tri(l);
        float ix=min(uv.x,1.-uv.x), iy=min(uv.y,1.-uv.y);
        float e=min(ix,.86*iy);
        if(e<.025) panel=dark;
        if(uv.x<.017 || uv.y<.009)panel=glint;
        if(uv.x>.897&&uv.x<.953 && min(abs(uv.y-.81),abs(uv.y-.16))<.037)panel=mid;
        if(!gl_FrontFacing){
            float shade=.21+.31*K.g+.3*B.r;
            panel=mix(vec3(.041,.019,.177),vec3(.036,.24,.51),shade);
            if(ix<.042||iy<.036)panel=vec3(.98,.16,.13);
            if(ix<.012||iy<.017)panel=dark;
        }
        if(mode==68 && e>.06){
            float k=K.a*K.r;
            panel=mix(panel,mix(glint,mid,B.b),k);
        }
        color=vec4(panel,1.);return;
    }
    if(mode==69){
        float e=abs(point.x-.16*sin(3.*point.y));
        float r=length(point.xy);
        if(r>1.)discard;
        l=I.g;
        if(e<.076)l=1.;
    }
    if(mode==70){
        float v=1.-abs(uv.x-.5);
        if(I.a<.5)discard;
        vec3 im=texture(second,sc).rgb;
        vec3 c=mix(im,tri(I.g),.15+.34*smoothstep(.31,.84,I.r));
        color=vec4(c,1.);return;
    }
    if(alpha<.38) discard;
    l=(l-.5)*fx.y+.5+fx.x;
    if(kind==1 || (kind>=3 && kind<=10)){
        vec3 N=normalize(cross(dFdx(p),dFdy(p)));
        float shade=dot(N,normalize(vec3(-.55,.53,.78)));
        if(kind==1) {
           l+=.215*(shade-.68);
           if(mode==8 && I.b>.54)l+=.25;
        }else{
           l+=.25*(shade-.61);
           if(kind==6 && uv.y<.047)l=.02;
           if(kind==6 && uv.y>.964)l=.99;
        }
    }
    vec3 rgb=tri(l);
    if(mode==97||mode==98){
        vec2 d=q-prop.xy;
        vec2 ray=vec2(cos(prop.z),sin(prop.z));
        float v=dot(ray,d),side=dot(vec2(-ray.y,ray.x),d);
        float edge=side+.51*v*v-.19*v+.028*(I.r-.42);
        float wedge=min(.186+.17*v-edge,.236-.18*v+edge);
        float depth=smoothstep(-.91,-.235,v)*(1.-smoothstep(.29,.71,v));
        float shadow=smoothstep(-.065,.067,wedge)*prop.w*depth;
        vec3 valley=mix(vec3(.022,.014,.125),vec3(.036,.207,.474),clamp(l,0.,1.));
        rgb=mix(rgb,valley,shadow);
    }
    if(kind==1){
        if(I.b>.45)rgb=mix(rgb,glint,.42*pow(I.b,2.));
        if(I.r<.08 && uv.y<.23)rgb=dark;
    }
    if(kind==2 && uv.y<.174){
        float r=I.r;
        rgb=mix(dark,mix(pale,glint,smoothstep(.5,.97,r)),smoothstep(.04,.49,r));
    }
    color=vec4(rgb,1.);
}
