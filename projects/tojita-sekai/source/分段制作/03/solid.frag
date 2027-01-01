in vec3 W,nor;
in vec2 st;
flat in int material;
layout(location=0) out vec4 color;
layout(location=1) out vec4 advect;
void main(){
    if(W.y<-.02)discard;
    advect=vec4(speed(W-vec3(0,0,shipPass?0.:velocity),gl_FragCoord.xy/wh),0.,1.);
    vec3 ray=normalize(W-eye*vec3(1.,flip?-1.:1.,1.));
    vec3 n=normalize(nor+vec3(.000001));
    if(dot(n,ray)>0.)n=-n;
    float rim=pow(clamp(1.+dot(n,ray),0.,1.),2.);
    float sun=dot(n,normalize(incoming));
    float lit=shade(W+n*.082);
    vec3 R=reflect(ray,n);
    vec3 enamel=texture(shell,vec2(.013+.501*st.x,.012+.975*st.y)).rgb;
    vec3 trim=texture(shell,vec2(.62+.346*st.x,.03+.704*st.y)).rgb;
    vec3 clouds=sky(vec3(R.x,abs(R.y),R.z));
    float scatter=clamp((1.+sun)*.472,0.,1.);
    float fresnel=pow(max(0.,dot(R,normalize(incoming))),32.);
    float s=ss(-.16,.022,sun)*lit;
    float hi=ss(.333,.42,sun)*lit;
    vec3 base=mix(vec3(.104,.198,.436),vec3(.846,.85,.972),scatter);
    vec3 c=midnight;
    int k=material;
    if(k==1||k==3||k==11){
        c=vec3(.112,.156,.354)*(.465+.656*scatter)+trim*vec3(.113,.201,.367)*(.387+.702*s);
        // Longitudinal painted weather on the dark edges and dry brush on the cut.
        vec2 phase=W.xz+vec2(.0,miles);
        vec2 align=vec2(W.y*.039-1.516,phase.x*.073+phase.y*.027);
        vec3 wash=texture(depthTex,vec2(.094,.19)+abs(fract(align)-.5)*vec2(.451,1.27)).rgb;
        c*=mix(vec3(.377,.468,.802),vec3(1.247,1.16,1.23),.833*lum(wash)+.22*lit);
        float rail=min(st.y,1.-st.y);
        c=mix(c,mix(midnight,ivory,.39+.211*lit),ss(.049,.043,rail)*.296);
        if(k==3)c*=.51;
        if(k==11)c*=vec3(.43,.37,.411);
        c+=vec3(.14,.29,.466)*rim*.63;
    }else if(k==2){
        float b=R.y+.102*R.z+.037*lum(trim);
        c=mix(vec3(.03,.114,.292),clouds,ss(.011,.08,b));
        c=mix(c,mix(cobalt,ivory,.6),ss(.33,.84,b));
        c=mix(c,trim,.302);
        c+=vec3(.58,.52,.423)*(ss(.035,.003,abs(b+.037))+rim*.27);
        c*=.69+.31*lit;
    }else if(k==4){
        c=enamel*mix(mix(vec3(.276,.407,.682),vec3(.713,.806,.942),scatter),ivory*1.074,s)*(.909+hi*.125);
    }else if(k==5){
        c=mix(vec3(.689,.092,.194),vec3(1.13,.346,.284),s)*(.59+.46*enamel)+vec3(.19,.105,.08)*rim;
        if(shipPass)c+=vec3(.146,.073,.061)*ss(3648.,3639.,f);
    }else if(k==7){
        float e=min(min(st.x,1.-st.x),min(st.y,1.-st.y));
        float angle=R.y+sin(st.y*3.14)*.213;
        vec3 silk=mix(texture(bay,vec2(st.x,.32+.648*st.y)).rgb,clouds,.6);
        vec3 plate=texture(stencil,vec2(.03+.626*st.x,.086+.811*st.y)).rgb;
        c=mix(mix(midnight,cobalt,.328),silk,.607+.341*ss(-.732,.149,angle));
        c=mix(c,plate,c.r*.28+.249*ss(.08,.811,lum(plate)));
        float edge=ss(.156,.151,st.y);
        c*=.818+.214*edge+.17*lit;
        c=mix(c,c*.56+enamel*.44,ss(.024,.023,e));
        c=mix(c,midnight,ss(.008,.003,e));
        c+=ss(.027,.0,abs(angle-.18))*vec3(.29,.316,.324);
        c*=.847+.19*lit;
    }else if(k==8||k==9){
        vec3 face=texture(depthTex,vec2(.024+.261*st.x,.134+.771*st.y)).rgb;
        vec3 canyon=texture(chasm,vec2(.24+.51*st.x,.283+.614*st.y)).rgb;
        c=(k==8?face:mix(enamel,canyon,.302))*mix(vec3(.41,.542,.789),vec3(1.),.28*scatter+.72*s);
    }else if(k==16||k==17){
        vec2 texel=vec2(.007+st.x*.657,.013+st.y*.951);
        vec3 block=texture(stencil,texel).rgb;
        vec3 plated=texture(shell,st*vec2(.524,.942)).rgb;
        float print=ss(.37,.877,block.g);
        float spacing=min(min(st.x,1.-st.x),min(st.y,1.-st.y));
        vec3 resin=texture(azure,vec2(.194+st.x*.698,.106+st.y*.88)).rgb;
        vec3 painted=mix(vec3(.039,.09,.309),mix(ivory,vec3(.377,.529,.831),.431),print);
        vec3 card=mix(painted,resin,k==16?.23:.506);
        card=mix(card,plated*.85,ss(.028,.027,spacing)*.54);
        c=mix(card,clouds,k==16?.08:.22)*(.543+.569*s);
        c+=ss(.275,.018,abs(R.y-.26))*vec3(.312,.392,.498)*(.42+.76*rim);
        c=mix(c,vec3(.034,.082,.232),ss(.0075,.001,spacing));
    }else if(k>=18&&k<=21){
        advect.b=1.;
        vec2 q=clamp(vec2(.038+.195*st.x+.006*W.y,.045+.847*st.y),.01,.965);
        vec3 marks=texture(depthTex,q).rgb;
        vec3 tile=mix(midnight,vec3(.293,.418,.682),lum(marks)*.737);
        if(k==18)tile=mix(tile,vec3(.071,.183,.519),.368);
        if(k==19)tile=midnight*(.623+.49*marks);
        if(k==20)tile=ivory*(.844+.206*marks);
        if(k==21)tile=vermilion*(.721+.473*marks);
        c=tile*(.658+.32*abs(n.x)+.17*s);
        float lip=min(st.x,1.-st.x);
        c=mix(c,midnight,ss(.051,.04,lip)*.435);
        c+=.119*ss(.016,.0,lip)*lit;
    }else if(k==10){
        vec3 paint=texture(spine,clamp(st,vec2(.16,.042),vec2(.648,.91))).rgb;
        paint=mix(enamel,paint,ss(.176,.492,lum(paint)));
        c=paint*mix(vec3(.827,.889,1.05),vec3(1.082,1.033,1.05),scatter);
        c*=mix(vec3(.706,.781,.996),vec3(1.067,1.061,1.064),lit);
        c+=vec3(.358,.308,.186)*ss(.2,.93,sun);
        c=mix(c,clouds,.285*rim);
        c=cabin(c,W,R,ray,n);
    }else if(k==6){
        float cycle=sin(f*.453+W.y*1.6+W.z);
        c=mix(vec3(.126,.248,.581),vec3(1.,.946,.807),ss(-.44,.44,cycle));
    }else if(k>=12&&k<16){
        float t=st.x, b=float(k-12);
        float band=sin((f-4049.)*.478-6.11*t-1.82*b);
        float snap=sin((f-4039.)*.257-3.96*t+3.1*b);
        float fill=ss(-.63,.36,band+.52*snap);
        float point=ss(.118,.0,t)*ss(-.34,.75,snap+band);
        float opacity=(.13+.802*fill+point)*ss(1.,.186,t)*ss(.55,.326,abs(st.y-.5));
        opacity*=k==12?1.:k==15?.81:.57;
        if(k==15)opacity*=ss(.69,.13,t)+.35;
        float brush=texture(chasm,vec2(fract(.167*f-t*1.441),.363+.48*st.y)).b;
        float red=ss(.043,.097,t)*ss(-.1,.324,snap);
        c=mix(vec3(.999,.971,.816),mix(vec3(.47,.818,1.),vec3(1.,.162,.194),red),ss(.03,.347,t));
        c=mix(c,vec3(.20,.48,.896),ss(.63,.929,t));
        opacity*=clamp((brush+.457),.55,1.13);
        if(k==12)opacity=max(opacity,ss(.21,.021,abs(st.y-.5))*.367*(1.-t));
        color=vec4(c,clamp(opacity,0.,1.));
        return;
    }
    if(k!=6&&k!=12)c+=.516*fresnel*vec3(1.,.929,.813)+.093*rim*clouds;
    if(!shipPass){
        // Retain dry-print patches on close struts; each piece owns its marks.
        float rise=abs(n.y);
        float x=dot(nor,vec3(1.,0.,.5))>.0?st.x:1.-st.x;
        vec2 a=W.xz+vec2(.0,miles);
        float lo=ss(.917,.212,rise);
        vec2 engraving=vec2(.063*dot(a,vec2(.873,.22))+.11*W.y,.063*a.y+.055*W.y);
        vec3 relief=texture(depthTex,vec2(.035,.124)+abs(fract(engraving)-.5)*vec2(.562,1.417)).rgb;
        float pattern=lum(relief);
        if(k==4||k==1||k==8||k==3){
            c*=.715+.441*pattern;
            float band=ss(.216,.283,W.y)*ss(.71,.68,W.y+.257*(pattern-.35));
            c=mix(c,vec3(.104,.168,.309)*(.72+.453*pattern),band*.81);
            float mark=ss(.142,.141,x)*ss(.091,.094,x)*lo;
            c=mix(c,mix(midnight,vec3(.942,.421,.441),ss(.824,.916,pattern)),mark*.427);
            c+=ss(.004,.002,abs(x-.146))*vec3(.122,.126,.198);
        }
        if(k==8||k==9){
            c=mix(c,relief*mix(vec3(.626,.691,.892),vec3(1.),s),.511*lo);
            c=mix(c,midnight,.239*ss(.131,.125,abs(x-.435)));
        }
        if(k==16||k==17||k==7){
            vec2 print=vec2(st.x*.689,.083+st.y*.738);
            vec3 mark=texture(stencil,print).rgb;
            float b=ss(.274,.757,mark.g);
            vec3 ink=mix(vec3(.025,.08,.257),mix(ivory,vec3(.448,.612,.926),lit),b);
            c=mix(c,ink,k==7?.268:.481);
        }
        c=mix(c,midnight,window(2.4,4.,9.03,12.,W.y)*window(339.,369.,486.,532.,a.y)*.27);
    }
    if(!shipPass&&miles>233.&&miles<691.){
        float z=W.z+miles;
        float gap=miles+.874*W.z-z;
        // A narrow raking edge carried by the existing metal. Let contiguous
        // sections catch, hold, then fall dark just behind the vessel.
        float light=window(-14.,-3.,5.,17.,W.z);
        float reg=fract((W.x*.963+z*.137+W.y*1.527)*.042);
        float engraving=window(.164,.174,.316,.328,reg);
        float release=window(337.,413.,601.,681.,z);
        float engravingEdge=ss(.037,.011,abs(reg-.357));
        float grazing=ss(.473,.039,abs(dot(n,ray)));
        vec3 braid=mix(vec3(.682,.844,.963),ivory,.896*grazing);
        float r=ss(.694,.301,lum(c));
        c=mix(c,braid,r*light*release*(.066+grazing*.249+engraving*.403+engravingEdge*.471));
    }
    float distanceTo=length(W-eye);
    float haze=1.-exp(-max(distanceTo-13.,0.)*.00887);
    vec3 air=mix(vec3(.558,.73,.979),vec3(1.,.957,.927),ss(.348,.02,ray.y));
    float coast=ss(96.,197.,distanceTo);
    air=mix(air,vec3(.584,.727,.948),coast*ss(.027,.076,ray.y));
    c=mix(c,air,haze*.868);
    c+=vec3(.068,.027,.008)*coast*.49;
    color=vec4(c,1.);
}
