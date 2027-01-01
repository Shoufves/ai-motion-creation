#version 330
uniform sampler2D feather,skyplate,cloudbank,plume,etch,marble,fiber,lagoon;
uniform float beat,f;
uniform vec3 org;
in vec2 tc;
in vec3 pos,trail;
flat in vec3 dye;
flat in float mode;
layout(location=0) out vec4 col;
layout(location=1) out vec4 mv;
const vec3 indigo=vec3(.021,.053,.212),blue=vec3(.036,.237,.802),jade=vec3(.046,.864,.771),cherry=vec3(1.,.12,.408),milk=vec3(.996,.985,.953);
float sat(float k){return clamp(k,0.,1.);}
vec2 tile(vec2 p){return 1.-abs(1.-mod(p,2.));}
float rim(float a,float w){float d=max(.0001,fwidth(a)*.59);return 1.-smoothstep(w-d,w+d,abs(a));}
float lines(float a,float w){
    float g=max(.0001,fwidth(a)*.52);
    return (1.-smoothstep(w-g,w+g,abs(fract(a)-.5)))*(1.-smoothstep(.19,.54,g));
}
float inkdots(vec2 p,float g){
    float a=max(.03,length(fwidth(p))*.41);
    return (1.-smoothstep(g-a,g+a,length(fract(p)-.5)))*(1.-smoothstep(.2,.53,a));
}
vec3 curve(vec3 c,float v){
    return mix(indigo,mix(blue,mix(c,milk,smoothstep(.61,1.,v)),smoothstep(.21,.79,v)),smoothstep(.0,.34,v));
}
vec3 ink(float k){return k<.5?milk:k<1.5?blue:k<2.5?jade:k<3.5?cherry:indigo;}
float box(vec2 p){return smoothstep(0.,.069,min(min(p.x,p.y),min(1.-p.x,1.-p.y)));}
void main(){
    float depth=1./gl_FragCoord.w;
    vec3 n=normalize(cross(dFdx(pos),dFdy(pos)));
    if(dot(n,org-pos)<0.)n=-n;
    vec2 thin=tc;
    float seed=dye.x;
    float age=beat-seed;
    float ix=dye.z;
    float u=tc.x,v=tc.y;
    vec3 mist=texture(marble,thin*vec2(1.7,.9)+seed*.11).rgb;
    float pat=mix(.5,mist.g,.78);
    vec3 c=milk;
    if(mode==30.){
        float t=u-beat;
        float train=beat+.145*sin(6.283*(beat-.122));
        float dt=u-train;
        float side=dye.x;
        float fold=1.-smoothstep(-.03,2.88,dt);
        float cut=smoothstep(7.,11.,u)*(1.-smoothstep(13.2,15.,u))+smoothstep(19.,20.5,u)*(1.-smoothstep(24.,26.,u));
        vec2 ad=tile(vec2(.208*u+.063*v,v*.67+.11+.13*sin(u*.63)));
        vec3 b=texture(etch,ad).rgb;
        vec3 torn=texture(feather,tile(vec2(.149*u,.97*v))).rgb;
        float edge=1.-smoothstep(3.3,4.55,dt);
        float w=1.-smoothstep(.60,.88,v-.21*(b.g-.5));
        if(v>edge*w||u<3.08+v*2.)discard;
        float intensity=lines(.26*u+v*77.+sin(u*2.87)*4.6,.23);
        vec3 posInk=mix(milk,mix(blue,torn,.66),.12+.83*smoothstep(.0,.645,v));
        vec3 negInk=mix(indigo,blue,b.r)+.34*vec3(.79,.96,1.)*b.g;
        c=mix(posInk,negInk,step(0.,side)*(1.-cut)+step(side,0.)*cut);
        c*=1.-.32*intensity*smoothstep(.17,.32,v);
        c=mix(c,side<0.?jade:cherry,rim(v-.112,.008));
        c=mix(c,indigo,rim(v-.069,.014));
        c=mix(c,milk,rim(v-.015,.018));
        c+=vec3(.58,.89,1.)*exp(-abs(dt-2.73)*5.-v*6.);
    }else if(mode==1.){
        float h=abs(tc.y+.032+.204*(tc.x-.071));
        float fire=smoothstep(8282.36,8284.5,f);
        vec3 haze=texture(lagoon,.5+tc*vec2(.531,.863)).rgb;
        c=vec3(.014,.041,.147)+.072*haze;
        c+=mix(cherry,jade,.5+.5*seed)*exp(-h*85.)*(.65+fire);
        c+=vec3(.1,.39,.73)*exp(-abs(h)*18.)*fire;
        c=mix(c,milk,rim(h,.0016+.0036*fire));
    }else if(mode==2.||mode==3.){
        float r=length(thin);
        if(r>1.)discard;
        vec3 m=texture(lagoon,.5+thin*.47).rgb;
        vec3 cloud=texture(etch,.5+thin*vec2(.47,-.42)).rgb;
        float a=atan(v,u);
        float phase=beat-.19;
        float split=sin(2.*a-r*6.+.71*phase);
        float edge=1.-smoothstep(.57,.957,r+.073*mist.r);
        float br=smoothstep(.49,.81,m.b*.57+cloud.g*.43);
        c=mix(mix(blue,jade,br),indigo,edge);
        c+=blue*.41*cloud.r;
        float wave=lines(r*21.+.27*mist.r,.114);
        c=mix(c,milk,.52*wave*pow(r,5.));
        c=mix(c,milk,rim(r-.97,.0081));
        c=mix(c,cherry,rim(r-.938,.009)*smoothstep(0.,.19,split));
        c=mix(c,milk,min(1.,cloud.r*cloud.r)*(.42+.41*smoothstep(-.4,.73,split)));
        c=mix(c,vec3(.05,.76,.82),.64*inkdots(79.*tc,.21)*br*edge);
        float hot=exp(-abs(v)*15.)*smoothstep(.59,1.69,beat);
        c+=vec3(.72,.9,1.)*hot;
        if(mode==3.)c=mix(blue*.72,jade,pow(r,3.)*.58+.2*cloud.g);
    }else if(mode<12.){
        float lift=smoothstep(-.22,.023,age)*(1.-smoothstep(.04,.43,age));
        vec2 x=tc*.77+vec2(.099,.025)+.072*vec2(sin(seed*9.1),cos(seed*.36));
        vec3 ed=texture(etch,tile(x+vec2(.066*sin(v*4.4),u*.13))).rgb;
        vec3 pl=texture(feather,tile(x)).rgb;
        float chisel=texture(fiber,vec2(u*1.8,3.2*v+.53*u)+seed*.2).g;
        float hatch=lines(65.*v-6.7*sin(2.2*u+v)+.36*pat,.146);
        float s=inkdots(vec2(u,v)*vec2(113.,48.)+chisel*.17,.26*ed.r);
        vec3 accent=ink(ix);
        c=mix(accent,milk,.11+.25*pat);
        float outline=.88-.6*smoothstep(.1,.8,v);
        float bar=smoothstep(.16,.86,ed.r);
        if(mode==5.||mode==6.){
            float shape=v-.037*sin(10.*u+v);
            c=mix(indigo,blue,.18+.64*ed.r+.14*hatch);
            c=mix(c,milk,smoothstep(.12,.128,shape));
            c=mix(c,accent,.77*smoothstep(.17,.41,shape)*bar);
            c+=.08*(chisel-.53);
            c=mix(c,blue,s*.71);
            c=mix(c,pl,smoothstep(.33,.66,shape)*.85);
        }
        if(mode==7.){
            if(v>.51+.35*ed.r+.046*chisel)discard;
            c=mix(milk,blue,.09+.35*pat);
            c=mix(c,accent,.29+.71*bar);
            c=mix(c,indigo,hatch*.6);
            c=mix(c,milk,smoothstep(.06,.22,abs(v-.56))*bar);
        }
        if(mode==11.){
            c=mix(blue,accent,.69*ed.g+.23);
            c=mix(c,milk,smoothstep(.29,.31,v)*(.67+.25*pat));
            c=mix(c,blue,hatch*.5);
        }
        c=mix(c,milk,rim(v-.033,.006)*.89);
        c=mix(c,indigo,rim(v-.074,.0037));
        c=mix(c,ix<2.?cherry:jade,rim(v-.094,.0041));
        c=mix(c,milk,.42*lift*(.81+.19*ed.r));
        if(mode==8.)c=mix(indigo,milk,.37*ed.r);
        if(mode==9.)c=ink(ix);
    }else if(mode<20.){
        float j=mix(dye.x,dye.y,u);
        float dt=j-beat;
        float turn=sin(5.*u+7.*v+seed);
        vec2 p=tile(vec2(1.33*u+.11*seed,.17+.773*v+.061*turn));
        vec3 raw=texture(etch,p).rgb;
        vec3 cover=texture(feather,tile(.04+tc*.92)).rgb;
        float press=smoothstep(1.13,.0+2.35,dt)*(1.-smoothstep(2.45,3.4,dt));
        float ridge=1.-smoothstep(0.,.49,v);
        float stamp=lines(133.*v+4.*sin(9.*u+4.*v)+.15*pat,.122);
        c=mix(ink(ix),milk,.06+.075*pat);
        c=mix(c,raw,.27+.64*ridge);
        c=mix(c,cover,.46*(1.-ridge));
        c+=.115*(mist.r-.5);
        c=mix(c,indigo,.27*stamp*ridge);
        c*=.85+.13*sat(abs(n.z))-.37*press*ridge;
        c=mix(c,ix<3.?milk:jade,.83*rim(v-.028,.004));
        if(mode==14.)c=mix(indigo,blue,.2+raw.g*.8)+.064*stamp;
        if(mode==15.)c=milk;
        if(mode==16.)c=ix<.5?cherry:ix<1.5?milk:blue;
    }else{
        vec4 cloud=texture(plume,tc);
        vec3 art=texture(feather,tc).rgb;
        if(mode==20.){
            float mark=1.-min(art.r,art.g);
            if(mark<.115)discard;
            c=art;
        }else{
            if(mode==22.)cloud=texture(cloudbank,vec2(.0,.5)+tc*.5);
            if(cloud.a*box(tc)<.46)discard;
            float brightness=sat(cloud.g/max(.01,cloud.a));
            c=mix(curve(ink(ix),brightness*1.09),milk,brightness*.26);
            c=mix(c,indigo,.28*inkdots(tc*vec2(213.,111.),.29)*smoothstep(.29,.77,1.-brightness));
        }
        if(ix>1.5)c=mix(indigo,mix(blue,ink(ix),.62),c.r);
    }
    float glow=1.-smoothstep(0.,5.,abs(age));
    if(mode>3.&&mode<30.){
        float future=mode<12.||mode>=20.?seed:mix(dye.x,dye.y,u);
        float cutoff=mode<12.?2.07:(mode<20.?5.35:5.42);
        if(future>beat+cutoff)discard;
        float far=smoothstep(cutoff*(mode<12.?.28:.44),cutoff,future-beat);
        vec2 p=gl_FragCoord.xy;
        float away=smoothstep(.08,.915,sin(15.*u+v*13.7+pat)*.38+.5);
        if(far>.53+.46*away)discard;
        float misty=1.-smoothstep(10.,13.,beat)+smoothstep(15.,17.,beat)*(1.-smoothstep(20.,22.,beat))+smoothstep(26.,30.,beat);
        c=mix(c,mix(vec3(.03,.17,.48),vec3(.91,.955,1.),misty),far*.79);
    }
    col=vec4(c,1.);
    mv=vec4(.5+.5*trail.xy/max(.018,trail.z),depth,mode);
}
